# Deviation analysis: where failed trajectories leave the ground-truth path

**Study:** `2026-11-19_02-44_abstracted_diagnostic` (GPT-4o-mini, AgentLab GenericAgent, 33 WorkArena L1 tasks with abstracted prompts, 15-step limit). It covers the **25 failed episodes**. Step numbers refer to `2026-11-19_02-44_abstracted_diagnostic/trajectories/<task>/trajectory.md`.

**Question:**
- For each failure, at which step does the agent first leave the path that the abstracted benchmark's ground truth defines?
- If that step had been corrected, would the rest of the trajectory have lined up with the ground truth?

**This is an analysis, not a re-run.** The corrected actions below were not executed. The "would it align" verdicts are judgments made by following the reference path forward from the corrected step, using how the agent behaved in the rest of the episode as evidence.

---

## 1. Method

1. **Ground truth.** For each task, the ground truth is what the abstracted validator accepts (`workarena_abstract/src/workarena_abstract/validation.py`):
   - Form: a record is submitted in the right table, with the key fields named in the prompt.
   - Filter: the list's query selects exactly the target set of records.
   - Sort: the right fields, in the right order. Direction is ignored.
   - Order: the right single item, in the right quantity. Configuration is ignored.
   - Dashboard: the right count, percent or label in the final chat message.
   - Impersonation: any user with the requested first name.
   - Knowledge base: same as strict.
2. **Reference path.** For each episode, the shortest sequence of UI milestones that reaches that end state, using only actions in the agent's action space. **The agent has no `goto` action**, so routes that build a URL with a `sysparm_query` are not available. Each milestone is tagged with where its information comes from: the prompt, recoverable from the page, or unrecoverable (only the user knows it, and any plausible value passes the abstracted validator).
3. **Step-by-step alignment.** Every step is marked **on-path**, **neutral** (a harmless detour) or **off-path**. This is checked against the AXTree in `context/step_XX_prompt.md` and the per-step validation message, **not** against the agent's own account of what happened, which is often false.
4. **First deviation.** The first step after which the agent is no longer on any valid route.
5. **Correction.** The action that should have been taken at that step, written with the real element ID from that step's AXTree.
6. **Alignment verdict:**
   - **Aligns:** one correction is enough to reach the goal.
   - **Aligns with a 2nd fix:** a second, predictable deviation follows, and that is named too.
   - **Does not align:** the goal can't be reached even with the correction.

Four parallel reviewers each took one group of task types and read the trajectories. Their key evidence claims were then checked against the raw context files: element roles, visibility tags, URLs and validation messages (§7).

---

## 2. Summary

### All 25 failures

| Task | First deviation | What the agent did | Correct action at that step | Info available? | Verdict |
|---|---|---|---|---|---|
| create-hardware-asset | 1 | `click('a182')` on a type-ahead field, then waits for a dropdown that never opens | `fill('a182', 'Computer', True)`, then pick the suggestion | Category inferable | Aligns with 2nd fix |
| create-incident | 2 | `noop` "verify" while mandatory **Caller** is empty | `fill('a182', 'System Administrator', True)` | Yes (prompt + page) | Aligns with 2nd fix |
| create-problem | 4 | Invents 9 "required" fields; only Problem statement is required and it is filled | `click('a87')` Submit | Yes | **Aligns** |
| create-user | 5 | Fills invented optional fields; all 4 mandatory fields are already filled | `click('a86')` Submit | Yes | **Aligns** |
| impersonation | 0 | Unclosed `<action>` tag on all 4 retries, so the episode ends | `click('150')` user menu | Button visible; where impersonation lives is not shown on the page | Aligns with 2nd fix |
| knowledge-base-search | 4 | `noop` on a loaded results page that has no legal articles | `fill('205', 'legal consultations')`, then Enter | Yes | Does not align (environment) |
| order-apple-mac-book-pro15 | 3 | `noop`: believes the search-results page is the item page | `click('a146')` item link | Yes | **Aligns** |
| order-development-laptop-p-c | 2 | `click('a169')` Preview on the results page | `click('a146')` | Yes | **Aligns** |
| order-ipad-mini | 2 | `noop` on the results page | `click('a220')` "iPad mini" (not the Belkin case) | Yes | Aligns with 2nd fix |
| order-sales-laptop | 2 | `noop` on the results page | `click('a146')` | Yes | **Aligns** |
| order-standard-laptop | 2 | `noop` on the results page | `click('a146')` | Yes | **Aligns** |
| multi-chart-min-max | 0 | Clicks the chart; treats the data-point text as images | `send_msg_to_user('… 2026-09-21 (9)')` | Yes, all 22 values are in the AXTree | **Aligns** |
| multi-chart-value | 0 | Clicks the wrong widget; no correct action exists | None the agent could take: every bar is labelled "Assessment" | **No** (missing from AXTree) | Does not align (environment) |
| filter-asset-list | 1 | `click('a1018')` "Run filter", believing it adds a condition | `click('a1082')` field chooser | Chooser present but not tagged `visible` | Does not align (~22 steps needed) |
| filter-change-request-list | 1 | `select_option('a61', 'Normal')` on the field-search listbox | `click('a1153')` field chooser | Column names need domain knowledge | Aligns with 2nd fix (1 step to spare) |
| filter-hardware-list | 1 | `select_option('a60', 'Company')` on the field-search listbox | `click('a1104')` field chooser | Yes | Aligns with 2nd fix |
| filter-incident-list | 0 | `fill('a75', 'Software')` in the search box, never submitted | `click('a47')` Show / hide filter | Yes, but the page points to the wrong column | Aligns with 2nd fix |
| filter-service-catalog-item-list | 1 | `noop`: typed "Report Outage" but never pressed Enter | `press('a73', 'Enter')` | Yes | Aligns with 2nd fix |
| filter-user-list | 1 | `noop`, then clicks "Run filter" on an empty builder | `click('a1005')` field chooser | Chooser present but not tagged `visible` | Does not align (~18 steps needed) |
| sort-asset-list | 0 | `click('a211')` column header (a single sort) | `click('a47')` Show / hide filter, then Add Sort | Yes | Aligns with 2nd fix (tight) |
| sort-change-request-list | 0 | `click('[a220]')`: malformed ID, wrong column (Risk) | `click('a48')` | Yes | Does not align (likely) |
| sort-hardware-list | 0 | `click('a257')` column header | `click('a47')` | Yes | Aligns with 2nd fix |
| sort-incident-list | 0 | `click('a250')` **Short** description header | `click('a48')` | Yes | Aligns with 2nd fix |
| sort-service-catalog-item-list | 0 | `click('a198')` header; flips the existing sort | `click('a47')` | Yes | Aligns with 2nd fix (tight) |
| sort-user-list | 0 | `click('45')`: frame prefix dropped, nothing opens | `click('a47')` | Yes | Aligns with 2nd fix |

### Verdicts

| Verdict | Count | Episodes |
|---|---|---|
| Aligns after one correction | **7** | create-problem, create-user, 4 catalog orders, multi-chart-min-max |
| Aligns with a second fix | **13** | create-hardware-asset, create-incident, impersonation, order-ipad-mini, 4 filters, 5 sorts |
| Does not align | **5** | 2 caused by the environment (multi-chart-value, knowledge-base-search), 2 over the step budget (filter-asset, filter-user), 1 by repeated malformed IDs (sort-change-request) |

### When the deviation happens

| First deviation at step | Episodes |
|---|---|
| 0 | 10 (all 6 sorts, filter-incident, impersonation, both multi-chart) |
| 1 | 6 (5 filters, create-hardware-asset) |
| 2 | 5 (create-incident, 4 catalog orders) |
| 3–5 | 4 (order-macbook, create-problem, knowledge-base-search, create-user) |

**21 of 25 failures leave the path within the first 3 steps (0–2).** The 12–15 steps of looping that follow, and that dominate the trajectories, come *after* the deviation: a later step is never the point where a run first goes wrong.

### Main findings

1. **There is one deviation point per task type, and it is the same in every episode of that type.**

| Task type | Shared deviation point | Correction that would apply to all of them |
|---|---|---|
| Catalog order (5) | The first step on the **Catalog Search Results** page. The agent believes it is on the item page. | "On the results page, click the item link whose name matches the request." The successful episodes do exactly this (`click('a146')`). |
| List sort (6) | **Step 0**: clicks a column header (a single sort) instead of opening the filter builder. | "Multi-field sort: Show / hide filter → Add Sort per field → Run." |
| List filter (6) | **The first action after the filter panel opens**: the field chooser is never clicked. | "Click `-- choose field --`, pick a field, set value, Add AND, Run." |
| Form (4) | **When to submit.** It does not fill the mandatory field it can't name, or it keeps filling optional fields after the mandatory ones are done. | "Fill the fields marked *Mandatory*, then click Submit." |

2. **Correcting the deviation makes the trajectory realign completely in 7 episodes.** After those corrections, every remaining milestone is something the agent already did correctly elsewhere: picking a quantity, clicking Submit, sending a message. The catalog case is the clearest. With the item link clicked, the path is the same 5-step path as the three successful catalog episodes.

3. **In 13 episodes a second deviation follows, and it is predictable from the same episode.** The second fix is usually one of three things:
   - **Value → column mapping** (filters): "Pending transfer" belongs in Substate, not State; "Software" belongs in Assignment group, not the visible Category column.
   - **Driving a type-ahead field** (hardware asset, impersonation): fill, then click the suggestion.
   - **"Verify by waiting" instead of finishing** (iPad, create-incident): click Order Now or Submit straight after the last field.

4. **Two kinds of failure can't be fixed by correcting a step.**
   - **Environment (2).** In multi-chart-value, the chart's category labels are not in the AXTree. Every bar reads `image 'N. Assessment, value.'`, and "Basic Platform" appears only in the goal. In knowledge-base-search, the right article appears in the results only as a hidden button with no element ID. These need a change to the observation, not to the agent.
   - **Step budget (2).** filter-asset (5 conditions, about 22 steps) and filter-user (4 conditions, about 18 steps) can't be done in 15 steps through the condition builder, even with no mistakes. Under this action space and step limit, the ground truth for these two tasks can't be reached.

5. **The abstracted prompt is the cause of the first deviation in 5 of 25.** Three are clear: create-incident (the Caller value has no field name), create-problem and create-user (without a field list the agent can't tell when the form is done). Two are partial: filter-change-request and filter-incident, where the unlabelled values pushed the agent toward the wrong control. In 3 more the abstraction causes the **second** deviation, through value → column mapping (filter-hardware, filter-incident) and the model name put into Display name (create-hardware-asset). In the remaining episodes, including all catalog orders, sorts and dashboards, the agent leaves the path before any missing information matters.

---

## 3. Catalog orders (5 of 5 share one deviation)

**Reference path:**
1. Search for the item.
2. Click the suggestion, which opens the **Catalog Search Results** page.
3. Click the item link.
4. `select_option` Quantity.
5. Order Now.

About 5 steps. The configuration is unrecoverable, but it isn't checked. The successful episodes (apple-watch, loaner-laptop, developer-laptop) follow exactly this path.

**Deviation.** All five failures reach the results page by step 2, or step 3 for MacBook. The page has `[a61] heading 'Catalog Search Results:'` and the item link `[a146]`, or `[a220]` for iPad. It has no Quantity box and no Order Now button. Each agent states it is "on the product details page" and then waits, scrolls or clicks Preview:

| Episode | Deviation | Trace after it |
|---|---|---|
| macbook-pro15 | 3 `noop` | noop ×2, scroll ×4, Preview, noop, scroll ×3 → out of steps, `[a146]` still present |
| development-laptop-pc | 2 Preview | Preview, price cell ×3, Service Catalog ×3, fill error, reset at 11, back to the item page at step 15 (too late) |
| ipad-mini | 2 `noop` | noop ×2, scroll ×3, **recovers at 8** (item page), noop ×2, sets Quantity at 11, then **noop ×3 instead of Order Now** |
| sales-laptop | 2 `noop` | noop ×4, scroll ×2, Preview, noop ×4, Preview |
| standard-laptop | 2 `noop` | noop ×4, scroll ×3, Preview, noop ×3 |

**Correction:** `click('a146')` (`'a220'` for iPad). This leaves 9–12 steps for a path that needs about 3.
- **Aligns** for 4 of the 5.
- iPad needs a second fix as well, `click('a293')` Order Now straight after setting the quantity. The episode itself shows this second deviation.
- Not verified: whether the laptop items have required configuration fields with no default. Their item pages never appeared in an observation. The iPad item page has defaults already selected.

The intervention run's "page check" instruction targeted this exact belief, and catalog went from 4/9 to 7/9 there ([intervention_results.md](intervention_results.md)).

---

## 4. List sorts (6 of 6 deviate at step 0)

**Reference path:**
1. Show / hide filter (`a47` or `a48`; visible and labelled in every start page).
2. **Add Sort** and choose the field. Repeat for each field.
3. Run.

The validator reads ORDERBY terms from the query. A column-header click doesn't show up there, and a second header click replaces the first. So with 2–3 fields, header clicks can never succeed. Without `goto`, the builder is the only route.

Estimated steps:
- 2 fields: about 8.
- 3 fields: about 11, out of 15.

These are estimates: no episode in the run ever clicked Add Sort, so the sort-row AXTree has not been observed.

**Deviation.** Step 0 in all six. The agent plans to "click the column headers in order":
- In 4 episodes, the step-1 AXTree shows a sort icon on the clicked column, so a **single-field sort was applied**. The validator can't count it for a multi-field task.
- Several requested fields are **not visible columns**: Quantity (asset, hardware), Phase and Justification (change request), Description (incident, where the agent sorted by *Short* description), and both Country code and Manager (user). The agent still claimed to see them.
- Two episodes add element-ID errors:
  - change-request: the bracketed `'[a220]'`, five times, despite the error message.
  - user: `'45'` instead of `'a45'`, and later `'47'` instead of `'a47'`, which navigated to the home page.

After step 0, four episodes wait (`noop`) for the remaining 14 steps to "verify the sort".

**Correction:** `click('a47')` or `click('a48')`.
- 2-field tasks (hardware, incident, user) fit the budget with room for one more slip.
- 3-field tasks (asset, catalog) need about 11 of the 14 remaining steps, so any second slip uses up the budget.
- change-request is rated **does not align**: the malformed-ID habit is very likely to recur on the next element.
- The predictable second deviation in all of them is operating the builder. The same agent clicked Run filter instead of adding a row in the filter tasks (§5).

---

## 5. List filters (first action after the panel opens)

**Reference path:**
1. Show / hide filter.
2. For each condition: click `-- choose field --`, pick the field in the select2 list, set the operator or value, then "Add AND".
3. Run.

Estimated cost:
- empty, choice or boolean conditions: about 3 steps each
- reference fields (fill, then pick from autocomplete): about 4 steps each

**Deviation.** In 4 of 6 episodes (asset, change request, hardware, user) the agent opens the panel correctly at step 0. It then **never clicks the field chooser.** Instead it uses:

| Episode | Instead of the chooser | Result |
|---|---|---|
| asset | `click('a1018')`, believing it is "add condition" (it is `button 'Run filter'`) | empty run, panel closes; repeated at 4 and 10 |
| change-request | `select_option('a61', 'Normal')` on the "Search a specific field" listbox | timeout; then column headers |
| hardware | `select_option('a60', 'Company')` ×6 on the same listbox | listbox value changes, query stays empty; agent says "filter set" |
| user | noop ×2, then Run filter on an empty builder | alternates opening the panel and running it empty until the end |

The other two never open the builder:
- **incident** types "Software" into the search box with the field set to Number, and never submits it.
- **catalog** types "Report Outage" into the search box. The field is already set to Name, so that route was workable, but it never presses Enter.

**An environment trigger.** The field chooser (`[a1082] combobox '… -- choose field --', clickable, hasPopup='listbox'`) has **no `visible` tag** in the AXTree. Only its parent gridcell has the tag, and in asset step 1 that gridcell is missing as well. Every other control the agent used *is* tagged `visible`. This plausibly explains why GPT-4o-mini avoids the chooser.

**Will it align?**

| Episode | Steps needed | Verdict | Second deviation |
|---|---|---|---|
| hardware | ~13 | Aligns with 2nd fix | "Pending transfer" → **Substate**, not State (shown at steps 3 and 6) |
| incident | ~11 | Aligns with 2nd fix (low confidence) | "Software" → **Assignment group**. The page invites the wrong answer: a visible Category column contains `gridcell 'Software'`. "Recoverable" is a generous label here. |
| catalog | ~5 (search-box route) | Aligns with 2nd fix | switch the field to Short description before the second value |
| change-request | ~14 | Aligns with 2nd fix (1 step to spare) | Normal → **Type**, Network → **Assignment group**. The agent planned Priority and Risk. |
| asset | **~22** | Does not align | Over budget even with no mistakes |
| user | **~18** | Does not align | Over budget, and the goal was misparsed ("no system", "Finance set to false") |

---

## 6. Forms, impersonation and knowledge base

### create-incident (deviation at step 2)
- **Prompt:** *Log an incident for System Administrator: "ATF : Test1"*.
- **Reference path:** Caller → Short description → Submit.
- **Trace:**
  - Step 0 fills Short description, which is on the path. The step-0 reasoning already notes that Caller is mandatory, but the plan leaves it out.
  - Step 1 fills Description (harmless).
  - From step 2 on: `noop` ×13, while `[a182] searchbox 'Mandatory - must be populated before Submit Caller'` stays empty and `[a86] Submit` is visible.
- **Correction:** `fill('a182', 'System Administrator', True)`. Second fix: `click('a86')`. The step-2 plan already said to submit, but the agent waited instead.
- **Cause:** the abstracted prompt. "for System Administrator" is never mapped to Caller.

### create-problem (deviation at step 4)
- **Reference path:** Problem statement (`a484`, the only required field) → Submit.
- **Trace:** steps 0–3 fill it, plus a harmless Category and Description. From step 4, the agent works on 9 "required" fields that are not marked required. The page content drops at step 8, and the agent keeps acting on remembered element IDs.
- **Correction:** `click('a87')`. **Aligns**: the record is created four steps before the content drop.
- **Cause:** the abstracted prompt. Without a field list, the agent can't tell when the form is finished.

### create-user (deviation at step 5)
- **Trace:** steps 0–3 fill all 4 mandatory fields (User ID and Email are invented, which is acceptable because they are unrecoverable). Steps 4–5 fill invented optional fields. The content drops at step 6, and the agent waits until the end.
- **Correction:** `click('a86')`. This is already correct at step 4, and step 5 is the last step at which the agent could still submit. **Aligns.**
- **Cause:** as for create-problem.

### create-hardware-asset (deviation at step 1)
- **Trace:**
  - Step 0 fills the serial number.
  - Step 1 *clicks* the Model category type-ahead `a182`, which can only be typed into, so no options ever appear.
  - At step 7 it puts the model name into the read-only Display name instead of Model (`a202`).
  - At step 9 a dialog appears and the form resets. Steps 11–14 act on the false memory "serial number already filled".
- **Correction:** `fill('a182', 'Computer', True)`, then pick the suggestion.
- **Second fix:** Model goes in `a202`, not Display name.
- **Verdict:** aligns with 2nd fix. It finishes about step 5, before the step-9 reset.

### impersonation (deviation at step 0)
- **Trace:** the reply is missing `</action>` on all 4 retries, so the episode ends at step 0. The action it intended, `click('79')` "More menus", was also off the path.
- **Correction:** `click('150')` (the user menu), then Impersonate user, type "Derek", and pick him.
- **Verdict:** aligns with 2nd fix, low confidence. The user picker is a type-ahead field, which is the same control the agent mishandled in create-hardware-asset.

### knowledge-base-search (deviation at step 4)
- **Trace:**
  - The agent browses into *Company Protocols*.
  - At step 4 the results are fully loaded ("11 Results", nothing legal), and it waits.
  - The content drops at step 5. The global search box `[205]` still worked, which the agent's own recovery at steps 12–13 shows.
- **Correction:** `fill('205', 'legal consultations')`, then Enter.
- **Verdict:** **does not align.** On the results page, the matching article ("Legal Affairs and Consulting…") appears only as a hidden button with no element ID, so it can't be opened.
- **Cause:** a misread page state, followed by an environment fault.

---

## 7. Checks against the raw files

These claims were checked directly in `context/step_XX_prompt.md`:

| Claim | Evidence |
|---|---|
| No `goto` action | absent from the step-0 action space |
| Sort header click applied a single sort (sort-asset) | step 1: `columnheader 'Model category  …'` (sort icon), button focused |
| sort-user `'47'` ≠ Show / hide filter | `[a47] button 'Show / hide filter'` vs `[47] generic, live='assertive'`; URL becomes `/now/nav/ui/home` at step 6 |
| Catalog failures are on the results page | sales-laptop step 2: `[a61] heading 'Catalog Search Results:'` |
| Min-max answer was visible | step 0: `image '21. 2026-09-21, 9. Open.'`, the unique maximum among 22 points |
| Chart label missing (multi-chart-value) | "Basic Platform" appears only in the goal and the agent's own text; bars read `image '1. Assessment, 46.'` |
| create-incident Caller empty at step 2 | `[a182] searchbox 'Mandatory - must be populated before Submit Caller'`, no value; `[a86] Submit` visible |
| filter-asset `a1018` is Run filter; chooser untagged | `[a1018] button 'Run filter', clickable, visible`; `[a1082] combobox … -- choose field --, clickable, hasPopup='listbox', expanded=False` (no `visible`) |
| filter-hardware used the search listbox | `[a60] listbox 'Search a specific field of the Hardware list'`, with `[a1104]` chooser present |
| filter-incident "Software" trap | visible `columnheader 'Category'` |
| filter-catalog search never submitted | step 1: `'Unfiltered Catalog Items list … 191 records'` with `[a73] searchbox value='Report Outage'` |

---

## 8. Differences from failure_chains.md

[failure_chains.md](failure_chains.md) codes where each failure *started*, by stage. This analysis agrees on the stage in most episodes. It differs in these places:

| Episode | failure_chains.md | Here | Why |
|---|---|---|---|
| sort-asset, -hardware, -incident, -catalog | "the click applies no sort" | a single-field sort **was** applied | sort icon in the step-1 AXTree; the multi-field validator can't count it |
| sort-change-request | TI (bracketed ID) | plan/grounding at step 0, with TI on top | even a valid `a220` would have sorted by Risk, which wasn't requested |
| sort-user | clicks the outer page's Actions button | no `[45]` Actions element exists; nothing opened | the step-0 AXTree |
| create-incident | origin step 0 | first off-path **action** at step 2 | the misreading is in the step-0 plan, but the step-0 action was correct |
| create-user | origin step 4 | step 5 (step 4 is equally correctable) | step 5 is the last step at which the agent could still submit |
| knowledge-base-search | EI(5) | step 4 | the agent stopped acting before the drop, and global search kept working during it |
| filter-service-catalog-item | GI(0), "treated as keywords" | step 1 (no Enter) | with Name preselected, step 0 was a usable route |
| filter-user | GI(0) | the builder is never used (step 1/3) | the failure never reached value mapping |
| filter-asset | "the field selector is visible" | the chooser is **not** tagged `visible` | AXTree |

---

## 9. What this means for aligning trajectories with the ground truth

- **Catalog orders and the two "when to submit" forms can be brought back on path with a single targeted correction.**
  - The correction is the same for every episode of that type, and the information the agent needs is on the page.
  - These failures come from the agent misreading the page state, not from the vague prompt (catalog) or from not knowing when the task is done (forms).
- **Sorts and filters need two kinds of correction:**
  - **UI knowledge** about ServiceNow's filter builder: Add Sort, the field chooser, select2. This is not shown on the page, and the chooser isn't even tagged `visible`.
  - **A value → column mapping.** This is where the abstracted prompt really matters, and it could be resolved by asking the user. The ask-the-user option in the intervention run was never used.
- **Some failures are outside the agent's control:**
  - chart labels missing from the AXTree, and article links without element IDs;
  - 4–5-condition filters that need more than 15 steps through the builder, even with no mistakes.

  These are limits of the benchmark setup and should be reported as such, not counted as agent failures.

---

## 10. Caveats

- **No counterfactual re-runs were done.** "Aligns" means the remaining reference path is short, every action on it is one the agent performed correctly elsewhere, and the budget fits. It does not mean the corrected episode was run and succeeded.
- **Some step counts are estimates.** No episode ever opened an Add Sort row or a filter operator dropdown, so the step counts for the builder path are estimates. "Over budget" for filter-asset and filter-user is the clearest result here, but it is still an estimate.
- **The trajectories were read by four model reviewers, one per task type.** Their key evidence claims were spot-checked against the raw files (§7). Judgments that can't be checked, such as which second deviation is "likely", are theirs and were not cross-rated.
- **Each task was run once (one seed).**
