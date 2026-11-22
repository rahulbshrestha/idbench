A door-to-door charity fundraising experiment that warned some households of the visit with a flyer. The data contain 1,500 rows.

`income_k`, `owner`, `past_gifts`, `past_purchases`, `app_user`, `age_band`, `tenure_months` and `email_opens` were recorded at baseline, before `flyer`. `flyer` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `talked` and `opened` were measured after `flyer` began and before `giving`. `complaints` comes from the follow-up survey. Nothing unrecorded affects both `opened` and `giving`.

Treatment was not randomized: `flyer` was chosen by the people involved; it depends on `income_k`, `owner`, `past_purchases`, `app_user` and `age_band`. `opened` was not assigned at random; it follows from `flyer`, `income_k`, `talked` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `income_k` | area median income, $1000s |
| `owner` | owns the home (1 = yes) |
| `past_gifts` | gifts in the prior year |
| `past_purchases` | purchases in the prior year |
| `app_user` | uses the mobile app (1 = yes) |
| `age_band` | age band, 1–6 |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `flyer` | got a flyer announcing the visit (1 = yes) |
| `talked` | talked to the solicitor, 1–5 |
| `opened` | minutes at the door |
| `complaints` | complaints after baseline |
| `giving` | dollars given |

## Question

If minutes at the door were held at 5.6 for everyone, what would be the average effect of a flyer announcing the visit on dollars given?
