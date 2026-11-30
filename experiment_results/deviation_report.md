# Where the agent goes wrong, and whether one fix would rescue it

*A plain-language summary of [deviation_analysis.md](deviation_analysis.md), which has the full evidence.*

## In short

We gave an AI agent 33 office tasks in ServiceNow, written as short, vague requests like a real worker would type. It failed 25 of them. We went through each failure one step at a time to find **the exact moment the agent first went off track**.

- **It goes off track early.** In 21 of the 25 failures, the mistake happens in the first three steps. The rest of the run, usually 12 or more steps, is the agent stuck after that first mistake.
- **Each kind of task goes wrong in the same place every time.** For example, every failed laptop order broke down on the same page, for the same reason.
- **One correction at that moment would fix 7 of the 25 failures.** For 13 more, a second correction would also be needed. 5 could not be fixed by correcting the agent.
- **The vague wording is usually not what trips the agent up first.** It is the first problem in only 5 of the 25 failures. Most of the time the agent gets lost in the website before the missing details even matter.

---

## What we did

For every failed task:

1. **Worked out the right path.** Our benchmark has a clear definition of success for each task. For example, "a new incident exists with the right caller and description" or "the list is sorted by the right columns". From that, we wrote down the shortest series of steps that reaches it.
2. **Compared the agent's steps with the right path.** We checked each of the agent's steps against what was really on the screen at that moment, not against what the agent *said* it saw, which was often wrong.
3. **Found the first wrong step.** This is the point after which the agent could no longer reach the goal without help.
4. **Asked "what if?"** If someone had corrected that one step, would the rest of the run have gone right?

We did not actually re-run the tasks with the corrections. Step 4 is a careful judgment based on the rest of each run.

---

## Finding 1: The agent goes wrong almost immediately

| First wrong step | Number of failures |
|---|---|
| The very first step | 10 |
| Step 2 | 6 |
| Step 3 | 5 |
| Later (steps 4–6) | 4 |

The agent has 15 steps per task. A typical failure goes wrong in the first three, then spends the remaining steps waiting, scrolling, or clicking the same thing over and over. **The repeating is a symptom; the real problem is the early mistake.**

---

## Finding 2: Each type of task goes wrong in the same place

| Task | What the agent should have done | What it did instead |
|---|---|---|
| **Ordering a laptop or device** (5 failures) | On the search results page, click the product's name to open it | Thought it was *already* on the product page, so it waited and scrolled, looking for an "Order" button that wasn't there |
| **Sorting a list by several columns** (6 failures) | Open the list's filter panel and add each sort column there | Clicked a column heading, which can only sort by one column. Some of the columns it was asked to sort by weren't even shown in the list |
| **Filtering a list** (6 failures) | Open the filter panel, then pick a field from the "choose field" box | Opened the panel but never used the "choose field" box. It pressed "Run filter" on an empty filter, or typed into the search bar instead |
| **Filling in a form** (4 failures) | Fill in the required fields, then press Submit | Either left a required field empty, or kept inventing extra details and never pressed Submit |

**Example: ordering a laptop.** The successful runs and the failed runs land on exactly the same search-results page. The successful ones click the product name. The failed ones believe they are already on the product page and spend the remaining steps looking for an order form. The product link was on the screen the whole time.

---

## Finding 3: Can one correction put the agent back on track?

| Result | Failures | What it means |
|---|---|---|
| ✅ **One correction is enough** | **7** | After fixing the first wrong step, everything left is something the agent already does well (for example, choosing a quantity and pressing Order) |
| 🟡 **Needs a second correction** | **13** | The agent would recover, but a second, predictable mistake comes later. We can see it coming from the same run |
| ❌ **Can't be fixed by correcting the agent** | **5** | See Finding 5 |

The second mistakes are usually one of three things:
- **Putting a value in the wrong field.** For example, the request says "Pending transfer" but doesn't say which column that is.
- **Typing into a search-as-you-type box without picking from its suggestions.**
- **Waiting to "double-check" instead of pressing Submit or Order** once the work is done.

---

## Finding 4: The vague wording is usually not the first problem

We expected the vague requests to be the main cause of failure. They were less important than expected:

- **First wrong step caused by the vague wording: 5 of 25.**
  - "Log an incident for System Administrator" doesn't say that System Administrator goes in the *Caller* field, so the agent never filled it in.
  - Without a list of fields, the agent couldn't tell when a form was finished, so it kept inventing extra details instead of submitting.
- **Caused a later mistake: 3 more.** Mostly the agent couldn't tell which column a value belonged to.
- **Not involved: 17.** The agent got lost in the website before the missing details mattered. This includes every ordering, sorting and chart task.

**In plain terms:** before an agent can cope with vague instructions, it first has to stop getting lost in the website.

---

## Finding 5: Some failures aren't the agent's fault

Five failures could not be fixed by correcting the agent:

- **Missing information (2).**
  - In one chart task, every bar was labelled only "Assessment" in the text the agent reads, so it could not tell which bar it was asked about.
  - In one search task, the right article showed up but could not be clicked.
- **Not enough steps (2).** Two filter tasks need 4–5 conditions. Building them in the filter panel takes about 18–22 steps, but the limit is 15. Even a perfect agent could not finish them.
- **Repeated typing mistake (1).** The agent kept writing button names in a format the system can't read, even after being told about the error.

These should be reported as **limits of the test setup**, not as agent failures.

---

## What this means

1. **Fixing the early mistake matters more than breaking the loop.** Our first round of improvements mainly stopped the agent repeating itself. It also helped ordering, by making the agent check which page it is on (4 → 7 successes). A targeted rule for each type of screen could go further. For example: "on a results page, click the item you want" and "to sort by several columns, use the filter panel".
2. **Filtering and sorting need knowledge of the website.** The agent does not know how this website's filter panel works. General advice won't teach it. It needs a hint about that screen, or a way to learn it.
3. **Asking the user would help where the request is vague.** Which column a value belongs to is exactly the kind of question a person could answer in one line. Our improved agent was allowed to ask, but it never did.
4. **The benchmark needs a small clean-up.** Tasks the agent can't possibly finish in 15 steps, or where the information isn't visible, should be fixed or reported separately.

---

## Limits

- **The corrections were not tested by re-running the tasks.** The "would it work?" answers are careful judgments.
- **Each task was run only once,** so individual results could change on another try.
- **The step-by-step reading was shared out to four AI reviewers.** Their key evidence was checked against the raw recordings. Their predictions about the second mistake were not checked independently.
