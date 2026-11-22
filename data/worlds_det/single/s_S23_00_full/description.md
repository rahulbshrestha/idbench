A residential job-training programme in which trainees stayed for different lengths of time. The data contain 8,000 rows.

`age`, `female` and `school_years` were recorded at enrolment. `closeness_centre` measures how easy it was for the trainee to obtain a high `weeks`; it varies continuously across trainees. `weeks` was chosen by the trainees and the staff working with them, taking account of `age` and `closeness_centre`. `earn_before` is the same outcome as `earnings`, measured once earlier; doses were already known when it was measured.

`earn_before` was measured after doses were known, and trainees had already responded. The dose was not randomized: `weeks` was chosen by the people involved; it depends on `age`, `closeness_centre` and the trainee's motivation, which was not recorded. The trainee's motivation, which was not recorded, raises both `weeks` and `earnings`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `closeness_centre` | closeness to the training centre (higher = closer) |
| `weeks` | weeks of instruction, tens |
| `earn_before` | weekly earnings before |
| `earnings` | weekly earnings, $ |

## Question

Comparing two points on the dose-response curve of the weeks of instruction: what is the average weekly earnings if the weeks of instruction were set to 4.5 for every trainee, minus the average if it were set to 1.5?
