Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 6,000 rows.

`pop_k`, `sc_majority`, `literacy`, `church`, `news_days`, `registered_years`, `union_hh` and `precinct_density` were recorded at baseline, before `woman_head`. `woman_head` was chosen by the village councils and the staff working with them; the choice took account of `pop_k`, `sc_majority`, `church`, `news_days` and `registered_years`. The choice also depended on the village's civic capacity, which was not recorded. `women_meetings` also depended on the local women's organisations, which was not recorded and which also shapes `water`. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `woman_head` began. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` was recorded at the follow-up, at the same time as `water`.

The local women's organisations, which was not recorded, drives how `women_meetings` responds and matters for `water` but not equally for `water_prev`: outcome trends differ across mediator groups. `grievances` is changed by `woman_head` and then affects both `women_meetings` and `water`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `church` | attends religious services weekly (1 = yes) |
| `news_days` | days a week following the news |
| `registered_years` | years registered to vote |
| `union_hh` | union household (1 = yes) |
| `precinct_density` | precinct population density, log |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `water_prev` | drinking-water investment before |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

What is the average effect on drinking-water investment index of changing women's attendance at meetings from its value without the treatment (having a woman as council head) to its value with it, for village councils who receive the treatment?
