Household surveys in urban neighbourhoods where a microlender opened branches. The data contain 6,000 rows.

`hh_size`, `female_head`, `assets`, `mobile_phone`, `roof_metal`, `livestock`, `hh_members`, `land_acres` and `head_school` were recorded at baseline, before `borrowed`. `branch_area` records whether the household's neighbourhood was chosen for a new branch. It was determined by chance. Some households already had `borrowed` at the first measurement (`loan_before`). Between the two measurements, take-up rose sharply in one group of households (`new_branch` = 1) and little elsewhere. `profit_prev` is the same outcome as `profits`, measured once earlier; it was measured before `borrowed` began. `savings_followup` was recorded at the follow-up, at the same time as `profits`. Apart from its effect on `borrowed`, `branch_area` has no effect on `profits`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `assets` | assets index |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `roof_metal` | metal roof (1 = yes) |
| `livestock` | livestock units |
| `hh_members` | household members |
| `land_acres` | land owned, acres |
| `head_school` | years of schooling of the household head |
| `branch_area` | neighbourhood got a branch (1 = yes) |
| `borrowed` | took a microloan (1 = yes) |
| `profit_prev` | business profits at the first round |
| `savings_followup` | savings at follow-up, $10s |
| `profits` | business profits, per month |
| `new_branch` | area where a branch opened between survey rounds (1 = yes) |
| `loan_before` | had a microloan at the first round (1 = yes) |

## Question

What is the average effect of taking a microloan on business profits among the households in areas where a branch opened between the survey rounds who started the treatment (taking a microloan) between the two measurements because take-up rose there?
