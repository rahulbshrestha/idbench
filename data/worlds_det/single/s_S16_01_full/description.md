A field experiment that sent letters to local party leaders encouraging them to recruit women candidates. The data contain 6,000 rows.

`members`, `urban`, `women_prev`, `registered_years`, `union_hh`, `party_id`, `news_days`, `homeowner`, `church` and `precinct_density` were recorded at baseline, before `recruited`. `letter` records whether the party branch received the encouragement letter. It was determined by chance. `recruited` was chosen by the party branches and the staff working with them; the choice took account of `members`, `urban`, `registered_years`, `union_hh`, `party_id`, `news_days` and `letter`. The choice also depended on the branch's openness to new candidates, which was not recorded. `interest_followup` was recorded at the follow-up, at the same time as `women_share`. Apart from its effect on `recruited`, `letter` has no effect on `women_share`. No party branch is less likely to take `recruited` because of `letter`.



## Variables

| Column | Meaning |
|---|---|
| `members` | branch members, tens |
| `urban` | urban branch (1 = yes) |
| `women_prev` | women on the previous list, % |
| `registered_years` | years registered to vote |
| `union_hh` | union household (1 = yes) |
| `party_id` | party identification, 1–7 |
| `news_days` | days a week following the news |
| `homeowner` | owns a home (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `precinct_density` | precinct population density, log |
| `letter` | branch received the encouragement letter (1 = yes) |
| `recruited` | branch recruited a new woman candidate (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `women_share` | women's share of the list, % |

## Question

What is the average effect of recruiting a new woman candidate on women's share of the list among the party branches who would receive the treatment (recruiting a new woman candidate) if the branch receives the encouragement letter, and would not receive it otherwise?
