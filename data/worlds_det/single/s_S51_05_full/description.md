A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 6,000 rows.

`age`, `male`, `school_years`, `sbp`, `household_size`, `bmi`, `n_meds`, `smoker`, `distance_km` and `insured_before` were recorded at baseline, before `learned_status`. `learned_status` was chosen by the people and the staff working with them; the choice took account of `age`, `male`, `sbp`, `household_size`, `bmi` and `n_meds`. Nothing else entered the choice. `condoms_base` is the same outcome as `condoms`, measured once earlier; people learned their `learned_status` status before it was measured. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` was recorded at the follow-up, at the same time as `condoms`. Without `learned_status`, the change from `condoms_base` to `condoms` would on average have been the same for people that took `learned_status` as for comparable people that did not. Nothing unrecorded affects both `knowledge` and `condoms`.

`condoms_base` was measured after `learned_status` was known, and treated people had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `sbp` | systolic blood pressure, mmHg |
| `household_size` | household members |
| `bmi` | body-mass index |
| `n_meds` | regular medications |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `insured_before` | insured in the year before (1 = yes) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect on condoms bought at follow-up of changing HIV-prevention knowledge score from its value without the treatment (collecting one's HIV test results) to its value with it, for people who receive the treatment?
