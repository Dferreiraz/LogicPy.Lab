# 02 - Conditionals

Decision-making with `if`, `else` and `elif`.

## What I learned

- A simple `if` that may or may not run
- `if/else` for two branches
- `elif` chains for multiple ranges (age groups, grades)
- Compound conditions with `and` and membership `in ("s", "S")`
- Comparing two numbers
- Using `input()` with `int()`/`float()` inside a decision

## Files

| File | Topic |
|---|---|
| `if_simple.py` | Simple `if` (age of majority) |
| `if_else.py` | `if/else` with the same example |
| `greater_than_two.py` | Which of two numbers is greater |
| `grade_classification.py` | `elif` chain: approved / recovery / failed |
| `age_group.py` | `elif` chain: child, teen, adult, elderly |
| `compound_condition.py` | `and` + `in` for age and driver's license |
| `simple_login.py` | Password check |
| `calculation_type_if.py` | Calculator with `if/elif` per operation |

## Known Issues

- `calculation_type_if.py` prints `resultado` after the `if/elif` chain even when the operation is invalid, but `resultado` is only assigned in valid branches → `NameError` for an unknown operator.
