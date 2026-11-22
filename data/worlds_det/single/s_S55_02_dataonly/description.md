A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 6,000 rows.

`age`, `married`, `drug_use`, `neighbourhood_crime` and `gang_area` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `cash` records whether the young man received a separate cash grant. `completed` was chosen by the young men and the staff working with them; the choice took account of `age`, `married`, `neighbourhood_crime` and `offered`. Nothing else entered the choice. `antisocial_base` is the same outcome as `antisocial`, measured once earlier; it was measured before `completed` began. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` was recorded at the follow-up, at the same time as `antisocial`. Apart from its effect on `completed`, `offered` has no effect on `antisocial`. No young man is less likely to take `completed` because of `offered`. `completed` has the same effect on `antisocial` for every young man. Nothing unrecorded affects both `self_control` and `antisocial`. Apart from its effect on `self_control`, `cash` has no effect on `antisocial`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `gang_area` | lives in a gang-active area (1 = yes) |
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
