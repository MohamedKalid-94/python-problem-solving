# Phase 6 - Exception Handling

## Overview

Errors happen: wrong input, missing files, bad API responses, empty data. Exception handling lets your program **catch** errors, give clear messages, clean up resources and keep running. This phase covers `try / except`, multiple exceptions, `else` and `finally`, the `raise` keyword, custom exceptions, logging, and real-world error handling (bank, files, registration, API, JSON, AI pipeline, retries).

## What You Will Learn

- `try / except` and the common built-in exceptions
- Handling several exceptions, exception order and the hierarchy
- `else` (no error happened) and `finally` (always runs)
- `raise`: validating input and business rules
- Custom exception classes
- Logging with levels, files and tracebacks
- Real-world patterns: validation, API errors, batch processing, retry

## Folder Structure

```
phase_06_exception_handling/
├── 01_try_except_basics_complete.py
├── 02_multiple_exceptions_complete.py
├── 03_else_finally_complete.py
├── 04_raise_keyword_complete.py
├── 05_custom_exceptions_complete.py
├── 06_logging_basics_complete.py
├── 07_exception_handling_real_world_problems_complete.py
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## What Is In Each File

| File | Examples |
|---|---|
| 01 Basics | `Exception`, `ZeroDivisionError`, `ValueError` (`int("python")`), validation, `FileNotFoundError`, safe calculator, safe file writer (`PermissionError`), payment |
| 02 Multiple | several `except` blocks, `(ValueError, ZeroDivisionError)`, file + JSON (`JSONDecodeError`), `IndexError`, `KeyError`, `TypeError`, API response, batch files, data conversion |
| 03 Else / finally | `else` with and without error, `finally` closing a file, safe file operation, login, database pattern, API request |
| 04 Raise | `raise ValueError` for age, password, marks, salary, missing file, API request, bank transaction, empty AI document |
| 05 Custom | `InvalidAgeError`, `InsufficientBalanceError`, `AuthenticationError`, `InvalidDocumentError` |
| 06 Logging | levels (DEBUG to CRITICAL), `basicConfig` to a file, `logging.exception`, file / API / AI pipeline logging, custom logger |
| 07 Real world | bank, files, user registration, API, JSON, AI document pipeline, retry mechanism |

## Expected Results of Some Examples

| Example | Output |
|---|---|
| `10 / 2` in try / except / else | `Calculation successful: 5.0` |
| `10 / 0` | `Cannot divide by zero` |
| `int("python")` | `Invalid number format` |
| safe calculator `(10, 2)`, `(20, 0)`, `(30, 5)` | `10 / 2 = 5.0`, `Cannot divide 20 by zero`, `30 / 5 = 6.0` |
| safe data conversion of `["100", "Python", "200"]` | `Python cannot convert`, `Valid Data: [100, 200]` |
| retry mechanism (succeeds on attempt 3) | `Retrying...` twice, then `API Connected` |

## How to Run

```
cd code/phase_06_exception_handling
python 03_else_finally_complete.py
```

Files 06 and 07 write `application.log` and `system_errors.log` in the current folder. Other examples create `data.txt`, `example.txt`, `output.txt` and `empty_document.txt`.

## Things to Know About These Files

- **`finally_execution` (file 03) has a bug:** `file = open(...)` is **inside** the `try`. If `open` fails, `file` never exists and `finally: file.close()` raises `UnboundLocalError`, hiding the real error. Open the file before the `try`, or use `with`.
- **Too broad:** `except Exception` and `raise Exception("...")` appear in several files (basics, `salary_validation`, `bank_transaction`). Catch and raise **specific** types so you do not hide bugs.
- **Custom exceptions** inherit directly from `Exception` and carry only a message. Real projects use a base class (`class AppError(Exception)`) so one `except AppError` catches all of them.
- **Logging configured at import time:** `logging.basicConfig(...)` at the top of files 06 and 07 runs when the file is imported, and `basicConfig` only works the first time. Configure logging once in `main()` or at the application entry point.
- **Traceback lost:** `logging.error(error)` logs only the message. `logging.exception(...)` (inside `except`) also logs the traceback.
- **f-strings in logging calls** (`logging.error(f"API failed: {error}")`) always build the string. `logging.error("API failed: %s", error)` builds it only if the level is enabled.
- **`custom_logger`** creates a logger but no handler of its own. It works because the root logger from `basicConfig` has a file handler.
- **Retry example** has no waiting time between attempts and raises no final error if every attempt fails. Real retry loops use `time.sleep` with backoff and re-raise at the end.
- `user_input_validation` uses a fixed string (`"25"`), not `input()`.

## Skills After This Phase

- Catch the right exception and show a useful message
- Use `else` and `finally` correctly
- Validate data with `raise` and write custom exceptions
- Log errors with levels and tracebacks
- Build safer file, API and data-processing code