A direct-mail fundraising campaign that offered randomly varied matching ratios. The data contain 8,000 rows.

`years_donor`, `red_state` and `prior_gift` were recorded at enrolment. `mail_wave` measures how easy it was for the donor to obtain a high `match`; it varies continuously across donors. `match` was assigned by lottery to one of five equally spaced levels from 0.0 to 4.0. `gift_prev` is the same outcome as `gift`, measured once earlier; doses were already known when it was measured.

`gift_prev` was measured after doses were known, and donors had already responded.

## Variables

| Column | Meaning |
|---|---|
| `years_donor` | years as a donor |
| `red_state` | lives in a red state (1 = yes) |
| `prior_gift` | largest prior gift, $10s |
| `mail_wave` | mail-wave timing index |
| `match` | match ratio offered, ×1 |
| `gift_prev` | amount given the year before |
| `gift` | amount given, $ |

## Question

Comparing two points on the dose-response curve of the match ratio offered: what is the average amount given if the match ratio offered were set to 3.0 for every donor, minus the average if it were set to 1.0?
