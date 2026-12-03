# V4 interventions by task type

The interventions `InterventionAgentV4` uses for each task type
(`workarena_abstract/src/workarena_abstract/intervention_v4.py`). V4 extends the baseline
GenericAgent (gpt-4o-mini, 8/33). It does not build on the earlier intervention agents, and it runs
without the simulated user.

There are two kinds of intervention:
- **Prompt rule:** text added to the agent's instructions when the goal or the page calls for it.
- **Code:** a note computed from the page, or a check that sends a wrong action back to the
  model once with the reason ("Answer again in the same format").

Each task-type section ends with the V4 result (13/33 overall; full results in
`v4_intervention_results.md`).

## Every task type (core)

| | Intervention | Kind |
|---|---|---|
| C1 | Repair malformed element ids: `'[a47]'`, `a47`, or `'47'` when only `a47` exists → `'a47'`. A one-line instruction also says to write ids without brackets. | Code + prompt |
| C2 | Close a missing `</action>` tag. | Code |
| C3 | Feedback after each action: new URL / page did not change / what appeared. Two extra cases: the last action reported an error but the page changed ("it probably worked"), and a Submit/Order click did not go through (with any new error text). | Code note |
| C4 | Stall breaker: after 2 steps without progress, a wait, a scroll or a repeated action is sent back ("choose a different element or approach"). | Code check |
| C5 | Automatic wait (`noop`) while the page is loading or its content has just collapsed, up to 2 in a row. | Code |

## 1. Service catalog orders (9 tasks)

Deviations addressed: the results page is mistaken for the item page; the quantity is typed into the
page-number box.

- **Prompt rule (`order`, shown when the goal contains "order"):** "Search results are not the
  item's page: open the item's own link first. The quantity field and the order button are on the
  item's page. On the item's page, set the quantity field to the number in the goal, then click the
  order button. Before clicking it, read the quantity value in the page tree."
- **Code note on the results page:** "This is a search-results page, not the item's own page. Open
  the link [a146] 'iPad pro' to reach the item." It names the link that best matches the goal.
- **Code note on the results page:** "[a124], [a228]: page-number box of the result list, not a
  field for your values."
- **Code check:** an Order/Submit click is sent back when the Quantity field does not show the
  number from the goal.

**Result: 7/9** (baseline 4, intervention3 6). Both failures typed into the page-number box despite
the note.

## 2. Forms (5 tasks)

Deviations addressed: values from the prompt are paraphrased; lookup fields are misused; optional
fields are filled with made-up values; rejected submits go unnoticed.

- **Prompt rule (`form`, shown when the page has a Submit button and the task is not an order):**
  "Copy each value from the goal exactly, character for character (quoted text, names with
  hyphens). Split a person's name only at spaces. Put quoted text in the field that describes the
  record. Lookup fields: type the value with fill, then click the matching suggestion. Leave
  optional fields empty. Once the required fields and the goal's values are filled, click Submit."
- **Code note:** "Required fields on this form: X (filled), Y (empty)… All other fields are
  optional."
- **Code check before submit:** each quoted value in the goal must be the exact value of a text
  field. If it isn't, the submit is sent back. If the value is only in a lookup field, the agent is
  told to move it to the descriptive field.
- **C3:** a Submit click that did not go through is reported, with any new error text.

**Result: 3/5** (baseline 1, intervention3 2).

## 3. Dashboards / charts (4 tasks)

Deviation addressed: chart labels are misread (position number or category digits taken as the
value, a number given when the category was asked, the wrong chart read).

- **Prompt rule (`chart`, shown when the page has chart data-point labels):** "Use only the data
  points of the chart named in the goal. A label reads 'N. <category>, <value>.': N is only the
  position, the value is the number after the comma; digits in a category ('4 - Low') are part of
  the name. 'How many X' asks for the value of X; 'highest/lowest' asks for the category: answer
  with the name and its value. Compare all data points, then answer with send_msg_to_user in this
  step."
- No code check.

**Result: 1/4** (baseline 2, intervention3 3). The rule text is the same as in intervention3.
multi-chart-value cannot be solved: every bar is labelled "Assessment".

## 4. Menu navigation (1 task)

Deviation addressed: the agent browses submenus instead of filtering, and believes a spurious error.

- **Prompt rule (`menu`, shown when the goal starts with "take me to / go to / navigate to / bring
  me to"):** "Open the main navigation menu ("All"), type the page name into its filter box, then
  click the matching link. Do not browse submenus."
- **C3:** the spurious-error note ("the page did change, so it probably worked").

**Result: 1/1** (baseline 1, intervention3 0).

## 5. Impersonation (1 task)

Deviation addressed: the agent doesn't know impersonation is under the user-name button.

- **Prompt rule (`impersonate`, shown when the goal mentions impersonation):** "Actions on the
  signed-in account are in the user menu, the header button labelled with the current user's name.
  Open it, choose impersonation, type the person's name and pick the matching user."

**Result: 1/1** (baseline 0, intervention1 1, intervention2 0, intervention3 0).

## 6. Knowledge base search (1 task)

Deviation addressed: the agent browses categories instead of searching; acts before the page has
loaded.

- **Prompt rule (`lookup`, shown when the goal is a question and the page has no chart):** "Type key
  words from the question into the site's search box before browsing categories. If a result's text
  contains the answer, answer with send_msg_to_user; otherwise open the result's link (a link, not
  its heading)."
- **C5:** automatic wait while the page is loading.

**Result: 0/1.** It searched at step 0, but the article it opened did not contain the answer.

## 7. List sorts (6 tasks)

Deviations addressed: column headers are clicked (each click replaces the previous sort); look-alike
columns are substituted; bracketed ids.

- **Prompt rule (`sort`, shown when the goal contains "sort"):** "Clicking a column header sorts by
  that one field and replaces the previous sort. Instead open the filter panel ("Show / hide
  filter"), click "Add Sort" once per field in the goal's order, choose that field in the new sort
  row, then click Run. Use the field names from the goal; do not substitute a similar visible
  column."
- **C1:** id repair.

**Result: 0/6.** All 6 now open the filter panel and click Add Sort. They then fail at the field
chooser: `select_option` doesn't work on a searchable picker, and this rule has no picker guidance.

## 8. List filters (6 tasks)

Deviations addressed: the search box is used instead of the filter; the value is typed into the
field chooser; the open picker looks "disabled".

- **Prompt rule (`filter`, shown when the goal contains "show me only / only the / filter"):** "The
  list's search box only jumps to a position, it does not filter. Open the filter panel. For each
  condition choose the field, then the operator, then the value ("no X" means X is empty). Never
  type the value into the field chooser. A combobox with a list popup is a searchable picker: fill
  it with the field name, then click the matching option; expanded=True with disabled=True means
  it is open, not disabled. Add an AND condition between conditions and click Run once at the end."

**Result: 0/6.** All 6 open the filter builder but get stuck at the picker. Two of them (asset and
user) need about 20 steps against the limit of 15.
