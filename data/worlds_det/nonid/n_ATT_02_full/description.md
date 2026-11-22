A national panel survey of attitudes to immigration and personal economic shocks. The data contain 6,000 rows.

`age`, `female`, `school_years`, `news_trust` and `foreign_born_share` were recorded at baseline, before `job_loss`. `insecurity_w1` and `insecurity_w2` are two separate, imperfect measurements of the respondent's economic anxiety, which itself is not recorded. `job_loss` was chosen by the respondents and the staff working with them; the choice took account of `age`, `female` and `news_trust`. The choice also depended on the respondent's economic anxiety, which was not recorded. `oppose_prev` is the same outcome as `oppose`, measured once earlier; it was measured before `job_loss` began. `followup_mood` was recorded at the follow-up, at the same time as `oppose`.

`insecurity_w1`, the proxy meant to stand in for treatment selection, changes `oppose` directly. `insecurity_w1` affects `oppose` but not `oppose_prev`, and it tracks the respondent's economic anxiety, which also drives `job_loss`: the outcome changed differently for treated and untreated respondents. The respondent's economic anxiety, which was not recorded, matters more for `oppose` than it did for `oppose_prev`, and respondents where the respondent's economic anxiety is higher take `job_loss` more often: treated respondents were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `news_trust` | trust in news media, 1–5 |
| `foreign_born_share` | foreign-born share of the area, % |
| `insecurity_w1` | economic insecurity, wave 1 |
| `insecurity_w2` | economic insecurity, wave 2 |
| `job_loss` | lost a job in the past year (1 = yes) |
| `oppose_prev` | opposition at the previous wave |
| `followup_mood` | mood at follow-up, 1–5 |
| `oppose` | opposition to unauthorised immigration, 0–100 |

## Question

What is the average effect of losing a job on opposition to unauthorised immigration among the respondents who actually received it?
