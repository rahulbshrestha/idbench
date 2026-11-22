A school-based deworming programme in which treatment in one school could lower infection among pupils nearby. The data contain 6,000 rows.

There are 300 schools with 20 pupils each. `school_size` describes the school; `age` describes the pupil. `share_treated_others` is the share of the other members of the pupil's school who received `dewormed`. Each pupil received `dewormed` by lottery; the lottery odds were set school by school by the program.

An untreated pupil's `attendance` rises with the share of the other members of its school who are treated, so one pupil's treatment changes other pupils' outcomes. Coverage was not randomized across clusters: clusters with higher `school_size` treated more of their members, and `school_size` also raises `attendance`.

## Variables

| Column | Meaning |
|---|---|
| `school_id` | school |
| `school_size` | school enrolment index |
| `age` | age in years |
| `dewormed` | dewormed (1 = yes) |
| `share_treated_others` | share of other pupils in the school dewormed |
| `attendance` | school attendance, % |

## Question

For a pupil that does not itself get the treatment (deworming), what is the average change in school attendance if the share of the other members of its school receiving it rises from 0.2 to 0.7?
