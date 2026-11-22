A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 6,000 rows.

`age`, `male`, `school_years`, `n_meds`, `sbp`, `bmi` and `smoker` were recorded at baseline, before `learned_status`. `learned_status` was chosen by the people and the staff working with them; the choice took account of `age`, `male`, `n_meds` and `sbp`. The choice also depended on the person's concern about sexual health, which was not recorded. `condoms_base` is the same outcome as `condoms`, measured once earlier; people learned their `learned_status` status before it was measured. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` was recorded at the follow-up, at the same time as `condoms`. Apart from its effect on `learned_status`, `voucher` has no effect on `condoms`. No person is less likely to take `learned_status` because of `voucher`. `learned_status` has the same effect on `condoms` for every person. Without `learned_status`, the change from `condoms_base` to `condoms` would on average have been the same for people that took `learned_status` as for comparable people that did not. `learned_status` affects `condoms` only through `knowledge`. Nothing unrecorded affects both `knowledge` and `condoms`.

`condoms_base` was measured after `learned_status` was known, and treated people had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `n_meds` | regular medications |
| `sbp` | systolic blood pressure, mmHg |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `voucher` | received a cash voucher for collecting results (1 = yes) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up among the people who actually received it?
