An online survey experiment informing voters about how hard the naturalisation process is. The data contain 1,500 rows.

`age`, `female`, `school_years`, `religious` and `contact_score` were recorded at baseline, before `informed`. `informed` was chosen by the respondents and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the respondent's ideology, which was not recorded. `knowledge` also depended on the respondent's prior views on naturalisation, which was not recorded and which also shapes `support`. `read_time` and `knowledge` were measured after `informed` began and before `support`. `followup_mood` comes from the follow-up survey.

Treatment was not randomized: `informed` was chosen by the people involved; it depends on `age`, `female` and `religious`, and on the respondent's ideology. `knowledge` was not assigned at random; it follows from `informed`, `age`, `read_time` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `religious` | religious (1 = yes) |
| `contact_score` | contact with outgroups, 1–5 |
| `informed` | shown the information about the process (1 = yes) |
| `read_time` | seconds spent on the page |
| `knowledge` | knowledge of the process, 0–10 |
| `followup_mood` | mood at follow-up, 1–5 |
| `support` | support for easing naturalisation, 0–100 |

## Question

If knowledge of the process were held at 10.0 for everyone, what would be the average effect of being shown the information about naturalisation on support for easing naturalisation?
