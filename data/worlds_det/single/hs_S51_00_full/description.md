Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 1,500 rows.

`mother_school`, `girl`, `camp_km`, `distance_km`, `bmi` and `sbp` were recorded at baseline, before `full_immun`. `incentive_village` records whether the camp in the child's village offered lentils. It was determined by chance. `reminder_card` records whether the child received a separate reminder aimed at `camp_visits`, assigned by a separate lottery. `full_immun` was chosen by the children and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `worker_contacts` and `camp_visits` were measured after `full_immun` began and before `health_24m`. `satisfaction` comes from the follow-up survey. No child is less likely to take `full_immun` because of `incentive_village`. Nothing unrecorded affects both `camp_visits` and `health_24m`. Apart from its effect on `camp_visits`, `reminder_card` has no effect on `health_24m`.

`incentive_village` changes `health_24m` directly, whether or not the child takes `full_immun`.

## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `distance_km` | km to the nearest clinic |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `incentive_village` | village camp offered lentils (1 = yes) |
| `reminder_card` | family got a card with camp dates (1 = yes) |
| `full_immun` | fully immunised (1 = yes) |
| `worker_contacts` | health-worker contacts |
| `camp_visits` | camp visits attended |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_24m` | child health index at 24 months |

## Question

What is the average effect of full immunisation on child health index at 24 months that does not run through camp visits attended, that is, with camp visits attended kept at the value it would take without the treatment?
