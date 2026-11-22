Children born near industrial sites that released different amounts of toxic pollution. The data contain 8,000 rows.

`mother_age`, `girl` and `income_idx` were recorded at enrolment. `wind_exposure` measures how easy it was for the child to obtain a high `releases`; it varies continuously across children. `releases` was chosen by the children and the staff working with them, taking account of `mother_age` and `wind_exposure`. `sibling_score` is the same outcome as `test`, measured once earlier; doses were already known when it was measured.

The dose was not randomized: `releases` was chosen by the people involved; it depends on `mother_age`, `wind_exposure` and the family's resources, which was not recorded. `sibling_score` was measured after doses were known, and children had already responded. The family's resources, which was not recorded, raises both `releases` and `test`.

## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `girl` | girl (1 = yes) |
| `income_idx` | family income index |
| `wind_exposure` | share of days downwind of the site |
| `releases` | toxic releases nearby, tons |
| `sibling_score` | older sibling's test score |
| `test` | test score |

## Question

Comparing two points on the dose-response curve of the toxic releases nearby: what is the average test score if the toxic releases nearby were set to 4.5 for every child, minus the average if it were set to 1.5?
