A field experiment that sent letters to local party leaders encouraging them to recruit women candidates. The data contain 6,000 rows.

`members`, `urban`, `women_prev`, `precinct_density`, `news_days`, `union_hh`, `party_id`, `church`, `registered_years` and `homeowner` were recorded at baseline, before `recruited`. `letter` records whether the party branch received the encouragement letter. It was determined by chance. `recruited` was chosen by the party branches and the staff working with them; the choice took account of `members`, `urban`, `precinct_density`, `news_days`, `union_hh`, `party_id` and `letter`. The choice also depended on the branch's openness to new candidates, which was not recorded. `interest_followup` was recorded at the follow-up, at the same time as `women_share`. Apart from its effect on `recruited`, `letter` has no effect on `women_share`.



## Variables

| Column | Meaning |
|---|---|
| `members` | branch members, tens |
| `urban` | urban branch (1 = yes) |
| `women_prev` | women on the previous list, % |
| `precinct_density` | precinct population density, log |
| `news_days` | days a week following the news |
| `union_hh` | union household (1 = yes) |
| `party_id` | party identification, 1–7 |
| `church` | attends religious services weekly (1 = yes) |
| `registered_years` | years registered to vote |
| `homeowner` | owns a home (1 = yes) |
| `letter` | branch received the encouragement letter (1 = yes) |
| `recruited` | branch recruited a new woman candidate (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `women_share` | women's share of the list, % |

## Question

By how much does recruiting a new woman candidate shift the 75th percentile of women's share of the list, comparing everyone receiving it with no one receiving it?
