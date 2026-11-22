Household surveys in urban neighbourhoods where a microlender opened branches. The data contain 1,500 rows.

`hh_size`, `female_head`, `assets`, `dist_market` and `livestock` were recorded at baseline, before `borrowed`. `branch_area` records whether the household's neighbourhood was chosen for a new branch. `borrowed` was available only to households that received `branch_area`; those households chose whether to take it up, taking account of information recorded at baseline. Nothing else entered the choice. `profit_prev` is the same outcome as `profits`, measured once earlier; it was measured before `borrowed` began. `savings_followup` comes from the follow-up survey. Apart from its effect on `borrowed`, `branch_area` has no effect on `profits`. No household is less likely to take `borrowed` because of `branch_area`. Without `borrowed`, the change from `profit_prev` to `profits` would on average have been the same for households that took `borrowed` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `assets` | assets index |
| `dist_market` | km to the nearest market |
| `livestock` | livestock units |
| `branch_area` | neighbourhood got a branch (1 = yes) |
| `borrowed` | took a microloan (1 = yes) |
| `profit_prev` | business profits at the first round |
| `savings_followup` | savings at follow-up, $10s |
| `profits` | business profits, per month |

## Question

What is the average effect of taking a microloan on business profits among the households who actually received it?
