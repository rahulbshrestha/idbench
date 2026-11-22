A survey of island residents with different levels of exposure to refugee arrivals. The data contain 8,000 rows.

`age`, `female` and `school_years` were recorded at enrolment. `closeness_border` measures how easy it was for the resident to obtain a high `exposure`; it varies continuously across residents. `exposure` was chosen by the residents and the staff working with them, taking account of `age` and `closeness_border`. `hostility_prev` is the same outcome as `hostility`, measured once earlier; it was measured before any `exposure`.

The dose was not randomized: `exposure` was chosen by the people involved; it depends on `age`, `closeness_border` and the resident's prior attitudes, which was not recorded. The resident's prior attitudes, which was not recorded, matters more for `hostility` than it did for `hostility_prev`, and residents where the resident's prior attitudes is higher take higher doses: high-dose residents were on a steeper path anyway. The resident's prior attitudes, which was not recorded, raises both `exposure` and `hostility`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `closeness_border` | closeness to the sea border (higher = closer) |
| `exposure` | refugee arrivals per capita on the island, ×10 |
| `hostility_prev` | hostility score in the earlier survey |
| `hostility` | hostility to refugees, 0–10 |

## Question

Comparing two points on the dose-response curve of the refugee arrivals per capita on the island: what is the average hostility to refugees if the refugee arrivals per capita on the island were set to 4.50 for every resident, minus the average if it were set to 1.50?
