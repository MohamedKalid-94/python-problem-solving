# Phase 5 - File Handling

## Overview

Programs need to store and load data. This phase covers reading and writing text files, appending (logs and history), CSV, JSON, context managers (`with`), `pathlib`, and six real-world file problems (log analyzer, CSV → JSON pipeline, document pipeline, configuration manager, duplicate file detector, RAG document loader).

## What You Will Learn

- File modes: `r`, `w`, `a`, `x`
- Reading a whole file, line by line, and counting / searching / replacing text
- Appending for logs, activity history and transactions
- Reading and writing CSV with `csv.reader`, `csv.writer`, `DictReader`, `DictWriter`
- Reading and writing JSON with `json.dump`, `json.load`, `json.dumps`, `json.loads`
- Context managers: `with open(...)`, custom `__enter__` / `__exit__`, a timer
- `pathlib`: paths, folders, read / write, rename, move, delete, search
- Building small pipelines with files

## Folder Structure

```
phase_05_file_handling/
├── 01_read_write_operations_complete.py
├── 02_append_file_operations_complete.py
├── 03_csv_processing_complete.py
├── 04_json_processing_complete.py
├── 05_context_manager_complete.py
├── 06_pathlib_file_operations_complete.py
├── 07_file_handling_real_world_problems.py
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## What Is In Each File

| File | Examples |
|---|---|
| 01 Read / write | write `sample.txt`, read all, read line by line, word frequency with `Counter`, search, replace (`updated_sample.txt`), copy (`backup.txt`), log analyzer, document chunks, file info |
| 02 Append | initial file, append users, read back, application logger with timestamps, activity history, transactions, error log counter, metadata, `touch()` before append |
| 03 CSV | `csv.writer`, `csv.reader`, `DictReader`, `DictWriter`, salary analysis, role `Counter`, filter to `developers.csv`, remove duplicates, data cleaning, AI dataset |
| 04 JSON | `json.dump` / `load`, update JSON, `dumps` / `loads`, nested JSON, API response, `config.json`, RAG metadata, validation |
| 05 Context manager | manual `open` / `close`, `with`, exception-safe `with`, `FileLogger`, `Timer`, `Transaction`, AI request logger |
| 06 Pathlib | `Path` parts, `mkdir`, `write_text`, `read_text`, `exists`, `stat`, `rename`, `shutil.copy` / `move`, `glob`, `rglob`, `unlink`, project scanner, document folder |
| 07 Real world | log analyzer, CSV → JSON, document pipeline, config manager, duplicate detector (MD5), RAG loader |

## Expected Results of Some Examples

| Example | Output |
|---|---|
| word frequency of the 3-line `sample.txt` | `Counter({'python': 3, 'is': 3, ...})` |
| log analyzer in file 01 (5 log lines) | `{'ERROR': 2, 'INFO': 2, 'WARNING': 1}` |
| employee salary analysis (90000, 50000, 80000, 100000) | average `80000.0`, highest paid `David` |
| role counter | `Counter({'Developer': 2, 'Tester': 1, 'Manager': 1})` |
| duplicate detector | `Duplicate: file2.txt file1.txt` (order of files may vary) |

## How to Run

```
cd code/phase_05_file_handling
python 03_csv_processing_complete.py
```

Run them from the phase folder: the files are created in the current folder.

## Things to Know About These Files

- **File 07 crashes in `log_analyzer`:** the log text starts with a newline, so the file's first line is blank and `line.split()[0]` raises `IndexError`. Skip blank lines (`if not line.strip(): continue`) or write `log_content.strip()`.
- **The examples create about 30 files and folders** in the current folder (`sample.txt`, `employees.csv`, `user.json`, `application.log`, `documents/`, `backup/`, ...). Add them to `.gitignore` or run from a temporary folder.
- **File 02 appends every time you run it.** `users.txt`, `application.log`, `error.log`, `transactions.txt` and `metadata.txt` grow with each run, and the "Total Errors" count in `error.log` is **cumulative** across runs.
- **No `encoding`:** `open("file.txt", "w")` uses the platform's default encoding (cp1252 on many Windows setups). Use `encoding="utf-8"`.
- **File 01 search and replace** work on substrings: replacing `Python` also changes `Pythonic`, and `"AI" in text` matches `TRAINING`.
- **CSV values are always strings:** convert with `int(row["salary"])`. `employee_salary_analysis` divides by the employee count and would raise `ZeroDivisionError` for an empty file.
- **The email check `"@gmail.com" in email`** accepts only Gmail and also matches `x@gmail.com.evil`. Real validation is more careful.
- **`project_scanner` and `recursive_file_search`** scan the current folder tree. Run from a big folder (or the repo root with a venv) and they are slow.
- **Duplicate detector** reads each whole file into memory (`read_bytes()`) and uses MD5, which is fine for finding duplicates but not for security. Hash big files in chunks.
- `Timer` in file 05 uses `time.time()`. `time.perf_counter()` is the right clock for measuring durations.

## Skills After This Phase

- Read, write and append text files safely
- Process CSV and JSON data
- Use `with` and write your own context manager
- Work with paths, folders and files using `pathlib`
- Build small data and document pipelines