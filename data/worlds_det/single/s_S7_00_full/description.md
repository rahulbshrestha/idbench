A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 6,000 rows.

`age`, `married`, `drug_use`, `gang_area`, `neighbourhood_crime`, `age_first_arrest`, `prior_arrests` and `employed_before` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `completed` was chosen by the young men and the staff working with them; the choice took account of `age`, `married`, `gang_area`, `neighbourhood_crime`, `age_first_arrest` and `offered`. Nothing else entered the choice. `self_control` also depended on the man's peer network, which was not recorded and which also shapes `antisocial`. `antisocial_base` is the same outcome as `antisocial`, measured once earlier; young men learned their `completed` status before it was measured. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` was recorded at the follow-up, at the same time as `antisocial`. No young man is less likely to take `completed` because of `offered`.

`offered` changes `antisocial` directly, whether or not the young man takes `completed`. The effect differs between the kinds of young men that take `completed` and those that do not, so the effect on the treated does not extend to the rest. `offered` affects `antisocial` but not `antisocial_base`, and it also drives `completed`: the outcome changed differently for treated and untreated young men. The effect differs across young men (it varies with `married` and the man's impulsivity), so the complier effect is not the population effect. `antisocial_base` was measured after `completed` was known, and treated young men had already responded. `completed` changes `antisocial` through routes other than `self_control`, including through `hours_work`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `offered` | offered the therapy (1 = yes) |
| `completed` | completed eight weeks of therapy (1 = yes) |
| `hours_work` | weekly hours of legal work |
| `self_control` | self-control index |
| `antisocial_base` | antisocial-behaviour index at baseline |
| `police_contacts` | police contacts after baseline |
| `antisocial` | antisocial-behaviour index at 12 months |

## Question

What is the average effect of completing the therapy programme on antisocial-behaviour index at 12 months across all young men?
