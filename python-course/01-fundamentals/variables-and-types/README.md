# 01 - Variables and Types

Creating variables, checking their types and reading user input.

## What I learned

- Assigning values with `=`
- Reassigning and updating with `x += 1`
- The main types: `str`, `int`, `float` and `bool`
- Checking a type with `type()`
- Text interpolation with f-strings
- `input()` always returns `str`, so conversion with `int()` and `float()` is needed

## Files

| File | Topic |
|---|---|
| `save_value.py` | Variables of different types and `type()` |
| `changing_the_value.py` | Reassignment and `+=` |
| `user_input.py` | Reading values with `input()` |
| `type_conversion.py` | Converting input to `float` |
| `use_variables_together.py` | String concatenation vs multiplication |

## Known Issues

- `use_variables_together.py` multiplies two strings (`largura * altura`, where both are `"10"` and `"3"`), which raises `TypeError`. String repetition needs a string and an integer, e.g. `"10" * 3`.
