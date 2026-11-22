A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 6,000 rows.

`age`, `male`, `school_years`, `sbp` and `insured_before` were recorded at baseline, before `learned_status`. `learned_status` was chosen by the people and the staff working with them; the choice took account of `age`, `male` and `sbp`. The choice also depended on the person's concern about sexual health, which was not recorded. `knowledge` also depended on the person's attitude to risk, which was not recorded and which also shapes `condoms`. `condoms_base` is the same outcome as `condoms`, measured once earlier; it was measured before `learned_status` began. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` was recorded at the follow-up, at the same time as `condoms`.

The person's attitude to risk, which was not recorded, drives how `knowledge` responds and matters for `condoms` but not equally for `condoms_base`: outcome trends differ across mediator groups. `counselling_min` is changed by `learned_status` and then affects both `knowledge` and `condoms`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up that does not run through HIV-prevention knowledge score, that is, with HIV-prevention knowledge score kept at the value it would take without the treatment?
