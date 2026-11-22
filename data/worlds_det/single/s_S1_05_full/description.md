A door-to-door charity fundraising experiment that warned some households of the visit with a flyer. The data contain 6,000 rows.

`income_k`, `owner`, `past_gifts`, `urban`, `credit_score`, `age_band` and `tenure_months` were recorded at baseline, before `flyer`. `flyer` was assigned by a computer-generated lottery. `opened` also depended on the household's sense of social pressure, which was not recorded and which also shapes `giving`. `giving_prev` is the same outcome as `giving`, measured once earlier; households learned their `flyer` status before it was measured. `talked` and `opened` were measured after `flyer` began and before `giving`. `complaints` was recorded at the follow-up, at the same time as `giving`. Without `flyer`, the change from `giving_prev` to `giving` would on average have been the same for households that took `flyer` as for comparable households that did not.

`flyer` changes `giving` through routes other than `opened`, including through `talked`. `giving_prev` was measured after `flyer` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `income_k` | area median income, $1000s |
| `owner` | owns the home (1 = yes) |
| `past_gifts` | gifts in the prior year |
| `urban` | lives in a city (1 = yes) |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `tenure_months` | months as a customer |
| `flyer` | got a flyer announcing the visit (1 = yes) |
| `talked` | talked to the solicitor, 1–5 |
| `opened` | minutes at the door |
| `giving_prev` | giving in the prior campaign |
| `complaints` | complaints after baseline |
| `giving` | dollars given |

## Question

What is the average effect of a flyer announcing the visit on dollars given among the households who actually received it?
