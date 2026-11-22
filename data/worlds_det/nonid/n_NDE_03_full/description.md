Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 6,000 rows.

`mother_school`, `girl`, `camp_km`, `bmi`, `insured_before`, `sbp`, `smoker`, `n_meds`, `household_size` and `distance_km` were recorded at baseline, before `full_immun`. `incentive_village` records whether the camp in the child's village offered lentils. It was determined by chance. `reminder_card` records whether the child received a separate reminder aimed at `camp_visits`, assigned by a separate lottery. `full_immun` was chosen by the children and the staff working with them; the choice took account of `mother_school`, `girl`, `bmi`, `insured_before`, `sbp` and `smoker`. The choice also depended on the family's health awareness, which was not recorded. `camp_visits` also depended on the family's trust in health workers, which was not recorded and which also shapes `health_24m`. `worker_contacts` and `camp_visits` were measured after `full_immun` began and before `health_24m`. `satisfaction` was recorded at the follow-up, at the same time as `health_24m`. Apart from its effect on `full_immun`, `incentive_village` has no effect on `health_24m`. No child is less likely to take `full_immun` because of `incentive_village`. Apart from its effect on `camp_visits`, `reminder_card` has no effect on `health_24m`.

`worker_contacts` is changed by `full_immun` and then affects both `camp_visits` and `health_24m`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `smoker` | current smoker (1 = yes) |
| `n_meds` | regular medications |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `incentive_village` | village camp offered lentils (1 = yes) |
| `reminder_card` | family got a card with camp dates (1 = yes) |
| `full_immun` | fully immunised (1 = yes) |
| `worker_contacts` | health-worker contacts |
| `camp_visits` | camp visits attended |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_24m` | child health index at 24 months |

## Question

What is the average effect of full immunisation on child health index at 24 months that does not run through camp visits attended, that is, with camp visits attended kept at the value it would take without the treatment?
