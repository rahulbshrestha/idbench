A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 1,500 rows.

`age`, `male`, `school_years`, `n_meds`, `insured_before`, `distance_km`, `household_size`, `smoker`, `sbp` and `bmi` were recorded at baseline, before `learned_status`. `learned_status` was chosen by the people and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the person's concern about sexual health, which was not recorded. `condoms_base` is the same outcome as `condoms`, measured once earlier; people learned their `learned_status` status before it was measured. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` comes from the follow-up survey. No person is less likely to take `learned_status` because of `voucher`. `learned_status` has the same effect on `condoms` for every person. `learned_status` affects `condoms` only through `knowledge`. Nothing unrecorded affects both `knowledge` and `condoms`.

`condoms_base` was measured after `learned_status` was known, and treated people had already responded. `voucher` changes `condoms` directly, whether or not the person takes `learned_status`. `voucher` affects `condoms` but not `condoms_base`, and it also drives `learned_status`: the outcome changed differently for treated and untreated people.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `n_meds` | regular medications |
| `insured_before` | insured in the year before (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `bmi` | body-mass index |
| `voucher` | received a cash voucher for collecting results (1 = yes) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up among the people who actually received it?
