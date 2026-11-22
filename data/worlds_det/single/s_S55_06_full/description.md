Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 6,000 rows.

`mother_school`, `girl`, `camp_km`, `sbp`, `household_size`, `n_meds`, `smoker`, `insured_before`, `distance_km` and `bmi` were recorded at baseline, before `full_immun`. `incentive_village` records whether the camp in the child's village offered lentils. It was determined by chance. `reminder_card` records whether the child received a separate reminder aimed at `camp_visits`, assigned by a separate lottery. `full_immun` was chosen by the children and the staff working with them; the choice took account of `mother_school`, `girl`, `sbp`, `household_size`, `n_meds`, `smoker` and `incentive_village`. The choice also depended on the family's health awareness, which was not recorded. `camp_visits` also depended on the family's trust in health workers, which was not recorded and which also shapes `health_24m`. `worker_contacts` and `camp_visits` were measured after `full_immun` began and before `health_24m`. `satisfaction` was recorded at the follow-up, at the same time as `health_24m`. Apart from its effect on `full_immun`, `incentive_village` has no effect on `health_24m`. No child is less likely to take `full_immun` because of `incentive_village`. `full_immun` has the same effect on `health_24m` for every child. Apart from its effect on `camp_visits`, `reminder_card` has no effect on `health_24m`.

`camp_visits` was not assigned at random; it follows from `full_immun`, `mother_school`, `worker_contacts` and unrecorded factors. Treatment was not randomized: `full_immun` was chosen by the people involved; it depends on `mother_school`, `girl`, `sbp`, `household_size`, `n_meds`, `smoker` and `incentive_village`, and on the family's health awareness.

## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `sbp` | systolic blood pressure, mmHg |
| `household_size` | household members |
| `n_meds` | regular medications |
| `smoker` | current smoker (1 = yes) |
| `insured_before` | insured in the year before (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `bmi` | body-mass index |
| `incentive_village` | village camp offered lentils (1 = yes) |
| `reminder_card` | family got a card with camp dates (1 = yes) |
| `full_immun` | fully immunised (1 = yes) |
| `worker_contacts` | health-worker contacts |
| `camp_visits` | camp visits attended |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_24m` | child health index at 24 months |

## Question

If camp visits attended were held at 7.4 for everyone, what would be the average effect of full immunisation on child health index at 24 months?
