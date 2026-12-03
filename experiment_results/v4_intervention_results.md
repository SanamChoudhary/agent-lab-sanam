# Intervention V4 results (abstracted prompts, 33 WorkArena L1 tasks)

Agent: `GenericAgent-4omini-intv4` (gpt-4o-mini, `intervention_v4.py`), no simulated user.
One seed per task, 33 episodes, 0 errors.

**Result: 13/33**, against baseline 8/33 and intervention3 11/33.

| Task type | Baseline | Intv3 | **V4** |
|---|---|---|---|
| Service catalog (9) | 4 | 6 | **7** |
| Form (5) | 1 | 2 | **3** |
| Menu + impersonation (2) | 1 | 0 | **2** |
| Dashboard (4) | 2 | 3 | **1** |
| Knowledge base (1) | 0 | 0 | 0 |
| List sort (6) | 0 | 0 | 0 |
| List filter (6) | 0 | 0 | 0 |
| **Total (33)** | **8** | **11** | **13** |

## What worked

- **Catalog:** 7 orders went through cleanly in 5–9 steps: search → open item → set quantity →
  order. Sales Laptop and iPad mini had failed with intervention3. The agent followed the note
  naming the item link in every one of these.
- **Forms:** create-problem succeeded in 2 steps, with the exact text in the right field.
  create-user kept the hyphenated name intact: its first success in any run. create-problem
  had succeeded once before, with intervention2.
- **Menu and impersonation:** both succeeded. Impersonation had succeeded only once before, with intervention1.
- **Sorts and filters reach the right panel for the first time:** in all 12 tasks the first action
  opened the filter panel, and in sorts the agent clicked "Add Sort". This had never happened
  before V4.

## What failed or got worse

- **Sorts and filters:** they now stop at the field chooser. The agent tries `select_option` on it,
  but it is a searchable picker, not a dropdown, so nothing is selected, and it repeats. The sort
  rule doesn't explain how to use this picker; only the filter rule does.
- **Dashboards (1/4):** the agent misread charts whose labels were in the tree. Example: it answered
  "1 data point" when `'2. 4 - Low, 25.'` was shown, and answered "8" on multi-chart-min-max. The
  chart rule text is unchanged from intervention3. With one seed, it is unclear whether this is
  chance or whether dropping the earlier general instructions caused it.
- **iPad Pro, Developer Laptop:** the agent typed the quantity into the page-number box, although
  the note marked it as one. The note also appeared twice in the prompt.
- **create-hardware-asset:** still loops on lookup fields and invents ids such as `'aXXX'`.
- **create-incident:** the agent filled the wrong field, and the submit did not register.
- **Knowledge base:** the search at step 0 was correct, but the article it opened did not contain
  the answer. It then ran out of steps.

## Lesson

- Checks enforced in code worked; notes in the prompt did not.
- The quantity and exact-value checks never blocked a correct click. A replay of every successful
  submit/order click from all runs passed: 33 ok.
- The stall breaker fired in 19 episodes. It stopped repeated waits and scrolls, but the agent
  often switched to other unproductive actions.
- No id repairs were needed: the agent no longer copies brackets into ids.

## Suggested next changes

1. Add searchable-picker guidance to the sort rule. Add a code check that turns `select_option` on
   such a picker into "type the name, then click the option".
2. Block typing into the page-number box in code, and de-duplicate the notes.
3. Run 3 seeds to settle the dashboard question before changing the chart rule.

Run folder: `2026-12-03_03-24_abstracted_intervention4/` (per-episode trajectories in
`trajectories/`, raw results in `summary_df_trial_1_of_3.csv` and `result_df_trial_1_of_3.csv`).
