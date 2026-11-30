# Notes - Exception Handling

## 1. try / except

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
```

- Code in `try` runs. If an exception happens, Python jumps to the matching `except`.
- Without a matching `except`, the program stops with a **traceback**.
- `except Exception as error:` gives the error object (`print(error)`).

| Exception | Typical cause |
|---|---|
| `ValueError` | `int("python")`, a value that has the wrong content |
| `TypeError` | `"Python" + 10`, wrong type |
| `ZeroDivisionError` | `10 / 0` |
| `IndexError` | `numbers[5]` on a 3-item list |
| `KeyError` | `user["experience"]` missing key |
| `FileNotFoundError` | opening a missing file |
| `PermissionError` | not allowed to read or write |
| `json.JSONDecodeError` | invalid JSON |
| `ConnectionError` | network problem |

- Catch **specific** exceptions. `except Exception` hides bugs. Never use a bare `except:`.
- Keep the `try` block small: only the line that can fail.

## 2. Several Exceptions

```python
try:
    value = int("AI")
    result = 100 / value
except ValueError:
    print("Invalid number conversion")
except ZeroDivisionError:
    print("Cannot divide by zero")
```

- One `except` block for several types: `except (ValueError, ZeroDivisionError) as error:`.
- Python uses the **first** matching block, so put specific exceptions before general ones.
- Hierarchy (simplified):

```
BaseException
└── Exception
    ├── ArithmeticError  → ZeroDivisionError
    ├── LookupError      → IndexError, KeyError
    ├── OSError          → FileNotFoundError, PermissionError
    ├── ValueError       → json.JSONDecodeError
    └── TypeError
```

- `except OSError` also catches `FileNotFoundError` and `PermissionError`.
- Batch processing: handle the error **inside** the loop so one bad item does not stop the rest (`for file_name in files: try: ... except FileNotFoundError: ...`).

## 3. else and finally

```python
try:
    number = 10 / 2
except ZeroDivisionError:
    print("Division failed")
else:
    print("Success:", number)     # only if NO exception happened
finally:
    print("Always runs")          # always, error or not
```

| Block | Runs when |
|---|---|
| `try` | always first |
| `except` | an exception matched |
| `else` | the `try` block finished **without** an exception |
| `finally` | always, even with `return`, `break` or an unhandled exception |

- Use `finally` for cleanup: close files, release connections, print "completed".
- `with open(...)` does the cleanup for files and is usually better than `finally`.
- **Bug to avoid:**

```python
try:
    file = open("data.txt", "w")       # if this fails, `file` does not exist
    file.write("x")
except Exception as error:
    print(error)
finally:
    file.close()                       # UnboundLocalError
```

Fix: use `with open(...) as file:`, or open before the `try`.

- Database and API patterns: connect → `try` run query → `except` handle → `else` commit message → `finally` close connection.

## 4. raise

```python
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
```

- `raise` creates an exception on purpose, for **invalid input** or **broken business rules** (marks between 0 and 100, empty username, wrong email).
- Raise the **most specific** type: `ValueError` for bad values, `FileNotFoundError` for missing files, a custom class for business errors. Avoid `raise Exception(...)`.
- Validate early, and let the **caller** decide how to handle the error.
- A bare `raise` inside `except` re-raises the same error (after logging, for example).
- `raise NewError("...") from error` keeps the original error as the cause.
- Do not use `assert` for input validation (phase 13). Use `raise`.

## 5. Custom Exceptions

```python
class InsufficientBalanceError(Exception):
    pass

raise InsufficientBalanceError("Insufficient account balance")
```

- A custom exception is a class that inherits from `Exception`.
- Names should end with `Error` and describe the problem (`InvalidAgeError`, `AuthenticationError`, `InvalidDocumentError`).
- Good practice: a base class for your application.

```python
class AppError(Exception):
    """Base class for all errors of this application."""

class InsufficientBalanceError(AppError):
    def __init__(self, balance, amount):
        super().__init__(f"Balance {balance} is less than {amount}")
        self.balance = balance
        self.amount = amount
```

`except AppError` then catches all of them. Extra attributes let the caller react to the error.

## 6. Logging

```python
import logging

logging.basicConfig(
    filename="application.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
```

| Level | Value | Use |
|---|---|---|
| DEBUG | 10 | details for developers |
| INFO | 20 | normal events |
| WARNING | 30 | something unexpected (default level) |
| ERROR | 40 | an operation failed |
| CRITICAL | 50 | the program may not continue |

- `logging.exception("message")` inside `except` logs the message **and the traceback**. `logging.error(error)` logs only the text.
- Use `logging.info("Value: %s", value)`, not f-strings, in log calls.
- `basicConfig` only works the first time. Call it once at the program's entry point (for example in `main()`), not at import time.
- `logging.getLogger("AI_System")` gives a named logger. A named logger sends records to the root logger's handlers.
- Logging writes to files and keeps history. `print` is only for the screen.

## 7. Real-World Patterns (file 07)

| Pattern | Idea |
|---|---|
| Bank transaction | `raise InsufficientBalanceError`, log it, tell the user |
| File processing | handle `FileNotFoundError` and `PermissionError` separately |
| User registration | validate name and email, raise `InvalidUserError` |
| API response | `raise ConnectionError(response["message"])` for error status |
| JSON | `json.loads` inside `try / except json.JSONDecodeError` |
| AI pipeline | log each step, raise `DocumentProcessingError` for empty content |
| Retry | loop up to N attempts, catch `ConnectionError`, log a warning, try again |

A better retry loop:

```python
for attempt in range(1, attempts + 1):
    try:
        return call_api()
    except ConnectionError as error:
        logging.warning("Attempt %s failed: %s", attempt, error)
        if attempt == attempts:
            raise                              # give up and tell the caller
        time.sleep(2 ** attempt)               # wait longer each time
```

## 8. EAFP vs LBYL

- **LBYL** ("look before you leap"): `if file.exists(): open(file)`. The file can disappear between the two lines.
- **EAFP** ("easier to ask forgiveness"): `try: open(file) except FileNotFoundError: ...`. This is the Pythonic way for files, keys and conversions.

## 9. Common Mistakes

| Mistake | Problem |
|---|---|
| `except:` or `except Exception:` everywhere | hides real bugs |
| `raise Exception("...")` | the caller cannot catch it specifically |
| `finally: file.close()` when `open` can fail | `UnboundLocalError` |
| big `try` blocks | you do not know which line failed |
| `pass` in `except` | the error disappears silently |
| `logging.error(error)` without traceback | you cannot find where it happened |
| `logging.basicConfig` at import time | surprises for code that imports your module |
| catching an error and returning `None` without a message | callers fail later and nobody knows why |

## Quick Revision

- `try` → `except` (error) → `else` (no error) → `finally` (always).
- Catch specific exceptions, order them specific-first, keep `try` small.
- `raise` for invalid input and business rules, with the most specific type.
- Custom exception = class that inherits `Exception`. Use a base class.
- `logging.exception` logs the traceback. Configure logging once.
- Prefer `with` for resources. Retry with backoff and re-raise at the end.