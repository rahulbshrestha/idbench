Households on either side of a boundary between two electric utilities with different price schedules. The data contain 8,000 rows.

`hh_size`, `owner` and `sqft_k` were recorded at enrolment. `schedule_gap` measures how easy it was for the household to obtain a high `price`; it varies continuously across households. `price` was chosen by the households and the staff working with them, taking account of `hh_size` and `schedule_gap`. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before any `price`.

The dose was not randomized: `price` was chosen by the people involved; it depends on `hh_size`, `schedule_gap` and the household's energy needs, which was not recorded. The household's energy needs, which was not recorded, raises both `price` and `kwh`. The household's energy needs, which was not recorded, matters more for `kwh` than it did for `kwh_prev`, and households where the household's energy needs is higher take higher doses: high-dose households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `schedule_gap` | price-schedule gap at the household's location |
| `price` | marginal price, cents/kWh |
| `kwh_prev` | monthly kWh the year before |
| `kwh` | monthly kWh |

## Question

Comparing two points on the dose-response curve of the marginal price: what is the average monthly kWh if the marginal price were set to 23.0 for every household, minus the average if it were set to 17.0?
