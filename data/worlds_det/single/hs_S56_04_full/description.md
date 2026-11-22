A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 1,500 rows.

`age`, `male`, `school_years`, `distance_km`, `smoker`, `insured_before`, `n_meds` and `sbp` were recorded at baseline, before `learned_status`. `learned_status` was assigned by a computer-generated lottery. `knowledge` also depended on the person's attitude to risk, which was not recorded and which also shapes `condoms`. `condoms_base` is the same outcome as `condoms`, measured once earlier; it was measured before `learned_status` began. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` comes from the follow-up survey. Without `learned_status`, the change from `condoms_base` to `condoms` would on average have been the same for people that took `learned_status` as for comparable people that did not.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `distance_km` | km to the nearest clinic |
| `smoker` | current smoker (1 = yes) |
| `insured_before` | insured in the year before (1 = yes) |
| `n_meds` | regular medications |
| `sbp` | systolic blood pressure, mmHg |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up that does not run through HIV-prevention knowledge score, that is, with HIV-prevention knowledge score kept at the value it would take without the treatment?
