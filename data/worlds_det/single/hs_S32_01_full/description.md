County election returns after severe weather events and federal disaster declarations. The data contain 1,500 rows.

`pop_k`, `swing`, `damage`, `religious`, `contact_score`, `ideology` and `foreign_born_share` were recorded at baseline, before `declared`. `damage_idx` is assessed damage per capita relative to the declaration threshold, which sits at 0.00. `declared` was given to every county with `damage_idx` at or above 0.00 and to no county below it. `inc_prev` is the same outcome as `inc_share`, measured once earlier; counties learned their `declared` status before it was measured. `followup_mood` comes from the follow-up survey. `declared` has the same effect on `inc_share` for every county. Nothing else changes for counties at the cutoff of `damage_idx`. Without `declared`, the change from `inc_prev` to `inc_share` would on average have been the same for counties that took `declared` as for comparable counties that did not.

`inc_prev` was measured after `declared` was known, and treated counties had already responded.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `swing` | in a swing state (1 = yes) |
| `damage` | storm damage, $m |
| `religious` | religious (1 = yes) |
| `contact_score` | contact with outgroups, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `foreign_born_share` | foreign-born share of the area, % |
| `damage_idx` | assessed damage per capita, relative to the threshold |
| `declared` | received a disaster declaration (1 = yes) |
| `inc_prev` | incumbent party's share at the previous election |
| `followup_mood` | mood at follow-up, 1–5 |
| `inc_share` | incumbent party's share, % |

## Question

What is the average effect of a federal disaster declaration on incumbent party's share among the counties who actually received it?
