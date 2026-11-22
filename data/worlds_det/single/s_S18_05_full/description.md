Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 6,000 rows.

`pop_k`, `sc_majority`, `literacy`, `union_hh`, `church`, `registered_years`, `homeowner` and `news_days` were recorded at baseline, before `woman_head`. `reserved` records whether the seat of the village council head was reserved for a woman in the rotation. It was determined by chance. `woman_head` was chosen by the village councils and the staff working with them; the choice took account of `pop_k`, `sc_majority`, `union_hh`, `church`, `registered_years` and `reserved`. The choice also depended on the village's civic capacity, which was not recorded. `women_meetings` also depended on the local women's organisations, which was not recorded and which also shapes `water`. `water_prev` is the same outcome as `water`, measured once earlier; village councils learned their `woman_head` status before it was measured. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` was recorded at the follow-up, at the same time as `water`. Apart from its effect on `woman_head`, `reserved` has no effect on `water`. No village council is less likely to take `woman_head` because of `reserved`. `woman_head` has the same effect on `water` for every village council. Without `woman_head`, the change from `water_prev` to `water` would on average have been the same for village councils that took `woman_head` as for comparable village councils that did not.

`water_prev` was measured after `woman_head` was known, and treated village councils had already responded. `woman_head` changes `water` through routes other than `women_meetings`, including through `grievances`.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `union_hh` | union household (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `registered_years` | years registered to vote |
| `homeowner` | owns a home (1 = yes) |
| `news_days` | days a week following the news |
| `reserved` | seat reserved for a woman (1 = yes) |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `water_prev` | drinking-water investment before |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

What is the average effect of having a woman as council head on drinking-water investment index across all village councils?
