# Failure chains: abstracted-prompt pilot

**What this is:** a recoding of the 25 failures from [error_analysis.md](error_analysis.md) as chains, not single labels. Each chain starts where the failure first began, passes through the stages it spread through, and ends where the episode actually failed.

**Data:** the same study, `2026-11-19_02-44_abstracted_diagnostic` (GPT-4o-mini, GenericAgent, 33 L1 tasks with abstracted prompts, 25 failures). Step numbers below refer to `trajectories/<task>/trajectory.md`.

---

## How the chains were coded

**Stages.** Each link in a chain is one of the stages in the failure taxonomy:

| Code | Stage | What it means in a web agent |
|---|---|---|
| GI | Goal interpretation | Misreads what the user wants, including which field a value belongs to, or when the task counts as done |
| PL | Planning | Picks a method that can't reach the goal, or invents unnecessary subtasks |
| SE | State estimation | Believes something about the page or its progress that isn't true |
| TS | Tool selection | Uses the wrong UI control or mechanism for the job (e.g., the search box instead of the filter builder) |
| TI | Tool invocation | Uses the right kind of action, but with a wrong element ID, wrong target or malformed output |
| EI | Environment interaction | The page or its captured content (the AXTree) is broken, stale or missing what the agent needs |
| ME | Memory | Keeps and reuses a fact that has become false (a stale element ID, "field already filled") |

Coordination, security and human oversight don't come up here, because this is a single agent with no other agents, no injected content and no human in the loop.

**Rules.**
- **Origin:** the first agent mistake, or the first real environment fault (the page content disappearing, labels missing). Page features that only *set up* a mistake are listed as **triggers**, not origins. Examples are a results page that looks like a product page, or a sort field that isn't a visible column.
- **End:** what actually ended the episode. In 24 of 25 it was running out of the 15-step budget.
- **Stall:** a final stretch where the agent repeats a wait or the same click. Its reasoning is copied almost word for word from step to step. Nearly every chain ends this way, so it is the shared tail of the chains, not a separate stage. A stall is coded ME only when the agent acts on a specific stale fact.
- **Abstraction role:** whether the abstracted prompt was the **origin**, **contributed** to a later link, or was **not reached** (the episode failed before the missing information mattered).

---

## 1. Summary

### Where failures start

| Origin stage | Failures | Which ones |
|---|---|---|
| GI: goal interpretation | **8** | create-incident, create-problem, create-user, filter-change-request, filter-incident, filter-catalog-item, filter-user, sort-incident |
| SE: state estimation | **6** | all 5 catalog-order failures, multi-chart-min-max |
| TI: tool invocation | **4** | create-hardware-asset, sort-change-request, sort-user, impersonation |
| PL: planning | **3** | sort-asset, sort-hardware, sort-catalog-item |
| TS: tool selection | **2** | filter-asset, filter-hardware |
| EI: environment | **2** | multi-chart-value, knowledge-base-search |

### Where failures end

| End | Failures |
|---|---|
| Stall until the step budget runs out | 22 |
| Recovered, but ran out of steps before finishing | 2 (order-ipad-mini, knowledge-base-search) |
| Fatal format error at step 0 | 1 (impersonation) |

### Main findings

1. **The stall is almost never where a failure starts.** The error analysis counted loops in 22 of 25 failures, the most of any error type. In the chain view, a loop is never the origin. It is how a chain ends once the agent holds a false belief and has no action that would correct it.
2. **Most chains pass through a false belief (SE).** 21 of 25 chains contain at least one SE link, whatever their origin. Typical beliefs are "I'm on the product page", "the list is sorted" and "the filter is set". The agent then "verifies" by waiting, and the wait never contradicts the belief, so the chain locks in.
3. **The abstraction is the origin in 7 failures and contributes in 2 more.** All 9 are forms or list filters. In the other 16 it was never reached. Abstraction-origin chains:
   - create-incident, create-problem, create-user
   - filter-change-request, filter-incident, filter-catalog-item, filter-user

   It contributes later in create-hardware-asset and filter-hardware.
4. **Each task type has one typical chain.**

| Task type | Typical chain |
|---|---|
| Catalog order | Look-alike page (trigger) → SE "I'm on the item page" → stall |
| List sort | PL (sort by clicking column headers) → TI (the click applies no sort) → SE "it's sorted" → stall |
| List filter | GI (unlabeled values) or TS (wrong control) → SE "the filter is set" → stall |
| Form | GI (which field? when is it done?) → PL (invents fields) → EI (page content drops) → stall |

5. **ME links show up only after the environment changes under the agent.** Examples: a form resets, an element ID disappears, or the page content drops. The agent keeps acting on what it remembers.

### Differences from the error analysis

The chain coding changes two calls about the abstraction:
- **create-user** becomes abstraction-origin. The detour to invent placeholder fields (steps 4–5) used the steps in which the agent could have submitted, before the page content dropped at step 6.
- **filter-asset-list** becomes "not reached". The agent never got as far as matching values to fields.

The total stays at 9.

---

## 2. Chains by task type

Notation: `STAGE(step)` with a short description, then `→`. *Trigger* marks a page feature that set up an error, not an error itself.

### Forms (4 failures)

**create-incident (seed 71)** · origin GI · abstraction: **origin**
> GI(0) "for System Administrator" is never mapped to Caller, although the agent notes Caller is mandatory → PL(2) the plan's next step is "verify", which no action can do → SE(2–14) the agent believes the form is ready except for verification → stall: `noop` × 13
- Prompt: "Log an incident for System Administrator: "ATF : Test1""

**create-problem (seed 20)** · origin GI · abstraction: **origin**
> GI(4) without a list of fields, the agent can't tell when the form is done; Problem statement is filled and Submit is visible → PL(4) invents 9 "required" fields → TI(4–7) repeats `focus` on First reported by to "check its value" → EI(8) page content drops from 264 elements to 15 → ME(8) fills "John Doe" into a remembered ID → TI(10) `select_option` on a222, which is Category, not Subcategory; times out → stall

**create-user (seed 614)** · origin GI · abstraction: **origin**
> GI(4) doesn't know when the form is done → PL(4–5) fills made-up Title ("User Title") and Department ("Department Name") → EI(6) page content drops from 148 elements to 16 → SE(6–14) waits for "validation messages" → stall: `noop` × 9
- There are two separate strands here, the over-filling and the page drop. The over-filling used up the steps in which the agent could have submitted.

**create-hardware-asset (seed 700)** · origin TI · abstraction: **contributed**
> TI(1) clicks the type-ahead Model category field and waits for a dropdown instead of typing → SE(2–6) believes options are loading; waits and clicks again → GI(7) puts the model name into Display name instead of Model → EI(9) page content drops to 19 elements for one step → TI(9) clicks a page-header element ('256') as "refresh"; times out → ME(11–14) "serial number is already filled" after the form reset → stall: `click('a184')` × 4

### List filter (6 failures)

**filter-change-request-list (seed 214)** · origin GI · abstraction: **origin**
> GI(0) "Normal and Network" read as Priority = Normal, Risk = Network; it should be Type and Assignment group → TS(1–6) uses `select_option` and clicks on elements that aren't filter controls → ME(4–8) reuses stale ID a205 ("Could not find element") → stall: `click('a2726')` × 5

**filter-incident-list (seed 458)** · origin GI · abstraction: **origin**
> GI(0) the unlabeled values "Software" and "Fred Luddy" are treated as keywords → TS(0) types into the list's search box → SE(1–14) believes it is scanning a filtered list → stall: `noop`, then `scroll` × 10

**filter-service-catalog-item-list (seed 87)** · origin GI · abstraction: **origin**
> GI(0) the unlabeled values are treated as keywords → TS(0, 3) types both values into the search box, one after the other → SE(1–14) waits for "search results to update" → stall: `noop` × 11

**filter-user-list (seed 372)** · origin GI · abstraction: **origin**
> GI(0) "no default perspective and system and Finance …" is read as "no system" and "Finance set to false" → TS(3) clicks "Run filter" to "apply" conditions that don't exist → SE(4–14) believes the filter panel has just opened and its controls are pending → stall: alternates between "Run filter" and the panel toggle, then `noop`

**filter-hardware-list (seed 330)** · origin TS · abstraction: **contributed**
> TS(1) uses the "Search a specific field" dropdown (a60) as if it built filter conditions → GI(3) maps "Pending transfer" to State; it should be Substate → SE(2–7) "I have successfully set the filter for Company…" while the query is empty → TS(7) clicks "Run filter" on the empty query → SE(8–14) waits for filtered results → stall: `noop` × 7

**filter-asset-list (seed 466)** · origin TS · abstraction: **not reached**
> TS(1) clicks "Run filter", believing it adds a condition; the field selector is visible → SE(2) believes a condition row is open → TI(2) clicks a non-visible element → TS(3–9) toggles the filter panel × 5 → ME(12–14) reuses ID a1018 after it is gone ("Could not find element") → stall

### List sort (6 failures)

In all six, the final check reported "Incorrect sort fields: []": no sort was ever applied. Sort direction was removed from the abstracted prompt, but no episode got far enough for that to matter.

**sort-asset-list (seed 99)** · origin PL · abstraction: **not reached**
> PL(0) sorts by clicking column headers one at a time, which can't give a sort on several fields → TI(0) clicking the header applies no sort → SE(1–14) believes the list is sorted and "verifies" → stall: `noop` × 14
- Trigger, never reached: Quantity isn't a visible column.

**sort-hardware-list (seed 663)** · origin PL · abstraction: **not reached**
> PL(0) header-click plan → TI(0) the header click applies no sort → SE(1–14) "verify sorting" → stall: `noop` × 14

**sort-service-catalog-item-list (seed 661)** · origin PL · abstraction: **not reached**
> PL(0) header-click plan → TI(0) the header click applies no sort → SE(1–14) "verify alphabetical order" → stall: `noop` × 14

**sort-incident-list (seed 130)** · origin GI · abstraction: **not reached**
> *Trigger:* Description isn't a visible column → GI(0) substitutes "Short description" → TI(0) the header click applies no sort → SE(1–14) "verify sorting" → stall: `noop` × 14
- The original prompt also says "Description", so this substitution doesn't come from the abstraction.

**sort-change-request-list (seed 871)** · origin TI · abstraction: **not reached**
> TI(0) writes the ID with brackets, `click('[a220]')` → ME(1–4) repeats the same malformed ID despite the error each time → SE(1–9) blames the columns being invisible, not its own ID format → GI(6–9) drops the goal and tries Priority, Risk, Impact and Assigned to instead → stall: `noop` × 5

**sort-user-list (seed 308)** · origin TI · abstraction: **not reached**
> TI(0–4) writes '45' instead of 'a45' and clicks the outer page's Actions button × 5 → TI(5) clicks '47', which leaves the list for the home page → SE(6–14) believes it is still on the user list → TS(7–13) clicks unrelated buttons (All, More actions, Show help, Refresh dashboard, notifications) → stall

### Service catalog order (5 failures)

In all five the trigger is the same: choosing the item from the search suggestions opens a **Catalog Search Results** page that looks like the item page. The heading says so, and the item link is visible.

**order-sales-laptop (seed 385)** · origin SE · abstraction: **not reached**
> *Trigger:* look-alike results page → SE(2) believes it is on the item page → SE(2–13) looks for a Quantity field that isn't there; waits and scrolls → TS(9, 14) clicks "Preview" → stall

**order-apple-mac-book-pro15 (seed 276)** · origin SE · abstraction: **not reached**
> *Trigger:* look-alike results page → SE(3) believes it is on the item page → SE(3–14) `noop`, `scroll` and "Preview" looking for Quantity → stall

**order-standard-laptop (seed 191)** · origin SE · abstraction: **not reached**
> *Trigger:* look-alike results page → SE(2) believes it is on the item page → SE(9–10) believes `scroll(0, 0)` refreshed the page → TS(11) "Preview" → stall: `noop` × 3

**order-development-laptop-p-c (seed 160)** · origin SE · abstraction: **not reached**
> *Trigger:* look-alike results page → SE(2) believes it is on the item page → TI(4–6) clicks a210 three times, believing it is an Order button; it is the price cell ('$1,100.00') → SE(5–7) expects an order confirmation → TS(7–9) goes to the Service Catalog home → TI(10) `fill` on an element that isn't an input → re-searches, but runs out of steps

**order-ipad-mini (seed 413)** · origin SE · abstraction: **not reached** · end: **recovered, didn't finish**
> *Trigger:* look-alike results page → SE(2) believes it is on the item page → SE(2–7) waits and scrolls → *recovery*(8) clicks the item row and reaches the real item page → sets quantity to 3 (11) → PL(12–14) "verify the quantity" with Order Now visible → out of steps

### Dashboard (2 failures)

**multi-chart-min-max-retrieval (seed 435)** · origin SE · abstraction: **not reached**
> SE(0–2) misreads the observation: the chart values are in the AXTree as text (`image '…, 9. Open.'`), but the agent decides they are images it must "analyze" → TS(0–12) clicks the chart and its SVG region to "access" the data → stall: `click('a1821')` × 11, then `hover`

**multi-chart-value-retrieval (seed 102)** · origin EI · abstraction: **not reached**
> EI(0) the category labels are missing from the AXTree, so the question can't be answered from the page text → TS(1–14) opens the chart menu again and again → stall: `click('a1022')` × 14

### Knowledge base (1 failure)

**knowledge-base-search (seed 121)** · origin EI · abstraction: **not reached** · end: **recovered, didn't finish**
> EI(5) after the agent opens the Company Protocols KB, the page content drops from about 100 elements to 14 → SE(5–11) believes the content is still loading → stall: `noop` × 7 → *recovery*(12–13) switches to the KB search box → results page at step 14, out of steps

### Menu (1 failure)

**impersonation (seed 343)** · origin TI · abstraction: **not reached** · end: **fatal at step 0**
> TI(0) all 4 tries end with an unclosed `<action>` tag, so no action can be read and the episode ends

---

## 3. What the chains suggest for interventions

There are two places to cut a chain. Fixing the **origin** stops a chain from starting. Breaking the **tail** stops a chain that has already started from running out the step budget.

| Where | Fix | Chains it targets |
|---|---|---|
| Origin GI | Clarifying question, or match the prompt's values to empty mandatory fields | 7 abstraction-origin chains |
| Origin SE | Check the page heading or URL before acting; click through search results | 5 catalog chains |
| Origin PL/TS | Task-type hints: how to filter (condition builder), how to sort (Add Sort) | 3 sort + 2 filter chains |
| SE in the middle | Replace "verify" with an action that checks: re-read the field value, check the URL query | the 21 chains with SE links |
| Tail | Detect repeated actions or copied reasoning and force a different action | 22 stall endings |
| EI | Fix the page-content drop (embedded frame capture) | 4 chains with a page drop |

Two of these ideas are new compared with [error_analysis.md](error_analysis.md):
- **Target the SE links.** A false belief sits in the middle of 21 chains, whatever their origin. That makes it the most common place a chain could still be stopped. The agent's own "verify" step is where an SE check would naturally fit.
- **A loop breaker alone may not fix much.** Breaking the stall (the tail) without fixing the false belief may only change the action the agent repeats. The two recovered episodes support this. After escaping the first loop, order-ipad-mini fell into another "verify" loop.
