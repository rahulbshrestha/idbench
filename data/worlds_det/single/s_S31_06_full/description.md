County election returns after severe weather events and federal disaster declarations. The data contain 6,000 rows.

`pop_k`, `swing`, `damage`, `news_trust`, `income_band` and `foreign_born_share` were recorded at baseline, before `declared`. `damage_idx` is assessed damage per capita relative to the declaration threshold, which sits at 0.00. `declared` was given to every county with `damage_idx` at or above 0.00 and to no county below it. `followup_mood` was recorded at the follow-up, at the same time as `inc_share`. Nothing else changes for counties at the cutoff of `damage_idx`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `swing` | in a swing state (1 = yes) |
| `damage` | storm damage, $m |
| `news_trust` | trust in news media, 1–5 |
| `income_band` | household income band, 1–10 |
| `foreign_born_share` | foreign-born share of the area, % |
| `damage_idx` | assessed damage per capita, relative to the threshold |
| `declared` | received a disaster declaration (1 = yes) |
| `followup_mood` | mood at follow-up, 1–5 |
| `inc_share` | incumbent party's share, % |

## Question

What is the average effect of a federal disaster declaration on incumbent party's share for counties whose value of the assessed damage per capita lies within 0.3 of the threshold 0.00?
