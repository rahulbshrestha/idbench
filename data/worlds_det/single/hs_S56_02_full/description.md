Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 1,500 rows.

`pop_k`, `sc_majority`, `literacy`, `precinct_density`, `union_hh`, `news_days`, `church`, `registered_years`, `homeowner` and `party_id` were recorded at baseline, before `woman_head`. `woman_head` was assigned by a computer-generated lottery. `women_meetings` also depended on the local women's organisations, which was not recorded and which also shapes `water`. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `woman_head` began. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` comes from the follow-up survey. Without `woman_head`, the change from `water_prev` to `water` would on average have been the same for village councils that took `woman_head` as for comparable village councils that did not.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `precinct_density` | precinct population density, log |
| `union_hh` | union household (1 = yes) |
| `news_days` | days a week following the news |
| `church` | attends religious services weekly (1 = yes) |
| `registered_years` | years registered to vote |
| `homeowner` | owns a home (1 = yes) |
| `party_id` | party identification, 1–7 |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `water_prev` | drinking-water investment before |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

What is the average effect of having a woman as council head on drinking-water investment index that does not run through women's attendance at meetings, that is, with women's attendance at meetings kept at the value it would take without the treatment?
