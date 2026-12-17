# 02 - Loops

Repeating code with `for` and `while`.

## What I learned

- `for` with `range(stop)`, `range(start, stop)` and `range(start, stop, step)`
- Counting down with a negative step (`range(5, 0, -1)`)
- Counters and accumulators
- `while` with a condition and an incrementing counter
- `while True` with `break` for menus and repeated input
- Reading user input inside a loop
- `time.sleep()` to control the pace

## Files

| File | Topic |
|---|---|
| `for_basic.py` | Basic `for` with `range(5)` |
| `for_with_interval.py` | Ranges with start/stop and step |
| `countdown_for.py` | Countdown with a negative step |
| `even_number_count_for.py` | Even numbers with step 2 + counter |
| `for_accumulator.py` | Summing numbers with an accumulator |
| `while_basic.py` | `while` with a counter |
| `mathematical_while.py` | Accumulating the counter values |
| `user_mathematical_while.py` | Summing 10 numbers typed by the user |
| `multiplication_table_while.py` | Multiplication table with `while` |
| `while_option.py` | Menu with `while True` + `break` |
| `while_boolean.py` | Continuing a registration based on the answer |

## Known Issues

- `while_boolean.py` only accepts a lowercase `s` (there is no `.lower()`), unlike `while_option.py`, so typing `S` ends the loop. Its first prompt also asks about starting a registration, while the loop only asks whether to continue.
