A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 6,000 rows.

`age`, `married`, `drug_use`, `age_first_arrest`, `neighbourhood_crime`, `household_income` and `school_years` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `cash` records whether the young man received a separate cash grant. `completed` was assigned by a computer-generated lottery. `self_control` also depended on the man's peer network, which was not recorded and which also shapes `antisocial`. `antisocial_base` is the same outcome as `antisocial`, measured once earlier; it was measured before `completed` began. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` was recorded at the follow-up, at the same time as `antisocial`. Apart from its effect on `completed`, `offered` has no effect on `antisocial`. Without `completed`, the change from `antisocial_base` to `antisocial` would on average have been the same for young men that took `completed` as for comparable young men that did not. Apart from its effect on `self_control`, `cash` has no effect on `antisocial`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `age_first_arrest` | age at first arrest |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `household_income` | household income, $1000s |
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

What is the average effect of completing the therapy programme on antisocial-behaviour index at 12 months that does not run through self-control index, that is, with self-control index kept at the value it would take without the treatment?
