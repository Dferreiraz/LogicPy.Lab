# 00 - Environment Setup

First module: preparing the development environment and running the first Python scripts.

## What I learned

- Running a Python file from the terminal
- Writing comments with `#` and how the interpreter ignores them
- Displaying output with `print()`
- Clearing the terminal with `os.system('cls')`
- Importing modules with `import` (`os`, `sys`, `platform`)
- Finding the interpreter in use with `sys.executable`
- Checking the operating system with `platform.system()` and the Python version with `platform.python_version()` / `sys.version`
- Repeating strings with `*` to build separators and banners
- Controlling the output with the `sep` argument of `print()`

## Files

| File | Topic |
|---|---|
| `hello_ambient.py` | First `print()` calls confirming the environment works |
| `for_lines.py` | Several `print()` lines in sequence |
| `comment_code.py` | Comments vs executable code |
| `find_python.py` | Locating the interpreter with `sys.executable` |
| `version_python.py` | Python version from `sys.version` and `platform.python_version()` |
| `my_computer.py` | Operating system and Python version with `platform` |
| `welcome_banner.py` | Formatted banner with string repetition and `sep` |

## Known Issues

- Every file calls `os.system('cls')`, which only works on Windows. On Linux/macOS the command is `clear`, so these scripts will not clear the terminal there.
