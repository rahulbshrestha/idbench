County election returns after severe weather events and federal disaster declarations. The data contain 6,000 rows.

`pop_k`, `swing`, `damage`, `religious`, `income_band`, `ideology`, `foreign_born_share` and `news_trust` were recorded at baseline, before `declared`. `damage_idx` is assessed damage per capita relative to the declaration threshold, which sits at 0.00. `declared` was chosen by the counties and the staff working with them; the choice took account of `pop_k`, `swing`, `religious`, `income_band`, `ideology` and whether `damage_idx` is at or above the cutoff 0.00. The choice also depended on the county's partisanship, which was not recorded. `followup_mood` was recorded at the follow-up, at the same time as `inc_share`. Nothing else changes for counties at the cutoff of `damage_idx`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `swing` | in a swing state (1 = yes) |
| `damage` | storm damage, $m |
| `religious` | religious (1 = yes) |
| `income_band` | household income band, 1–10 |
| `ideology` | self-placed ideology, 1–7 |
| `foreign_born_share` | foreign-born share of the area, % |
| `news_trust` | trust in news media, 1–5 |
| `damage_idx` | assessed damage per capita, relative to the threshold |
| `declared` | received a disaster declaration (1 = yes) |
| `followup_mood` | mood at follow-up, 1–5 |
| `inc_share` | incumbent party's share, % |

## Question

What is the average effect of a federal disaster declaration on incumbent party's share among the counties at the threshold value 0.00 of the assessed damage per capita who would receive the treatment (a federal disaster declaration) if they were above the threshold, and would not receive it otherwise?
