County election returns after severe weather events and federal disaster declarations. The data contain 6,000 rows.

`pop_k`, `swing`, `damage`, `religious`, `rural`, `news_trust`, `foreign_born_share`, `ideology`, `income_band` and `contact_score` were recorded at baseline, before `declared`. `damage_idx` is assessed damage per capita relative to the declaration threshold, which sits at 0.00. `declared` was assigned by a computer-generated lottery. `followup_mood` was recorded at the follow-up, at the same time as `inc_share`. Nothing else changes for counties at the cutoff of `damage_idx`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `swing` | in a swing state (1 = yes) |
| `damage` | storm damage, $m |
| `religious` | religious (1 = yes) |
| `rural` | lives in a rural area (1 = yes) |
| `news_trust` | trust in news media, 1–5 |
| `foreign_born_share` | foreign-born share of the area, % |
| `ideology` | self-placed ideology, 1–7 |
| `income_band` | household income band, 1–10 |
| `contact_score` | contact with outgroups, 1–5 |
| `damage_idx` | assessed damage per capita, relative to the threshold |
| `declared` | received a disaster declaration (1 = yes) |
| `followup_mood` | mood at follow-up, 1–5 |
| `inc_share` | incumbent party's share, % |

## Question

What is the average effect of a federal disaster declaration on incumbent party's share among counties in swing states?
