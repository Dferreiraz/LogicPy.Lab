# 04 - Scope

Where variables live: local and global scope, the `global` keyword and why returning is better.

## What I learned

- A variable created inside a function is local and only exists there
- Local variables do not leak out of the function (`NameError` outside)
- Parameters are local too
- A local variable can shadow a global with the same name
- Functions can read global variables
- Assigning inside a function creates a new local - the global stays unchanged
- The `global` keyword to actually change a global
- Preferring `return` over mutating globals
- Constants as globals and pure functions working with locals

## Files

| File | Topic |
|---|---|
| `local_variable.py` | A local variable and its scope |
| `local_does_not_leak.py` | Using a local outside the function raises `NameError` |
| `global_variable.py` | Reading a global constant |
| `same_name.py` | Local with the same name as a global |
| `parameter_and_local.py` | Parameters are locals |
| `read_global.py` | Different functions reading the same global |
| `try_change_global.py` | Assignment creates a local; the global is unchanged |
| `global_word.py` | Changing a global with `global` |
| `best_return.py` | Returning a new value instead of mutating |
| `scope_in_practice.py` | Global constant + functions working with locals |

## Known Issues

- `same_name.py` prints `Dentro: 99`, but the inline comment next to the `print` says `# 1` - the comment is stale.
- In the module's `calculator_with_function.py` (parent folder), `dividir(a, b)` checks `a == 0` (the dividend) instead of `b == 0` (the divisor): dividing 0 by a non-zero number is valid, while dividing by zero is the real error (it is also checked, in the `elif`).
