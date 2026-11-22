Household surveys in urban neighbourhoods where a microlender opened branches. The data contain 1,500 rows.

`hh_size`, `female_head`, `assets`, `land_acres`, `dist_market`, `head_school` and `hh_members` were recorded at baseline, before `borrowed`. `branch_area` records whether the household's neighbourhood was chosen for a new branch. `borrowed` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `profit_prev` is the same outcome as `profits`, measured once earlier; households learned their `borrowed` status before it was measured. `savings_followup` comes from the follow-up survey. No household is less likely to take `borrowed` because of `branch_area`.

The effect differs across households (it varies with `female_head` and the household's entrepreneurship), so the complier effect is not the population effect. `profit_prev` was measured after `borrowed` was known, and treated households had already responded. The effect differs between the kinds of households that take `borrowed` and those that do not, so the effect on the treated does not extend to the rest. `branch_area` affects `profits` but not `profit_prev`, and it also drives `borrowed`: the outcome changed differently for treated and untreated households. `branch_area` changes `profits` directly, whether or not the household takes `borrowed`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `assets` | assets index |
| `land_acres` | land owned, acres |
| `dist_market` | km to the nearest market |
| `head_school` | years of schooling of the household head |
| `hh_members` | household members |
| `branch_area` | neighbourhood got a branch (1 = yes) |
| `borrowed` | took a microloan (1 = yes) |
| `profit_prev` | business profits at the first round |
| `savings_followup` | savings at follow-up, $10s |
| `profits` | business profits, per month |

## Question

What is the average effect of taking a microloan on business profits across all households?
