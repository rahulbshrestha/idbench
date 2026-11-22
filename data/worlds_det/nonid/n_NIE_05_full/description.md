A door-to-door charity fundraising experiment that warned some households of the visit with a flyer. The data contain 6,000 rows.

`income_k`, `owner`, `past_gifts`, `credit_score`, `age_band`, `tenure_months`, `urban`, `email_opens`, `app_user` and `past_purchases` were recorded at baseline, before `flyer`. `flyer` was chosen by the households and the staff working with them; the choice took account of `income_k`, `owner`, `credit_score`, `age_band`, `tenure_months` and `urban`. The choice also depended on the household's altruism, which was not recorded. `opened` also depended on the household's sense of social pressure, which was not recorded and which also shapes `giving`. `giving_prev` is the same outcome as `giving`, measured once earlier; it was measured before `flyer` began. `talked` and `opened` were measured after `flyer` began and before `giving`. `complaints` was recorded at the follow-up, at the same time as `giving`.

`talked` is changed by `flyer` and then affects both `opened` and `giving`: a mediator-outcome confounder that treatment itself moves. The household's sense of social pressure, which was not recorded, drives how `opened` responds and matters for `giving` but not equally for `giving_prev`: outcome trends differ across mediator groups.

## Variables

| Column | Meaning |
|---|---|
| `income_k` | area median income, $1000s |
| `owner` | owns the home (1 = yes) |
| `past_gifts` | gifts in the prior year |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `tenure_months` | months as a customer |
| `urban` | lives in a city (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `past_purchases` | purchases in the prior year |
| `flyer` | got a flyer announcing the visit (1 = yes) |
| `talked` | talked to the solicitor, 1–5 |
| `opened` | minutes at the door |
| `giving_prev` | giving in the prior campaign |
| `complaints` | complaints after baseline |
| `giving` | dollars given |

## Question

What is the average effect on dollars given of changing minutes at the door from its value without the treatment (a flyer announcing the visit) to its value with it, for households who receive the treatment?
