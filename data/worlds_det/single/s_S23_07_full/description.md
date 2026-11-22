Municipal election returns on islands that received different numbers of refugee arrivals. The data contain 8,000 rows.

`pop_k`, `tourism` and `unemp` were recorded at enrolment. `closeness_turkey` measures how easy it was for the municipality to obtain a high `arrivals`; it varies continuously across municipalities. `arrivals` was chosen by the municipalities and the staff working with them, taking account of `pop_k` and `closeness_turkey`. `far_right_prev` is the same outcome as `far_right`, measured once earlier; it was measured before any `arrivals`.

The municipality's nationalist sentiment, which was not recorded, raises both `arrivals` and `far_right`. The dose was not randomized: `arrivals` was chosen by the people involved; it depends on `pop_k`, `closeness_turkey` and the municipality's nationalist sentiment, which was not recorded. The municipality's nationalist sentiment, which was not recorded, matters more for `far_right` than it did for `far_right_prev`, and municipalities where the municipality's nationalist sentiment is higher take higher doses: high-dose municipalities were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `tourism` | tourism-dependent (1 = yes) |
| `unemp` | unemployment rate, % |
| `closeness_turkey` | closeness to the sea border (higher = closer) |
| `arrivals` | refugee arrivals per capita, ×10 |
| `far_right_prev` | far-right vote share at the previous election |
| `far_right` | far-right vote share, % |

## Question

Comparing two points on the dose-response curve of the refugee arrivals per capita: what is the average far-right vote share if the refugee arrivals per capita were set to 4.50 for every municipality, minus the average if it were set to 1.50?
