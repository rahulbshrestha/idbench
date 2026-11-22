A door-to-door charity fundraising experiment that warned some households of the visit with a flyer. The data contain 6,000 rows.

`income_k`, `owner`, `past_gifts`, `past_purchases`, `tenure_months`, `app_user`, `email_opens` and `age_band` were recorded at baseline, before `flyer`. `flyer` was chosen by the households and the staff working with them; the choice took account of `income_k`, `owner`, `past_purchases`, `tenure_months` and `app_user`. The choice also depended on the household's altruism, which was not recorded. `opened` also depended on the household's sense of social pressure, which was not recorded and which also shapes `giving`. `giving_prev` is the same outcome as `giving`, measured once earlier; it was measured before `flyer` began. `talked` and `opened` were measured after `flyer` began and before `giving`. `complaints` was recorded at the follow-up, at the same time as `giving`. `flyer` has the same effect on `giving` for every household. Without `flyer`, the change from `giving_prev` to `giving` would on average have been the same for households that took `flyer` as for comparable households that did not.

`flyer` changes `giving` through routes other than `opened`, including through `talked`.

## Variables

| Column | Meaning |
|---|---|
| `income_k` | area median income, $1000s |
| `owner` | owns the home (1 = yes) |
| `past_gifts` | gifts in the prior year |
| `past_purchases` | purchases in the prior year |
| `tenure_months` | months as a customer |
| `app_user` | uses the mobile app (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `age_band` | age band, 1–6 |
| `flyer` | got a flyer announcing the visit (1 = yes) |
| `talked` | talked to the solicitor, 1–5 |
| `opened` | minutes at the door |
| `giving_prev` | giving in the prior campaign |
| `complaints` | complaints after baseline |
| `giving` | dollars given |

## Question

What is the average effect of a flyer announcing the visit on dollars given across all households?
