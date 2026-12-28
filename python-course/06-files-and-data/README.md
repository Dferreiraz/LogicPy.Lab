# 06 - Files and Data

Aula 11 - Part 2: File manipulation with open(), read, write, and append.

## What I learned

- Opening files with `open()` and ensuring closure with `with`
- Modes: `"r"` (read), `"w"` (create/overwrite), `"a"` (append)
- `encoding="utf-8"` for reading and writing
- Reading all content with `read()` and iterating line by line with `for`
- `strip()` to remove line breaks
- Handling `FileNotFoundError` gracefully
- Converting text lines to numbers
- Persisting menu data to a file (agenda)

## Files

| File | Topic |
|---|---|
| `write_file.py` | Writing with `"w"` and `with` |
| `read_file.py` | Full read with `"r"` |
| `read_lines.py` | Line-by-line iteration with `strip()` |
| `safe_file.py` | Opening non-existent file without crashing |
| `save_name.py` | Persisting user input |
| `save_multiple_grades.py` | Writing multiple grades, one per line |
| `file_average.py` | Reading, converting, and calculating average |
| `diary.py` | Mode `"a"` to append without overwriting |
| `file_agenda.py` | Menu, functions, and contact persistence |

## Visual Proof (Screenshots)

Screenshots generated from the real script output (source excerpt + terminal output) in [`docs/assets/python-course/06-files-and-data/`](../../docs/assets/python-course/06-files-and-data/).

| Script | Preview |
|---|---|
| `save_multiple_grades.py` | ![Saving three grades to notas.txt one per line](../../docs/assets/python-course/06-files-and-data/06-save-multiple-grades.png) |
| `file_average.py` | ![Reading grades from notas.txt and computing the average of three grades](../../docs/assets/python-course/06-files-and-data/06-file-average.png) |
| `file_agenda.py` | ![Menu that adds two contacts and lists them from agenda.txt](../../docs/assets/python-course/06-files-and-data/06-file-agenda.png) |
