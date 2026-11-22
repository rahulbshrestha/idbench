Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 6,000 rows.

`mother_school`, `girl`, `camp_km`, `sbp` and `insured_before` were recorded at baseline, before `full_immun`. `incentive_village` records whether the camp in the child's village offered lentils. It was determined by chance. `full_immun` was available only to children that received `incentive_village`; those children chose whether to take it up, taking account of `mother_school`, `girl` and `sbp`. The choice also depended on the family's health awareness, which was not recorded. `camp_visits` also depended on the family's trust in health workers, which was not recorded and which also shapes `health_24m`. `worker_contacts` and `camp_visits` were measured after `full_immun` began and before `health_24m`. `satisfaction` was recorded at the follow-up, at the same time as `health_24m`. Apart from its effect on `full_immun`, `incentive_village` has no effect on `health_24m`. No child is less likely to take `full_immun` because of `incentive_village`.

`full_immun` changes `health_24m` through routes other than `camp_visits`, including through `worker_contacts`.

## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `incentive_village` | village camp offered lentils (1 = yes) |
| `full_immun` | fully immunised (1 = yes) |
| `worker_contacts` | health-worker contacts |
| `camp_visits` | camp visits attended |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_24m` | child health index at 24 months |

## Question

What is the average effect of full immunisation on child health index at 24 months among the children who actually received it?
