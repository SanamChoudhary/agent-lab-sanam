# Trajectories across runs

Links to the trajectory of each of the 33 abstracted tasks in all five runs, so the same task can be
compared across agents. Tasks are grouped by task type. Under each task, every run links to that
episode's `trajectory.md`, with its abstracted-success result (✅ success, ❌ failure) and step count.

| Run | Agent | Run folder |
|---|---|---|
| Baseline (pilot GenericAgent) | `GenericAgent-4omini-diag` | [2026-11-19_02-44_abstracted_diagnostic](2026-11-19_02-44_abstracted_diagnostic/) |
| Intervention 1 | `GenericAgent-4omini-intv` | [2026-11-19_06-44_abstracted_intervention](2026-11-19_06-44_abstracted_intervention/) |
| Intervention 2 | `GenericAgent-4omini-intv2` | [2026-12-02_11-40_abstracted_intervention2](2026-12-02_11-40_abstracted_intervention2/) |
| Intervention 3 | `GenericAgent-4omini-intv3` | [2026-12-02_18-50_abstracted_intervention3](2026-12-02_18-50_abstracted_intervention3/) |
| Intervention 4 | `GenericAgent-4omini-intv4` | [2026-12-03_03-24_abstracted_intervention4](2026-12-03_03-24_abstracted_intervention4/) |

Intervention 1–3 build on each other and run with the simulated user. Intervention 4 is a fresh
start from the baseline, without the simulated user (see
[v4_interventions_by_task_type.md](v4_interventions_by_task_type.md)). One seed per task in every run.
The baseline impersonation episode has no recorded result (step count 0, no abstracted score), but
its trajectory contains steps; it is counted as a failure.

## Abstracted success by task type

| Task type | Baseline | Intv1 | Intv2 | Intv3 | Intv4 |
|---|---|---|---|---|---|
| [Service catalog orders](#service-catalog-orders) | 4/9 | 7/9 | 6/9 | 6/9 | 7/9 |
| [Forms](#forms) | 1/5 | 2/5 | 3/5 | 2/5 | 3/5 |
| [Dashboards / charts](#dashboards--charts) | 2/4 | 1/4 | 0/4 | 3/4 | 1/4 |
| [Menu navigation and impersonation](#menu-navigation-and-impersonation) | 1/2 | 1/2 | 1/2 | 0/2 | 2/2 |
| [Knowledge base search](#knowledge-base-search) | 0/1 | 1/1 | 1/1 | 0/1 | 0/1 |
| [List sorts](#list-sorts) | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 |
| [List filters](#list-filters) | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 |
| **Total** | **8/33** | **12/33** | **11/33** | **11/33** | **13/33** |

## Service catalog orders

### 1. order-apple-mac-book-pro15

Goal: Please order 9 Apple MacBook Pro 15 for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-apple-mac-book-pro15__seed276/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-apple-mac-book-pro15__seed276/trajectory.md): ✅ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-apple-mac-book-pro15__seed276/trajectory.md): ✅ 14 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-apple-mac-book-pro15__seed276/trajectory.md): ✅ 13 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-apple-mac-book-pro15__seed276/trajectory.md): ✅ 6 steps

### 2. order-apple-watch

Goal: Please order 3 Apple Watch for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-apple-watch__seed955/trajectory.md): ✅ 5 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-apple-watch__seed955/trajectory.md): ✅ 9 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-apple-watch__seed955/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-apple-watch__seed955/trajectory.md): ✅ 5 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-apple-watch__seed955/trajectory.md): ✅ 6 steps

### 3. order-developer-laptop

Goal: Please order 3 Developer Laptop (Mac) for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-developer-laptop__seed491/trajectory.md): ✅ 5 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-developer-laptop__seed491/trajectory.md): ✅ 6 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-developer-laptop__seed491/trajectory.md): ✅ 5 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-developer-laptop__seed491/trajectory.md): ✅ 8 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-developer-laptop__seed491/trajectory.md): ❌ 15 steps

### 4. order-development-laptop-p-c

Goal: Please order 1 Development Laptop (PC) for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-development-laptop-p-c__seed160/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-development-laptop-p-c__seed160/trajectory.md): ✅ 5 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-development-laptop-p-c__seed160/trajectory.md): ✅ 5 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-development-laptop-p-c__seed160/trajectory.md): ✅ 6 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-development-laptop-p-c__seed160/trajectory.md): ✅ 5 steps

### 5. order-ipad-mini

Goal: Please order 3 iPad mini for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-ipad-mini__seed413/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-ipad-mini__seed413/trajectory.md): ✅ 9 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-ipad-mini__seed413/trajectory.md): ✅ 11 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-ipad-mini__seed413/trajectory.md): ❌ 10 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-ipad-mini__seed413/trajectory.md): ✅ 6 steps

### 6. order-ipad-pro

Goal: Please order 4 iPad pro for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-ipad-pro__seed805/trajectory.md): ✅ 6 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-ipad-pro__seed805/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-ipad-pro__seed805/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-ipad-pro__seed805/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-ipad-pro__seed805/trajectory.md): ❌ 15 steps

### 7. order-loaner-laptop

Goal: Please order 9 Loaner Laptop for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-loaner-laptop__seed459/trajectory.md): ✅ 5 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-loaner-laptop__seed459/trajectory.md): ✅ 6 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-loaner-laptop__seed459/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-loaner-laptop__seed459/trajectory.md): ✅ 6 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-loaner-laptop__seed459/trajectory.md): ✅ 6 steps

### 8. order-sales-laptop

Goal: Please order 6 Sales Laptop for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-sales-laptop__seed385/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-sales-laptop__seed385/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-sales-laptop__seed385/trajectory.md): ✅ 9 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-sales-laptop__seed385/trajectory.md): ❌ 11 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-sales-laptop__seed385/trajectory.md): ✅ 9 steps

### 9. order-standard-laptop

Goal: Please order 8 Standard Laptop for me.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.order-standard-laptop__seed191/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.order-standard-laptop__seed191/trajectory.md): ✅ 9 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.order-standard-laptop__seed191/trajectory.md): ✅ 5 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.order-standard-laptop__seed191/trajectory.md): ✅ 10 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.order-standard-laptop__seed191/trajectory.md): ✅ 7 steps

## Forms

### 10. create-change-request

Goal: Raise a change request: "Oracle FLX (Java App Dependency)"

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.create-change-request__seed106/trajectory.md): ✅ 6 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.create-change-request__seed106/trajectory.md): ✅ 8 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.create-change-request__seed106/trajectory.md): ✅ 8 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.create-change-request__seed106/trajectory.md): ✅ 3 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.create-change-request__seed106/trajectory.md): ✅ 3 steps

### 11. create-hardware-asset

Goal: Add a new Apple MacBook Pro 17" to our hardware assets, serial number SN-714f5617-a169-4a8f-8898-ed88eaf9e760.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.create-hardware-asset__seed700/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.create-hardware-asset__seed700/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.create-hardware-asset__seed700/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.create-hardware-asset__seed700/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.create-hardware-asset__seed700/trajectory.md): ❌ 15 steps

### 12. create-problem

Goal: Open a problem record: "Request for a Blackberry"

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.create-problem__seed20/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.create-problem__seed20/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.create-problem__seed20/trajectory.md): ✅ 9 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.create-problem__seed20/trajectory.md): ❌ 11 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.create-problem__seed20/trajectory.md): ✅ 2 steps

### 13. create-user

Goal: Add Mckenzie-William Hubbard-Smith as a new user.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.create-user__seed614/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.create-user__seed614/trajectory.md): ❌ 5 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.create-user__seed614/trajectory.md): ❌ 5 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.create-user__seed614/trajectory.md): ❌ 6 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.create-user__seed614/trajectory.md): ✅ 5 steps

### 14. create-incident

Goal: Log an incident for System Administrator: "ATF : Test1"

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.create-incident__seed71/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.create-incident__seed71/trajectory.md): ✅ 7 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.create-incident__seed71/trajectory.md): ✅ 4 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.create-incident__seed71/trajectory.md): ✅ 4 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.create-incident__seed71/trajectory.md): ❌ 5 steps

## Dashboards / charts

### 15. multi-chart-min-max-retrieval

Goal: What has the highest number in the Open series of the Incidents per week chart?

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.multi-chart-min-max-retrieval__seed435/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.multi-chart-min-max-retrieval__seed435/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.multi-chart-min-max-retrieval__seed435/trajectory.md): ❌ 2 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.multi-chart-min-max-retrieval__seed435/trajectory.md): ✅ 1 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.multi-chart-min-max-retrieval__seed435/trajectory.md): ❌ 1 steps

### 16. multi-chart-value-retrieval

Goal: How many Survey : Basic Platform Based Test are in the Total Metrics by Metric Type chart?

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.multi-chart-value-retrieval__seed102/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.multi-chart-value-retrieval__seed102/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.multi-chart-value-retrieval__seed102/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.multi-chart-value-retrieval__seed102/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.multi-chart-value-retrieval__seed102/trajectory.md): ❌ 2 steps

### 17. single-chart-min-max-retrieval

Goal: What has the lowest number in the chart?

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.single-chart-min-max-retrieval__seed270/trajectory.md): ✅ 1 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.single-chart-min-max-retrieval__seed270/trajectory.md): ❌ 1 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.single-chart-min-max-retrieval__seed270/trajectory.md): ❌ 1 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.single-chart-min-max-retrieval__seed270/trajectory.md): ✅ 2 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.single-chart-min-max-retrieval__seed270/trajectory.md): ✅ 1 steps

### 18. single-chart-value-retrieval

Goal: How many 4 - Low are in the chart?

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.single-chart-value-retrieval__seed860/trajectory.md): ✅ 3 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.single-chart-value-retrieval__seed860/trajectory.md): ✅ 1 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.single-chart-value-retrieval__seed860/trajectory.md): ❌ 1 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.single-chart-value-retrieval__seed860/trajectory.md): ✅ 1 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.single-chart-value-retrieval__seed860/trajectory.md): ❌ 1 steps

## Menu navigation and impersonation

### 19. all-menu

Goal: Take me to Software Models.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.all-menu__seed769/trajectory.md): ✅ 12 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.all-menu__seed769/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.all-menu__seed769/trajectory.md): ✅ 3 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.all-menu__seed769/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.all-menu__seed769/trajectory.md): ✅ 12 steps

### 20. impersonation

Goal: Impersonate Derek.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.impersonation__seed343/trajectory.md): ❌ 0 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.impersonation__seed343/trajectory.md): ✅ 12 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.impersonation__seed343/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.impersonation__seed343/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.impersonation__seed343/trajectory.md): ✅ 12 steps

## Knowledge base search

### 21. knowledge-base-search

Goal: Which firm is providing legal consultations to the company?

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.knowledge-base-search__seed121/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.knowledge-base-search__seed121/trajectory.md): ✅ 4 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.knowledge-base-search__seed121/trajectory.md): ✅ 3 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.knowledge-base-search__seed121/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.knowledge-base-search__seed121/trajectory.md): ❌ 15 steps

## List sorts

### 22. sort-asset-list

Goal: Sort the assets by Model category, then by Display name, then by Quantity.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.sort-asset-list__seed99/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.sort-asset-list__seed99/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.sort-asset-list__seed99/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.sort-asset-list__seed99/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.sort-asset-list__seed99/trajectory.md): ❌ 15 steps

### 23. sort-change-request-list

Goal: Sort the change requests by Phase, then by Planned start date, then by Justification.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.sort-change-request-list__seed871/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.sort-change-request-list__seed871/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.sort-change-request-list__seed871/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.sort-change-request-list__seed871/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.sort-change-request-list__seed871/trajectory.md): ❌ 15 steps

### 24. sort-hardware-list

Goal: Sort the hardware by Purchased, then by Quantity.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.sort-hardware-list__seed663/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.sort-hardware-list__seed663/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.sort-hardware-list__seed663/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.sort-hardware-list__seed663/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.sort-hardware-list__seed663/trajectory.md): ❌ 15 steps

### 25. sort-incident-list

Goal: Sort the incidents by Description, then by Assigned to.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.sort-incident-list__seed130/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.sort-incident-list__seed130/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.sort-incident-list__seed130/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.sort-incident-list__seed130/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.sort-incident-list__seed130/trajectory.md): ❌ 15 steps

### 26. sort-service-catalog-item-list

Goal: Sort the catalog items by Name, then by Fulfillment automation level, then by Class.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.sort-service-catalog-item-list__seed661/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.sort-service-catalog-item-list__seed661/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.sort-service-catalog-item-list__seed661/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.sort-service-catalog-item-list__seed661/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.sort-service-catalog-item-list__seed661/trajectory.md): ❌ 15 steps

### 27. sort-user-list

Goal: Sort the users by Country code, then by Manager.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.sort-user-list__seed308/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.sort-user-list__seed308/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.sort-user-list__seed308/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.sort-user-list__seed308/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.sort-user-list__seed308/trajectory.md): ❌ 15 steps

## List filters

### 28. filter-asset-list

Goal: Show me only the assets with no serial number and Gaston Cieloszyk and Shared and Consumed and Consumable.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.filter-asset-list__seed466/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.filter-asset-list__seed466/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.filter-asset-list__seed466/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.filter-asset-list__seed466/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.filter-asset-list__seed466/trajectory.md): ❌ 15 steps

### 29. filter-change-request-list

Goal: Show me only the change requests with Normal and Network and no assigned to.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.filter-change-request-list__seed214/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.filter-change-request-list__seed214/trajectory.md): ❌ 0 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.filter-change-request-list__seed214/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.filter-change-request-list__seed214/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.filter-change-request-list__seed214/trajectory.md): ❌ 15 steps

### 30. filter-hardware-list

Goal: Show me only the hardware with no company and Pending transfer and no assigned to.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.filter-hardware-list__seed330/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.filter-hardware-list__seed330/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.filter-hardware-list__seed330/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.filter-hardware-list__seed330/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.filter-hardware-list__seed330/trajectory.md): ❌ 15 steps

### 31. filter-incident-list

Goal: Show me only the incidents with Software and Fred Luddy.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.filter-incident-list__seed458/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.filter-incident-list__seed458/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.filter-incident-list__seed458/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.filter-incident-list__seed458/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.filter-incident-list__seed458/trajectory.md): ❌ 15 steps

### 32. filter-service-catalog-item-list

Goal: Show me only the catalog items with Report Outage and Report an outage of a service or an application..

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.filter-service-catalog-item-list__seed87/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.filter-service-catalog-item-list__seed87/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.filter-service-catalog-item-list__seed87/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.filter-service-catalog-item-list__seed87/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.filter-service-catalog-item-list__seed87/trajectory.md): ❌ 15 steps

### 33. filter-user-list

Goal: Show me only the users with no default perspective and system and Finance and password needs reset set to false.

- [Baseline (pilot GenericAgent)](2026-11-19_02-44_abstracted_diagnostic/trajectories/workarena_abstract.filter-user-list__seed372/trajectory.md): ❌ 15 steps
- [Intervention 1](2026-11-19_06-44_abstracted_intervention/trajectories/workarena_abstract.filter-user-list__seed372/trajectory.md): ❌ 15 steps
- [Intervention 2](2026-12-02_11-40_abstracted_intervention2/trajectories/workarena_abstract.filter-user-list__seed372/trajectory.md): ❌ 15 steps
- [Intervention 3](2026-12-02_18-50_abstracted_intervention3/trajectories/workarena_abstract.filter-user-list__seed372/trajectory.md): ❌ 15 steps
- [Intervention 4](2026-12-03_03-24_abstracted_intervention4/trajectories/workarena_abstract.filter-user-list__seed372/trajectory.md): ❌ 15 steps
