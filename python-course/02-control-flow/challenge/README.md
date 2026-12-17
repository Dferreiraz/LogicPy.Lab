# 02 - Challenge

Practical challenge: calculate a school monthly fee with an early-payment discount.

## What I learned

- Validating several inputs at once with `match` on a tuple of conditions
- Looking values up in a dictionary
- Discount tiers by payment day (15%, 10%, 3.89%, none)
- Formatting currency with f-strings (`:.2f`)
- Comparing my solution with the teacher's version

## Files

| File | Topic |
|---|---|
| `conditional_python_challenge.py` | My version: `match` on `(level_is_valid, day_is_valid)` + dictionary |
| `conditional_python_challenge_version_teacher.py` | Teacher's version: `match` on level with nested `if/elif` per fee |

## Known Issues

- In `conditional_python_challenge.py`, when the level or the day is invalid the `match` only prints a message and execution continues; `valor` is then used without being assigned → `NameError`.
- The discount for days 6–10 is `0.0389` (3.89%) in my version but `0.389` (38.9%) in the teacher's version, so the two files give different results.
- The teacher's version repeats the same `if/elif` block for every level instead of using a data structure.
