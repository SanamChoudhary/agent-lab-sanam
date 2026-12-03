# Where the agent leaves the correct path, by task type

For each task type: the correct path (the benchmark's ground truth), where the agent leaves it,
and the origin of that mistake. Based on all four runs of the 33 abstracted tasks (baseline,
intervention, intervention2, intervention3).

## 1. Service catalog orders (e.g. "Please order 6 Sales Laptops")

**Correct path:** search for the item → **open the item's page** → set the quantity → click
Order Now.

**Where it goes off:** at step 2, right after searching. The agent lands on the search results
page and thinks it is already on the item's page. It then waits, scrolls, or looks for a
quantity box that is not there.

**Origin:** the results page shows the item's name as a link heading, and the agent takes that
as proof it has arrived. It never clicks through.

**A second mistake, new with the interventions:** the only text box on the results page is the
page-number box (between "Previous" and "Next"). The agent types the quantity there and clicks
"Next" as if it were the order button. The intervention rules "fill in the values" and "submit
when done" pushed it to fill the first box it saw.

## 2. Forms (e.g. "Open a problem record: 'Request for a Blackberry'")

**Correct path:** type each value from the prompt into its field **exactly as written**. For
lookup fields (like Model or Assignment group), type and pick the suggestion. Then Submit.

**Where it goes off:** on the first step or two, when filling fields.

**Origin:** three habits.
- **It rewrites the prompt's values.** "Request for a Blackberry" becomes "This is a request
  for a Blackberry device.", and "Amy-Aaron" becomes "Aaron". The checker needs an exact
  match.
- **It doesn't know how lookup fields work.** It clicks them without typing, types without
  picking a suggestion, or invents values like "Assignment Group Name".
- **It fills optional fields with made-up values.** Those cause the site to reject the submit,
  and the agent cannot see the error message to fix it.

**In the baseline the main problem was different:** the agent never submitted at all. The
"submit when complete" rule fixed that.

## 3. Dashboards / charts (e.g. "What has the lowest number in the chart?")

**Correct path:** find the named chart → read its data points → answer with the right value,
or with the right category name.

**Where it goes off:** at step 0, when reading the chart.

**Origin:** misreading the chart's labels.
- It took "4" from the category name "4 - Low" instead of the value 24.
- It gave a number when the question asked which category.
- It read the wrong chart.

**Already fixed** by the V3 chart rule.

**One chart, multi-chart-value, cannot be solved:** every bar is labelled only "Assessment",
so the answer is not visible to the agent.

## 4. Menu navigation (e.g. "Take me to Software Models")

**Correct path:** open the **All** menu → type "Software Models" into its filter box → click
the result.

**Where it goes off:** step 1, right after opening the menu.

**Origin:** it browses submenus by guessing instead of using the filter box. In one run the
click reported an error even though it had worked, and the agent believed the error and
closed the menu.

## 5. Impersonation (e.g. "Impersonate Derek")

**Correct path:** click the **button with the logged-in user's name** → "Impersonate user" →
pick the person.

**Where it goes off:** step 0, the very first action.

**Origin:** the agent does not know impersonation is hidden under the user's name button, so it
explores other menus. Once it found the right menu, it finished fine.

## 6. Knowledge base search (e.g. "Which firm provides legal consultations?")

**Correct path:** type key words into the **knowledge base search box** → read the result or
open the article.

**Where it goes off:** step 0 or 1.

**Origin:** it browses article categories instead of searching. In one run it also acted before
the page had finished loading, using an element ID it made up.

## 7. List sorts (e.g. "Sort the hardware list by Quantity and Warranty")

**Correct path:** open the list's filter panel → **Add Sort** for each field, in order → Run.
This is the only way to sort by several fields.

**Where it goes off:** step 0, in all 24 episodes.

**Origin:**
- **It clicks column headers,** assuming each click adds a sort. Each click actually replaces
  the previous one, so only one sort remains.
- **It swaps in look-alike columns.** When a field is not a visible column, it picks a similar
  one ("Quantity" becomes "Assigned to").
- **Malformed element IDs block it** (`'[a47]'` instead of `'a47'`). This stopped it in the 9
  episodes where it did find the right button. The rule "use the ID exactly as written"
  probably taught it to copy the brackets.

**Not caused by the abstraction:** the vague prompt removed nothing it needed.

## 8. List filters (e.g. "Show me only incidents with category Software")

**Correct path:** open the filter builder → choose the **field** → choose the **operator** →
enter the **value** → Run.

**Where it goes off:** within the first few steps, in all 24 episodes.

**Origin:**
- **It uses the search box,** which only jumps to a spot in the list and does not filter.
- **It types the value into the "choose field" box** ("Normal" where it should pick "Type").
  The open picker also looks "disabled" in what the agent sees.
- **Some filters need more steps than allowed.** Two of them (asset and user) need about 20
  steps against a limit of 15.

## The common pattern

In almost every task type, the agent goes wrong **within the first 1–3 steps**. The reason is
rarely missing information. Usually it misunderstands where it is or how a part of the page
works:
- results page vs. item page
- column header vs. sort panel
- search box vs. filter builder
- lookup field vs. plain text box

Some of our own rules caused new mistakes:
- "use the ID exactly as written" led to copied brackets;
- "fill in the values" led to the quantity typed into the page-number box and names split at
  the hyphen.
