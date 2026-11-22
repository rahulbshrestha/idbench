A door-to-door charity fundraising experiment that warned some households of the visit with a flyer. The data contain 6,000 rows.

`income_k`, `owner`, `past_gifts`, `app_user`, `tenure_months`, `credit_score`, `age_band`, `past_purchases`, `urban` and `email_opens` were recorded at baseline, before `flyer`. `flyer` was assigned by a computer-generated lottery. `opened` was set by the study team at random for each household, independently of `flyer`. `talked` and `opened` were measured after `flyer` began and before `giving`. `complaints` was recorded at the follow-up, at the same time as `giving`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | area median income, $1000s |
| `owner` | owns the home (1 = yes) |
| `past_gifts` | gifts in the prior year |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `past_purchases` | purchases in the prior year |
| `urban` | lives in a city (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `flyer` | got a flyer announcing the visit (1 = yes) |
| `talked` | talked to the solicitor, 1–5 |
| `opened` | minutes at the door |
| `complaints` | complaints after baseline |
| `giving` | dollars given |

## Question

If minutes at the door were held at 5.3 for everyone, what would be the average effect of a flyer announcing the visit on dollars given?
