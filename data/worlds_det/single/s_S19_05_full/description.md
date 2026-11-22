A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 12,000 rows.

`age`, `male`, `school_years`, `smoker` and `household_size` were recorded at baseline, before `learned_status`. `closeness_vct` measures how close the person lived to the results centre; it varies continuously across people. It is unrelated to the person's unrecorded characteristics. `learned_status` was chosen by the people and the staff working with them; the choice took account of `age`, `male`, `smoker` and `closeness_vct`. The choice also depended on the person's concern about sexual health, which was not recorded. `knowledge` also depended on the person's attitude to risk, which was not recorded and which also shapes `condoms`. `condoms_base` is the same outcome as `condoms`, measured once earlier; people learned their `learned_status` status before it was measured. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` was recorded at the follow-up, at the same time as `condoms`. Apart from its effect on `learned_status`, `closeness_vct` has no effect on `condoms`. No person is less likely to take `learned_status` because of `closeness_vct`. Without `learned_status`, the change from `condoms_base` to `condoms` would on average have been the same for people that took `learned_status` as for comparable people that did not.

`learned_status` changes `condoms` through routes other than `knowledge`, including through `counselling_min`. The effect differs across people (it varies with `male` and the person's concern about sexual health), so the complier effect is not the population effect. `condoms_base` was measured after `learned_status` was known, and treated people had already responded. The effect differs between the kinds of people that take `learned_status` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `closeness_vct` | closeness to the results centre (higher = closer) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up across all people?
