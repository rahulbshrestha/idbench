An online platform experiment that encouraged some users to adopt a feature and tracked their friends. The data contain 6,000 rows.

There are 300 friend groups with 20 users each. `group_idx` describes the friend group; `tenure` describes the user. `share_friends_adopted` is the share of the other members of the user's friend group who received `adopted`. Each user received `adopted` by lottery; the lottery odds were set friend group by friend group by the program.

An untreated user's `activity` rises with the share of the other members of its friend group who are treated, so one user's treatment changes other users' outcomes. Coverage was not randomized across clusters: clusters with higher `group_idx` treated more of their members, and `group_idx` also raises `activity`.

## Variables

| Column | Meaning |
|---|---|
| `friend group_id` | friend group |
| `group_idx` | group activity index |
| `tenure` | months on the platform |
| `adopted` | adopted the feature (1 = yes) |
| `share_friends_adopted` | share of friends who adopted |
| `activity` | weekly activity score |

## Question

For a user that does not itself get the treatment (adopting the feature), what is the average change in weekly activity score if the share of the other members of its friend group receiving it rises from 0.2 to 0.7?
