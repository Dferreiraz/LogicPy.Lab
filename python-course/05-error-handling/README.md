# 05 - Error Handling

Aula 11 - Part 1: Exception handling with try/except/else/finally.

## What I learned

- What happens when an error is not handled
- `try` / `except` and the difference between generic and specific capture
- `ValueError`, `ZeroDivisionError`, and `FileNotFoundError`
- `else` and `finally` blocks
- Input validation with loops until a valid value is entered
- `raise` to intentionally throw an error
- Capturing multiple errors in the same block

## Files

| File | Topic |
|---|---|
| `break_error.py` | Unhandled error crashes the program |
| `try_except.py` | First try/except: program doesn't crash |
| `division_by_zero.py` | Specific ZeroDivisionError handling |
| `error_type.py` | Specific ValueError handling |
| `else_finally.py` | `else` runs on success; `finally` always runs |
| `validate_with_loop.py` | Repeat input until valid |
| `safe_calculator.py` | Two excepts in one block |
| `valid_age.py` | Age validation with loop |
| `custom_error.py` | `raise` with custom error + `except ... as e` |

## Visual Proof (Screenshots)

Screenshots generated from the real script output (source excerpt + terminal output) in [`docs/assets/python-course/05-error-handling/`](../../docs/assets/python-course/05-error-handling/).

| Script | Preview |
|---|---|
| `safe_calculator.py` | ![Protected division capturing ZeroDivisionError when dividing 45 by 0](../../docs/assets/python-course/05-error-handling/05-safe-calculator.png) |
| `valid_age.py` | ![Loop validation rejecting the word dezoito and accepting age 21](../../docs/assets/python-course/05-error-handling/05-valid-age.png) |
| `custom_error.py` | ![Custom ValueError raised for negative age and captured with except as e](../../docs/assets/python-course/05-error-handling/05-custom-error.png) |
