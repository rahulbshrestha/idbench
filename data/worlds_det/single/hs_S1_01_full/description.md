County election returns after severe weather events and federal disaster declarations. The data contain 1,500 rows.

`pop_k`, `swing`, `damage`, `contact_score`, `religious`, `rural`, `news_trust`, `ideology`, `foreign_born_share` and `income_band` were recorded at baseline, before `declared`. `damage_idx` is assessed damage per capita relative to the declaration threshold, which sits at 0.00. `declared` was assigned by a computer-generated lottery. `inc_prev` is the same outcome as `inc_share`, measured once earlier; counties learned their `declared` status before it was measured. `followup_mood` comes from the follow-up survey. Nothing else changes for counties at the cutoff of `damage_idx`. Without `declared`, the change from `inc_prev` to `inc_share` would on average have been the same for counties that took `declared` as for comparable counties that did not.

`inc_prev` was measured after `declared` was known, and treated counties had already responded. The effect differs across counties (it varies with `swing` and the county's partisanship), so the effect at the cutoff does not extend to counties away from it.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `swing` | in a swing state (1 = yes) |
| `damage` | storm damage, $m |
| `contact_score` | contact with outgroups, 1–5 |
| `religious` | religious (1 = yes) |
| `rural` | lives in a rural area (1 = yes) |
| `news_trust` | trust in news media, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `foreign_born_share` | foreign-born share of the area, % |
| `income_band` | household income band, 1–10 |
| `damage_idx` | assessed damage per capita, relative to the threshold |
| `declared` | received a disaster declaration (1 = yes) |
| `inc_prev` | incumbent party's share at the previous election |
| `followup_mood` | mood at follow-up, 1–5 |
| `inc_share` | incumbent party's share, % |

## Question

What is the average effect of a federal disaster declaration on incumbent party's share among the counties who actually received it?
