Children born near industrial sites that released different amounts of toxic pollution. The data contain 8,000 rows.

`mother_age`, `girl` and `income_idx` were recorded at enrolment. `wind_exposure` measures how easy it was for the child to obtain a high `releases`; it varies continuously across children. Some children received no `releases` at all. The others chose their `releases`, taking account of `mother_age` and `wind_exposure`. `sibling_score` is the same outcome as `test`, measured once earlier; it was measured before any `releases`.

`wind_exposure` was not handed out at random: it is higher for children where the family's resources, which was not recorded, is higher, and the family's resources also raises `test`. The family's resources, which was not recorded, raises both `releases` and `test`. The dose was not randomized: `releases` was chosen by the people involved; it depends on `mother_age`, `wind_exposure` and the family's resources, which was not recorded.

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
