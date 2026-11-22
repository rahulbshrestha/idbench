A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 1,500 rows.

`age`, `male`, `school_years`, `n_meds`, `household_size`, `distance_km`, `smoker`, `bmi` and `insured_before` were recorded at baseline, before `learned_status`. `learned_status` was chosen by the people and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the person's concern about sexual health, which was not recorded. `knowledge` also depended on the person's attitude to risk, which was not recorded and which also shapes `condoms`. `condoms_base` is the same outcome as `condoms`, measured once earlier; it was measured before `learned_status` began. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` comes from the follow-up survey.

The person's attitude to risk, which was not recorded, drives how `knowledge` responds and matters for `condoms` but not equally for `condoms_base`: outcome trends differ across mediator groups. `counselling_min` is changed by `learned_status` and then affects both `knowledge` and `condoms`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `n_meds` | regular medications |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `smoker` | current smoker (1 = yes) |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up that does not run through HIV-prevention knowledge score, that is, with HIV-prevention knowledge score kept at the value it would take without the treatment?
