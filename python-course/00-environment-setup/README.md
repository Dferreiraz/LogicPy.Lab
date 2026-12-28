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

## Visual Proof (Screenshots)

Screenshots generated from the real script output (source excerpt + terminal output) in [`docs/assets/python-course/00-environment-setup/`](../../docs/assets/python-course/00-environment-setup/).

| Script | Preview |
|---|---|
| `welcome_banner.py` | ![Environment checklist banner with separators and ok items output by welcome_banner.py](../../docs/assets/python-course/00-environment-setup/00-welcome-banner.png) |
| `version_python.py` | ![Python version details printed by version_python.py using sys.version and platform](../../docs/assets/python-course/00-environment-setup/00-version-python.png) |
| `find_python.py` | ![Interpreter path shown by find_python.py using sys.executable](../../docs/assets/python-course/00-environment-setup/00-find-python.png) |
