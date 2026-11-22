Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 6,000 rows.

`pop_k`, `sc_majority`, `literacy`, `party_id`, `precinct_density`, `news_days`, `church`, `homeowner`, `union_hh` and `registered_years` were recorded at baseline, before `woman_head`. `woman_head` was assigned by a computer-generated lottery. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `woman_head` began. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` was recorded at the follow-up, at the same time as `water`. Without `woman_head`, the change from `water_prev` to `water` would on average have been the same for village councils that took `woman_head` as for comparable village councils that did not. Nothing unrecorded affects both `women_meetings` and `water`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `party_id` | party identification, 1–7 |
| `precinct_density` | precinct population density, log |
| `news_days` | days a week following the news |
| `church` | attends religious services weekly (1 = yes) |
| `homeowner` | owns a home (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `registered_years` | years registered to vote |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `water_prev` | drinking-water investment before |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

What is the average effect of having a woman as council head on drinking-water investment index that does not run through women's attendance at meetings, that is, with women's attendance at meetings kept at the value it would take without the treatment?
