County election returns after severe weather events and federal disaster declarations. The data contain 1,500 rows.

`pop_k`, `swing`, `damage`, `news_trust`, `ideology`, `contact_score`, `religious`, `foreign_born_share`, `income_band` and `rural` were recorded at baseline, before `declared`. `damage_idx` is assessed damage per capita relative to the declaration threshold, which sits at 0.00. `declared` was chosen by the counties and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the county's partisanship, which was not recorded. `followup_mood` comes from the follow-up survey. Nothing else changes for counties at the cutoff of `damage_idx`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `swing` | in a swing state (1 = yes) |
| `damage` | storm damage, $m |
| `news_trust` | trust in news media, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `contact_score` | contact with outgroups, 1–5 |
| `religious` | religious (1 = yes) |
| `foreign_born_share` | foreign-born share of the area, % |
| `income_band` | household income band, 1–10 |
| `rural` | lives in a rural area (1 = yes) |
| `damage_idx` | assessed damage per capita, relative to the threshold |
| `declared` | received a disaster declaration (1 = yes) |
| `followup_mood` | mood at follow-up, 1–5 |
| `inc_share` | incumbent party's share, % |

## Question

What is the average effect of a federal disaster declaration on incumbent party's share among the counties at the threshold value 0.00 of the assessed damage per capita who would receive the treatment (a federal disaster declaration) if they were above the threshold, and would not receive it otherwise?
