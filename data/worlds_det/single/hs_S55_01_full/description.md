A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 1,500 rows.

`age`, `married`, `drug_use`, `neighbourhood_crime`, `gang_area`, `household_income`, `age_first_arrest`, `prior_arrests`, `school_years` and `employed_before` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `cash` records whether the young man received a separate cash grant. `completed` was chosen by the young men and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the man's impulsivity, which was not recorded. `self_control` also depended on the man's peer network, which was not recorded and which also shapes `antisocial`. `antisocial_base` is the same outcome as `antisocial`, measured once earlier; young men learned their `completed` status before it was measured. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` comes from the follow-up survey. Apart from its effect on `completed`, `offered` has no effect on `antisocial`. No young man is less likely to take `completed` because of `offered`. `completed` has the same effect on `antisocial` for every young man. Without `completed`, the change from `antisocial_base` to `antisocial` would on average have been the same for young men that took `completed` as for comparable young men that did not. Apart from its effect on `self_control`, `cash` has no effect on `antisocial`.

`antisocial_base` was measured after `completed` was known, and treated young men had already responded. The man's peer network, which was not recorded, drives how `self_control` responds and matters for `antisocial` but not equally for `antisocial_base`: outcome trends differ across mediator groups. `hours_work` is changed by `completed` and then affects both `self_control` and `antisocial`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `household_income` | household income, $1000s |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `school_years` | years of schooling |
| `employed_before` | employed in the year before (1 = yes) |
| `offered` | offered the therapy (1 = yes) |
| `cash` | received a cash grant (1 = yes) |
| `completed` | completed eight weeks of therapy (1 = yes) |
| `hours_work` | weekly hours of legal work |
| `self_control` | self-control index |
| `antisocial_base` | antisocial-behaviour index at baseline |
| `police_contacts` | police contacts after baseline |
| `antisocial` | antisocial-behaviour index at 12 months |

## Question

What is the average effect of completing the therapy programme on antisocial-behaviour index at 12 months that does not run through self-control index, that is, with self-control index kept at the value it would take without the treatment?
