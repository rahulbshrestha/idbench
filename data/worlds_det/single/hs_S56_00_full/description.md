A door-to-door charity fundraising experiment that warned some households of the visit with a flyer. The data contain 1,500 rows.

`income_k`, `owner`, `past_gifts`, `email_opens`, `credit_score`, `tenure_months` and `age_band` were recorded at baseline, before `flyer`. `flyer` was assigned by a computer-generated lottery. `opened` also depended on the household's sense of social pressure, which was not recorded and which also shapes `giving`. `giving_prev` is the same outcome as `giving`, measured once earlier; it was measured before `flyer` began. `talked` and `opened` were measured after `flyer` began and before `giving`. `complaints` comes from the follow-up survey. Without `flyer`, the change from `giving_prev` to `giving` would on average have been the same for households that took `flyer` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | area median income, $1000s |
| `owner` | owns the home (1 = yes) |
| `past_gifts` | gifts in the prior year |
| `email_opens` | share of emails opened before baseline, % |
| `credit_score` | credit score |
| `tenure_months` | months as a customer |
| `age_band` | age band, 1–6 |
| `flyer` | got a flyer announcing the visit (1 = yes) |
| `talked` | talked to the solicitor, 1–5 |
| `opened` | minutes at the door |
| `giving_prev` | giving in the prior campaign |
| `complaints` | complaints after baseline |
| `giving` | dollars given |

## Question

What is the average effect of a flyer announcing the visit on dollars given that does not run through minutes at the door, that is, with minutes at the door kept at the value it would take without the treatment?
