Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 6,000 rows.

`pop_k`, `sc_majority`, `literacy`, `party_id`, `precinct_density`, `homeowner`, `church`, `union_hh`, `news_days` and `registered_years` were recorded at baseline, before `woman_head`. `woman_head` was chosen by the village councils and the staff working with them; the choice took account of `pop_k`, `sc_majority`, `party_id`, `precinct_density`, `homeowner` and `church`. Nothing else entered the choice. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` was recorded at the follow-up, at the same time as `water`. Nothing unrecorded affects both `women_meetings` and `water`.

Treatment was not randomized: `woman_head` was chosen by the people involved; it depends on `pop_k`, `sc_majority`, `party_id`, `precinct_density`, `homeowner` and `church`. `women_meetings` was not assigned at random; it follows from `woman_head`, `pop_k`, `grievances` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `party_id` | party identification, 1–7 |
| `precinct_density` | precinct population density, log |
| `homeowner` | owns a home (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `news_days` | days a week following the news |
| `registered_years` | years registered to vote |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

If women's attendance at meetings were held at 60.0 for everyone, what would be the average effect of having a woman as council head on drinking-water investment index?
