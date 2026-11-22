Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 1,500 rows.

`pop_k`, `sc_majority`, `literacy`, `homeowner`, `registered_years`, `union_hh`, `precinct_density` and `church` were recorded at baseline, before `woman_head`. `woman_head` was chosen by the village councils and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` comes from the follow-up survey. Nothing unrecorded affects both `women_meetings` and `water`.

Treatment was not randomized: `woman_head` was chosen by the people involved; it depends on `pop_k`, `sc_majority`, `homeowner`, `registered_years` and `union_hh`. `women_meetings` was not assigned at random; it follows from `woman_head`, `pop_k`, `grievances` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `homeowner` | owns a home (1 = yes) |
| `registered_years` | years registered to vote |
| `union_hh` | union household (1 = yes) |
| `precinct_density` | precinct population density, log |
| `church` | attends religious services weekly (1 = yes) |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

If women's attendance at meetings were held at 50.0 for everyone, what would be the average effect of having a woman as council head on drinking-water investment index?
