An ultra-poor graduation programme with an asset transfer followed by consumption support. The data contain 8,000 rows.

`hh_size` and `female_head` were recorded at enrolment. Treatment had two stages: `asset` at the start, then `income_6m` was measured, then `support`. At each stage the treatment was assigned by lottery with probability one half.

`income_6m` is changed by `asset` and also drives `support`. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `income_6m`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `asset` | received a productive asset (1 = yes) |
| `income_6m` | income after 6 months, $ |
| `support` | received consumption support (1 = yes) |
| `consumption` | consumption per capita after 2 years, $ |

## Question

What would be the average consumption per capita after 2 years if every household had "received a productive asset" and then had "received consumption support" only when income after 6 months was below 45.7, compared with no household ever having either?
