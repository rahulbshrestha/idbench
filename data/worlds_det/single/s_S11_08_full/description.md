Village social networks surveyed before a microfinance institution entered the villages. The data contain 6,000 rows.

There are 300 villages with 20 households each. `village_idx` describes the village; `hh_size` describes the household. `share_informed_neighbours` is the share of the other members of the household's village who received `informed`. Each household received `informed` by lottery; the lottery odds were set village by village by the program.

An untreated household's `participation` rises with the share of the other members of its village who are treated, so one household's treatment changes other households' outcomes. Coverage was not randomized across clusters: clusters with higher `village_idx` treated more of their members, and `village_idx` also raises `participation`.

## Variables

| Column | Meaning |
|---|---|
| `village_id` | village |
| `village_idx` | village size index |
| `hh_size` | household members |
| `informed` | household leader informed (1 = yes) |
| `share_informed_neighbours` | share of network neighbours informed |
| `participation` | participation score |

## Question

For a household that does not itself get the treatment (being informed about the microfinance programme), what is the average change in participation score if the share of the other members of its village receiving it rises from 0.2 to 0.7?
