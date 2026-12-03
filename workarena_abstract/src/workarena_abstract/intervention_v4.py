"""
InterventionAgentV4: a fresh start from AgentLab's GenericAgent (the baseline), with only the
interventions supported by the cross-run deviation analysis
(experiment_results/v4_intervention_analysis.md). It does not inherit from the earlier intervention
agents and has no simulated user (it is not told it can ask questions).

Core, every task (code):
  C1 repair malformed element ids in the action ('[a47]', a47, '47' when only 'a47' exists)
  C2 close a missing </action> tag
  C3 action feedback: what changed, an error that is probably spurious, a submit/order click that
     did not go through (with any new error text on the page)
  C4 hard stall breaker: after 2 steps without progress, a wait/scroll/repeated action is sent
     back to the model once with a request to choose something else
  C5 automatic wait while the page is loading or its content has just collapsed

Task-type rules, shown only when the goal or the page calls for them:
  catalog results page (code note naming the item link, page-number box), order quantity check
  (code), forms (required-field list in code, exact quoted values checked in code before submit,
  lookup fields), charts, menu navigation, impersonation, information lookup, sorts, filters.
"""

import re
from dataclasses import dataclass

from agentlab.agents.generic_agent.generic_agent import GenericAgent, GenericAgentArgs
from browsergym.experiments.agent import AgentInfo

from .intervention_agent import _tree_lines

STALL_LIMIT = 2  # steps without progress before waits/scrolls/repeats are sent back
MAX_AUTO_WAITS = 2  # consecutive automatic waits (C5) before the model acts anyway
COLLAPSE_RATIO = 0.3  # tree shrank below this fraction of the previous one on the same URL
MIN_TREE_LINES = 40  # ignore collapse on pages that were already small

BID_FUNCS = "click|dblclick|hover|fill|select_option|press|focus|clear|upload_file|drag_and_drop"
SUBMIT_WORDS = re.compile(r"\b(submit|order now|order|save|update|checkout|place order)\b", re.I)
ERROR_WORDS = re.compile(r"error|invalid|mandatory|must be|required|not valid", re.I)

GENERAL = """\
Element ids are shown in brackets in the page tree: for [a45] write click('a45'), without the \
brackets.
"""

RULES = {
    "order": """\
Ordering an item:
- Search results are not the item's page: open the item's own link first. The quantity field and \
the order button are on the item's page.
- On the item's page, set the quantity field to the number in the goal, then click the order \
button. Before clicking it, read the quantity value in the page tree; do not rely on memory.
""",
    "form": """\
Filling a form:
- Copy each value from the goal exactly, character for character (quoted text, names with \
hyphens). Split a person's name only at spaces. Put quoted text in the field that describes the \
record (short description, title, statement).
- Lookup fields (a field with a list popup or a search icon): type the value with \
fill(id, value), then click the matching suggestion. Leave optional fields empty; do not type \
placeholder text.
- Once the required fields and the goal's values are filled, click Submit in this step.
""",
    "chart": """\
Reading a chart before you answer:
- Use only the data points of the chart (and series) named in the goal; ignore other charts.
- A data point label reads "N. <category>, <value>." (sometimes followed by a series name). N is \
only its position in the list, never the value; the value is the number after the comma. A \
category can itself contain digits (e.g. "4 - Low"): that is part of the name, not the value.
- "How many X" asks for the value of category X. "What has the highest/lowest number" asks for the \
category: answer with the category name and its value. Compare the values of all data points of \
that chart, then answer with send_msg_to_user in this step.
""",
    "menu": """\
Going to a page: open the main navigation menu ("All"), type the page name into its filter box, \
then click the matching link. Do not browse submenus.
""",
    "impersonate": """\
Impersonating a user: actions on the signed-in account are in the user menu, the header button \
labelled with the current user's name. Open it, choose impersonation, type the person's name and \
pick the matching user.
""",
    "lookup": """\
Finding information: type key words from the question into the site's search box before browsing \
categories. If a result's text contains the answer, answer with send_msg_to_user; otherwise open \
the result's link (a link, not its heading).
""",
    "sort": """\
Sorting a list: clicking a column header sorts by that one field and replaces the previous sort, \
so it cannot sort by several fields. Instead open the filter panel ("Show / hide filter"), click \
"Add Sort" once per field in the goal's order, choose that field in the new sort row, then click \
Run. Use the field names from the goal; do not substitute a similar visible column.
""",
    "filter": """\
Filtering a list: the list's search box only jumps to a position, it does not filter. Open the \
filter panel ("Show / hide filter"). For each condition choose the field, then the operator, then \
the value ("no X" means X is empty). Never type the value into the field chooser. A combobox with \
a list popup is a searchable picker: fill it with the field name, then click the matching option; \
expanded=True with disabled=True means it is open, not disabled. Add an AND condition between \
conditions and click Run once at the end.
""",
}


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _bids(tree: str) -> set:
    return set(re.findall(r"^\s*\[([^\]\s]+)\]", tree, re.M))


def _line_of(tree: str, bid: str) -> str:
    m = re.search(rf"^\s*\[{re.escape(bid)}\] (.*)$", tree, re.M)
    return m.group(1) if m else ""


def _action_of(text: str) -> str:
    m = re.search(r"<action>(.*?)</action>", text, re.S)
    return m.group(1).strip() if m else ""


def _clicked_bid(action: str):
    m = re.match(r"\s*click\(\s*['\"]([^'\"]+)['\"]", action or "")
    return m.group(1) if m else None


def repair_ids(action: str, tree: str) -> str:
    """C1: '[a47]' / [a47] / a47 -> 'a47'; a bid missing from the tree gets its frame prefix back
    when exactly one element in the tree matches."""
    bids = _bids(tree)

    def fix(m):
        bid = m.group(3)
        if bid not in bids:
            matches = [b for b in bids if re.fullmatch(rf"[A-Za-z]+{re.escape(bid)}", b)]
            if len(matches) == 1:
                bid = matches[0]
        return f"{m.group(1)}('{bid}'"

    return re.sub(rf"\b({BID_FUNCS})\(\s*(['\"]?)\[?([A-Za-z]*\d+)\]?\2", fix, action)


class _ActionGuard:
    """Wraps the chat model: closes an unclosed <action> tag (C2), repairs ids (C1) and sends an
    action back to the model once when a code check rejects it (C4, order quantity, exact values)."""

    def __init__(self, llm, agent):
        self._llm = llm
        self._agent = agent

    def __call__(self, messages, *args, **kwargs):
        answer = self._fixed(self._llm(messages, *args, **kwargs))
        problem = self._agent._check_action(_action_of(answer["content"]))
        if problem:
            self._agent.step_log["rejected"] = problem
            messages.append(answer)
            messages.append(dict(role="user", content=problem + " Answer again in the same format."))
            answer = self._fixed(self._llm(messages, *args, **kwargs))
        return answer

    def _fixed(self, answer):
        text = answer["content"]
        if not isinstance(text, str):
            return answer
        if "<action>" in text and "</action>" not in text:
            text = text.rstrip() + "\n</action>"
        action = _action_of(text)
        repaired = repair_ids(action, self._agent.current_tree)
        if repaired != action:
            self._agent.step_log["id_repair"] = f"{action} -> {repaired}"
            text = text.replace(action, repaired, 1)
        answer["content"] = text
        return answer

    def __getattr__(self, name):
        return getattr(self._llm, name)


@dataclass
class InterventionAgentV4Args(GenericAgentArgs):
    def make_agent(self):
        return InterventionAgentV4(
            chat_model_args=self.chat_model_args, flags=self.flags, max_retry=self.max_retry
        )


class InterventionAgentV4(GenericAgent):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.flags = self.flags.copy()  # extra_instructions changes per step: don't share flags
        self.chat_llm = _ActionGuard(self.chat_llm, self)

    def reset(self, seed=None):
        super().reset(seed)
        self.stalled_steps = 0
        self.auto_waits = 0

    def get_action(self, obs):
        prev = self.obs_history[-1] if self.obs_history else None
        self.current_tree = obs["axtree_txt"]
        self.goal = obs.get("goal") or ""
        self.step_log = {}

        # C5: wait while the page is loading or its content just collapsed
        if self.auto_waits < MAX_AUTO_WAITS and (
            "busy=1" in self.current_tree.split("\n", 1)[0]
            or (prev is not None and self._collapsed(prev, obs))
        ):
            self.auto_waits += 1
            return self._wait(obs)
        self.auto_waits = 0

        notes = self._notes(prev, obs)
        rules = self._rules(obs)
        self.flags.extra_instructions = (
            GENERAL
            + "".join("\n" + RULES[r] for r in rules)
            + ("\nNotes about the current page and your progress:\n" if notes else "")
            + "\n".join(f"- {n}" for n in notes)
        )
        action, agent_info = super().get_action(obs)
        agent_info.extra_info["v4"] = {"rules": rules, "notes": notes, **self.step_log}
        return action, agent_info

    # -- which task-type rules apply --------------------------------------------------------

    def _rules(self, obs) -> list[str]:
        goal, tree = self.goal.lower(), obs["axtree_txt"]
        has_chart = re.search(r"image '\d+\. ", tree) is not None
        rules = []
        if re.search(r"\border\b", goal):
            rules.append("order")
        if self._is_form(tree) and "order" not in rules:
            rules.append("form")
        if has_chart:
            rules.append("chart")
        if re.match(r"\s*(take me to|go to|navigate to|bring me to)\b", goal):
            rules.append("menu")
        if "impersonat" in goal:
            rules.append("impersonate")
        if goal.strip().endswith("?") and not has_chart:
            rules.append("lookup")
        if re.search(r"\bsort\b", goal):
            rules.append("sort")
        if re.search(r"\b(show me only|only the|filter)\b", goal):
            rules.append("filter")
        return rules

    @staticmethod
    def _is_form(tree: str) -> bool:
        return re.search(r"button 'Submit'", tree) is not None

    # -- notes (C3 and page-specific notes) --------------------------------------------------

    def _notes(self, prev, obs) -> list[str]:
        notes = []
        tree = obs["axtree_txt"]
        if prev is not None:
            before, after = _tree_lines(prev), _tree_lines(obs)
            url_changed = prev["url"] != obs["url"]
            changed = url_changed or before != after
            last = self.actions[-1]
            if url_changed:
                notes.append(f"Your last action {last} opened a new URL: {obs['url']}")
            elif not changed:
                notes.append(f"Your last action {last} did not change the page.")
            else:
                added = [line for line in after - before if line][:5]
                notes.append(
                    f"Your last action {last} changed the page: {len(after - before)} elements "
                    f"appeared, {len(before - after)} disappeared."
                    + (f" New: {'; '.join(added)}" if added else "")
                )
            if obs.get("last_action_error") and changed:
                notes.append(
                    "Your last action reported an error, but the page did change, so it probably "
                    "worked. Continue from the current page instead of undoing it."
                )
            bid = _clicked_bid(last)
            name = _line_of(prev["axtree_txt"], bid) if bid else ""
            if name.startswith("button") and SUBMIT_WORDS.search(name) and not url_changed:
                errors = [line for line in after - before if ERROR_WORDS.search(line)][:5]
                notes.append(
                    f"Your click on {name.split(',')[0]} did not go through: the page is the same."
                    + (f" New messages on the page: {'; '.join(errors)}" if errors else "")
                )

            repeated = len(self.actions) >= 2 and self.actions[-1] == self.actions[-2]
            self.stalled_steps = self.stalled_steps + 1 if (repeated or not changed) else 0

        notes += self._results_page_notes(tree)
        if self._is_form(tree):
            notes += self._required_fields_note(tree)
        return notes

    def _results_page_notes(self, tree: str) -> list[str]:
        if not re.search(r"(heading|table|main) '[^']*results", tree, re.I):
            return []
        notes = []
        goal = f" {_norm(self.goal)} "
        links = re.findall(r"^\s*\[([^\]]+)\] link '([^']+)'", tree, re.M)
        matching = [(b, n) for b, n in links if len(_norm(n)) >= 4 and f" {_norm(n)} " in goal]
        if matching:
            bid, name = max(matching, key=lambda x: len(_norm(x[1])))
            notes.append(
                f"This is a search-results page, not the item's own page. Open the link "
                f"[{bid}] '{name}' to reach the item."
            )
        lines = tree.splitlines()
        boxes = []
        for i, line in enumerate(lines):
            if "button 'Previous page" in line:
                for nxt in lines[i + 1 : i + 6]:
                    m = re.match(r"\s*\[([^\]]+)\] textbox ", nxt)
                    if m:
                        boxes.append(m.group(1))
                        break
        if boxes:
            ids = ", ".join(f"[{b}]" for b in boxes)
            notes.append(f"{ids}: page-number box of the result list, not a field for your values.")
        return notes

    @staticmethod
    def _required_fields_note(tree: str) -> list[str]:
        fields = []
        for m in re.finditer(
            r"^\s*\[[^\]]+\] (?:textbox|combobox|searchbox|listbox) '([^']*)'(.*)$", tree, re.M
        ):
            label, rest = m.group(1), m.group(2)
            if ", required" not in rest and not label.startswith("Mandatory"):
                continue
            label = re.sub(
                r"^(Mandatory - must be populated before Submit|Field value has changed since last "
                r"update)\s*",
                "",
                label,
            )
            label = re.sub(r"^[^\w]+", "", label).strip() or "(unlabelled)"
            value = re.search(r"value='([^']*)'", rest)
            fields.append(f"{label} ({'filled' if value and value.group(1) else 'empty'})")
        if not fields:
            return []
        return [
            "Required fields on this form: " + ", ".join(dict.fromkeys(fields))
            + ". All other fields are optional."
        ]

    # -- code checks on the proposed action (C4, order quantity, exact values) ----------------

    def _check_action(self, action: str):
        if not action:
            return None
        last = self.actions[-1] if self.actions else None
        if self.stalled_steps >= STALL_LIMIT and (
            re.match(r"\s*(noop|scroll)\(", action) or action == last
        ):
            return (
                f"No progress in the last {self.stalled_steps} steps. Waiting, scrolling or "
                f"repeating {action} will not help: choose a different element or approach."
            )
        bid = _clicked_bid(action)
        name = _line_of(self.current_tree, bid) if bid else ""
        if not (name.startswith("button") and SUBMIT_WORDS.search(name)):
            return None

        qty = re.search(r"\border (\d+)\b", self.goal, re.I)
        field = re.search(r"(?:combobox|textbox|spinbutton) 'Quantity'[^\n]*?value='([^']*)'",
                          self.current_tree)
        if qty and field and field.group(1).strip() != qty.group(1):
            return (
                f"The Quantity field shows {field.group(1)!r} but the goal asks for "
                f"{qty.group(1)}. Set the quantity before ordering."
            )

        if not self._is_form(self.current_tree):
            return None
        for quoted in re.findall(r'"([^"]+)"', self.goal):
            fields = [
                line for line in self.current_tree.splitlines()
                if f"value='{quoted}'" in line and re.search(r"\] (textbox|combobox|searchbox) ", line)
            ]
            if not fields:
                return (
                    f"Before submitting: the goal's value {quoted!r} is not the exact value of any "
                    "field. Enter it exactly as written in the field that describes the record, "
                    "then submit."
                )
            if all("autocomplete='list'" in line for line in fields):
                return (
                    f"Before submitting: the goal's value {quoted!r} is only in a lookup field, "
                    "which expects an existing record. Put it in the field that describes the "
                    "record (short description, title or statement) and clear the lookup field."
                )
        return None

    # -- C5 -----------------------------------------------------------------------------------

    @staticmethod
    def _collapsed(prev, obs) -> bool:
        n_prev, n_now = len(prev["axtree_txt"].splitlines()), len(obs["axtree_txt"].splitlines())
        return (
            prev["url"] == obs["url"] and n_prev >= MIN_TREE_LINES and n_now < COLLAPSE_RATIO * n_prev
        )

    def _wait(self, obs):
        action = "noop(1000)"
        self.obs_history.append(obs)
        self.actions.append(action)
        self.memories.append(None)
        self.thoughts.append("The page is still loading; waiting (automatic).")
        return action, AgentInfo(think=self.thoughts[-1], extra_info={"v4": {"auto_wait": True}})
