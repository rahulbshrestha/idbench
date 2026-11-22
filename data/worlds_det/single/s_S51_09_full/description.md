Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 6,000 rows.

`pop_k`, `sc_majority`, `literacy`, `registered_years` and `precinct_density` were recorded at baseline, before `woman_head`. `woman_head` was chosen by the village councils and the staff working with them; the choice took account of `pop_k`, `sc_majority` and `registered_years`. Nothing else entered the choice. `water_prev` is the same outcome as `water`, measured once earlier; village councils learned their `woman_head` status before it was measured. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` was recorded at the follow-up, at the same time as `water`. Without `woman_head`, the change from `water_prev` to `water` would on average have been the same for village councils that took `woman_head` as for comparable village councils that did not. Nothing unrecorded affects both `women_meetings` and `water`.

`water_prev` was measured after `woman_head` was known, and treated village councils had already responded.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `registered_years` | years registered to vote |
| `precinct_density` | precinct population density, log |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `water_prev` | drinking-water investment before |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

What is the average effect on drinking-water investment index of changing women's attendance at meetings from its value without the treatment (having a woman as council head) to its value with it, for village councils who receive the treatment?
