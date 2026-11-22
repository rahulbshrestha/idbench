An online survey experiment informing voters about how hard the naturalisation process is. The data contain 1,500 rows.

`age`, `female`, `school_years`, `religious`, `news_trust`, `contact_score`, `ideology`, `rural`, `income_band` and `foreign_born_share` were recorded at baseline, before `informed`. `informed` was chosen by the respondents and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the respondent's ideology, which was not recorded. `knowledge` also depended on the respondent's prior views on naturalisation, which was not recorded and which also shapes `support`. `read_time` and `knowledge` were measured after `informed` began and before `support`. `followup_mood` comes from the follow-up survey.

`read_time` is changed by `informed` and then affects both `knowledge` and `support`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `religious` | religious (1 = yes) |
| `news_trust` | trust in news media, 1–5 |
| `contact_score` | contact with outgroups, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `rural` | lives in a rural area (1 = yes) |
| `income_band` | household income band, 1–10 |
| `foreign_born_share` | foreign-born share of the area, % |
| `informed` | shown the information about the process (1 = yes) |
| `read_time` | seconds spent on the page |
| `knowledge` | knowledge of the process, 0–10 |
| `followup_mood` | mood at follow-up, 1–5 |
| `support` | support for easing naturalisation, 0–100 |

## Question

What is the average effect of being shown the information about naturalisation on support for easing naturalisation that does not run through knowledge of the process, that is, with knowledge of the process kept at the value it would take without the treatment?
