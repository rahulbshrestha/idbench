State-year turnout in presidential elections as some states adopted Election Day registration. The data contain 2,400 rows.

The data follow 300 states over 8 elections. Some states adopted `edr` in election 4, some in election 6, and the rest never did; once adopted, `edr` stayed in place.

What sets the treated states apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Something else changed for every state at the date treatment began. Treatment was not assigned at random; the treated states were chosen.

## Variables

| Column | Meaning |
|---|---|
| `state` | state |
| `election` | election |
| `edr` | Election Day registration in place (1 = yes) |
| `turnout` | turnout, % |

## Question

What is the average effect of Election Day registration on turnout over the state-elections in which it was in place?
