Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 6,000 rows.

`pop_k`, `sc_majority`, `literacy`, `homeowner`, `church`, `union_hh`, `registered_years`, `precinct_density`, `news_days` and `party_id` were recorded at baseline, before `woman_head`. `reserved` records whether the seat of the village council head was reserved for a woman in the rotation. It was determined by chance. `woman_head` was chosen by the village councils and the staff working with them; the choice took account of `pop_k`, `sc_majority`, `homeowner`, `church`, `union_hh` and `registered_years`. The choice also depended on the village's civic capacity, which was not recorded. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `woman_head` began. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` was recorded at the follow-up, at the same time as `water`. Apart from its effect on `woman_head`, `reserved` has no effect on `water`. No village council is less likely to take `woman_head` because of `reserved`. `woman_head` has the same effect on `water` for every village council. `woman_head` affects `water` only through `women_meetings`. Nothing unrecorded affects both `women_meetings` and `water`.

The village's civic capacity, which was not recorded, matters more for `water` than it did for `water_prev`, and village councils where the village's civic capacity is higher take `woman_head` more often: treated village councils were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `homeowner` | owns a home (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `registered_years` | years registered to vote |
| `precinct_density` | precinct population density, log |
| `news_days` | days a week following the news |
| `party_id` | party identification, 1–7 |
| `reserved` | seat reserved for a woman (1 = yes) |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `water_prev` | drinking-water investment before |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

What is the average effect of having a woman as council head on drinking-water investment index across all village councils?
