A field experiment that sent letters to local party leaders encouraging them to recruit women candidates. The data contain 6,000 rows.

`members`, `urban`, `women_prev`, `news_days`, `party_id`, `precinct_density`, `homeowner`, `registered_years`, `union_hh` and `church` were recorded at baseline, before `recruited`. `letter` records whether the party branch received the encouragement letter. It was determined by chance. `recruited` was available only to party branches that received `letter`; those party branches chose whether to take it up, taking account of `members`, `urban`, `news_days`, `party_id`, `precinct_density` and `homeowner`. The choice also depended on the branch's openness to new candidates, which was not recorded. `women_share_prev` is the same outcome as `women_share`, measured once earlier; it was measured before `recruited` began. `interest_followup` was recorded at the follow-up, at the same time as `women_share`. Apart from its effect on `recruited`, `letter` has no effect on `women_share`. No party branch is less likely to take `recruited` because of `letter`.

The branch's openness to new candidates, which was not recorded, matters more for `women_share` than it did for `women_share_prev`, and party branches where the branch's openness to new candidates is higher take `recruited` more often: treated party branches were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `members` | branch members, tens |
| `urban` | urban branch (1 = yes) |
| `women_prev` | women on the previous list, % |
| `news_days` | days a week following the news |
| `party_id` | party identification, 1–7 |
| `precinct_density` | precinct population density, log |
| `homeowner` | owns a home (1 = yes) |
| `registered_years` | years registered to vote |
| `union_hh` | union household (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `letter` | branch received the encouragement letter (1 = yes) |
| `recruited` | branch recruited a new woman candidate (1 = yes) |
| `women_share_prev` | women's share of the previous list |
| `interest_followup` | political interest at follow-up, 1–4 |
| `women_share` | women's share of the list, % |

## Question

What is the average effect of recruiting a new woman candidate on women's share of the list among the party branches who actually received it?
