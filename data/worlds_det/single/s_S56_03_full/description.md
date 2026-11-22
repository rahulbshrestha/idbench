Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 6,000 rows.

`pop_k`, `sc_majority`, `literacy`, `precinct_density`, `union_hh`, `registered_years` and `news_days` were recorded at baseline, before `woman_head`. `woman_head` was assigned by a computer-generated lottery. `women_meetings` also depended on the local women's organisations, which was not recorded and which also shapes `water`. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `woman_head` began. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` was recorded at the follow-up, at the same time as `water`. Without `woman_head`, the change from `water_prev` to `water` would on average have been the same for village councils that took `woman_head` as for comparable village councils that did not.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `precinct_density` | precinct population density, log |
| `union_hh` | union household (1 = yes) |
| `registered_years` | years registered to vote |
| `news_days` | days a week following the news |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `water_prev` | drinking-water investment before |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

What is the average effect on drinking-water investment index of changing women's attendance at meetings from its value without the treatment (having a woman as council head) to its value with it, for village councils who receive the treatment?
