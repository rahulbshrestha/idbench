Rural households offered improved cookstoves, with repeated health measurements. The data contain 6,000 rows.

`hh_size`, `female_cook`, `income`, `owner`, `income_k` and `home_age` were recorded at baseline, before `uses`. `uses` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_cook`, `owner` and `income_k`. Nothing else entered the choice. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` was recorded at the follow-up, at the same time as `symptoms`. Nothing unrecorded affects both `co` and `symptoms`.

`co` was not assigned at random; it follows from `uses`, `hh_size`, `cook_hours` and unrecorded factors. Treatment was not randomized: `uses` was chosen by the people involved; it depends on `hh_size`, `female_cook`, `owner` and `income_k`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `owner` | owns the home (1 = yes) |
| `income_k` | household income, $1000s |
| `home_age` | age of the home, years |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

If exhaled carbon monoxide were held at 20.8 for everyone, what would be the average effect of regular use of the improved stove on respiratory symptom score?
