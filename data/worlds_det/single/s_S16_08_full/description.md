Household surveys in urban neighbourhoods where a microlender opened branches. The data contain 6,000 rows.

`hh_size`, `female_head`, `assets`, `dist_market` and `mobile_phone` were recorded at baseline, before `borrowed`. `branch_area` records whether the household's neighbourhood was chosen for a new branch. It was determined by chance. `borrowed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_head`, `dist_market` and `branch_area`. The choice also depended on the household's entrepreneurship, which was not recorded. `profit_prev` is the same outcome as `profits`, measured once earlier; it was measured before `borrowed` began. `savings_followup` was recorded at the follow-up, at the same time as `profits`. Apart from its effect on `borrowed`, `branch_area` has no effect on `profits`. No household is less likely to take `borrowed` because of `branch_area`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `assets` | assets index |
| `dist_market` | km to the nearest market |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `branch_area` | neighbourhood got a branch (1 = yes) |
| `borrowed` | took a microloan (1 = yes) |
| `profit_prev` | business profits at the first round |
| `savings_followup` | savings at follow-up, $10s |
| `profits` | business profits, per month |

## Question

What is the average effect of taking a microloan on business profits among the households who would receive the treatment (taking a microloan) if their neighbourhood gets a branch, and would not receive it otherwise?
