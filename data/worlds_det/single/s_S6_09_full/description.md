Unconditional cash transfers randomized across villages, with varying shares of households treated. The data contain 6,000 rows.

There are 300 villages with 20 households each. `village_idx` describes the village; `hh_size` describes the household. `share_transfer_others` is the share of the other members of the household's village who received `transfer`. Each village was assigned by lottery a coverage level (`coverage`) of 0.2 or 0.7; within the village, each household received `transfer` by lottery with that probability.

An untreated household's `consumption` rises with the share of the other members of its village who are treated, so one household's treatment changes other households' outcomes.

## Variables

| Column | Meaning |
|---|---|
| `village_id` | village |
| `village_idx` | village wealth index |
| `coverage` | assigned share of households given transfers |
| `hh_size` | household members |
| `transfer` | received the transfer (1 = yes) |
| `share_transfer_others` | share of other households given transfers |
| `consumption` | monthly consumption, $ |

## Question

For a household that does not itself get the treatment (receiving the cash transfer), what is the average change in monthly consumption if the share of the other members of its village receiving it rises from 0.2 to 0.7?
