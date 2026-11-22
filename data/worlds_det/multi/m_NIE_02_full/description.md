A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 6,000 rows.

`age`, `married`, `drug_use`, `gang_area`, `household_income`, `prior_arrests`, `employed_before` and `school_years` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `cash` records whether the young man received a separate cash grant. `completed` was chosen by the young men and the staff working with them; the choice took account of `age`, `married`, `gang_area`, `household_income`, `prior_arrests` and `offered`. Nothing else entered the choice. `antisocial_base` is the same outcome as `antisocial`, measured once earlier; young men learned their `completed` status before it was measured. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` was recorded at the follow-up, at the same time as `antisocial`. Apart from its effect on `completed`, `offered` has no effect on `antisocial`. No young man is less likely to take `completed` because of `offered`. `completed` has the same effect on `antisocial` for every young man. Without `completed`, the change from `antisocial_base` to `antisocial` would on average have been the same for young men that took `completed` as for comparable young men that did not. Nothing unrecorded affects both `self_control` and `antisocial`. Apart from its effect on `self_control`, `cash` has no effect on `antisocial`.

`antisocial_base` was measured after `completed` was known, and treated young men had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `household_income` | household income, $1000s |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `offered` | offered the therapy (1 = yes) |
| `cash` | received a cash grant (1 = yes) |
| `completed` | completed eight weeks of therapy (1 = yes) |
| `hours_work` | weekly hours of legal work |
| `self_control` | self-control index |
| `antisocial_base` | antisocial-behaviour index at baseline |
| `police_contacts` | police contacts after baseline |
| `antisocial` | antisocial-behaviour index at 12 months |

## Question

What is the average effect on antisocial-behaviour index at 12 months of changing self-control index from its value without the treatment (completing the therapy programme) to its value with it, for young men who receive the treatment?
