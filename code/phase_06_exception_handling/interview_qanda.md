# Interview Questions & Answers - Exception Handling

## Beginner

### 1. What is an exception?
An error that happens while the program runs, such as dividing by zero or opening a missing file. If it is not handled, the program stops with a traceback.

### 2. How do you handle an exception?
With `try / except`: put the risky code in `try` and the handling in `except`.

### 3. What are some common built-in exceptions?
`ValueError`, `TypeError`, `ZeroDivisionError`, `IndexError`, `KeyError`, `FileNotFoundError`, `PermissionError`, `ConnectionError`.

### 4. What does `else` do in a try statement?
It runs only when the `try` block finished **without** an exception.

### 5. What does `finally` do?
It always runs, whether an exception happened or not, so it is used for cleanup such as closing files or connections.

### 6. What does `raise` do?
It creates (throws) an exception on purpose, for example `raise ValueError("Age cannot be negative")`.

### 7. How do you handle several exceptions?
Use several `except` blocks, or one block with a tuple: `except (ValueError, ZeroDivisionError) as error:`.

## Intermediate

### 8. Why is a bare `except:` or `except Exception:` a bad habit?
It catches everything, including bugs you did not expect (and with a bare `except:` even `KeyboardInterrupt`), so real problems stay hidden. Catch the specific exceptions you can handle.

### 9. Does the order of `except` blocks matter?
Yes. Python uses the first matching block, so put specific exceptions before general ones. `except Exception` before `except ValueError` makes the second block unreachable.

### 10. What is the exception hierarchy?
Exceptions form a tree. `ZeroDivisionError` is an `ArithmeticError`, `KeyError` and `IndexError` are `LookupError`, `FileNotFoundError` and `PermissionError` are `OSError`, `JSONDecodeError` is a `ValueError`. Catching a parent catches its children.

### 11. How do you create a custom exception?
Create a class that inherits from `Exception`: `class InsufficientBalanceError(Exception): pass`. Raise it with a message.

### 12. Why create custom exceptions?
They describe business errors clearly, let callers catch exactly that problem, and can carry extra data. A shared base class (`AppError`) lets you catch all your errors at once.

### 13. When do you use `raise`?
To reject invalid input or broken business rules: empty username, marks outside 0-100, insufficient balance, empty document. Use the most specific exception type.

### 14. What is the difference between `raise` and `assert` for validation?
`assert` is for checks on your own code and is removed when Python runs with `-O`. Input from users, files or networks must be validated with `raise`.

### 15. What are the logging levels?
DEBUG (10), INFO (20), WARNING (30, the default level), ERROR (40), CRITICAL (50).

### 16. What is the difference between `logging.error(error)` and `logging.exception(...)`?
`logging.exception` is used inside `except` and logs the message **and the traceback**. `logging.error(error)` logs only the text.

### 17. Why use `with open(...)` instead of `try / finally` with `close()`?
`with` closes the file automatically, even on errors, and cannot fail with `UnboundLocalError` the way `finally: file.close()` can when `open` itself fails.

## Advanced

### 18. What is the bug in this code?
```python
try:
    file = open("data.txt", "w")
    file.write("x")
except Exception as error:
    print(error)
finally:
    file.close()
```
If `open` fails, `file` is never assigned, so `file.close()` raises `UnboundLocalError` and hides the original error. Use `with open(...)`, or open before the `try`.

### 19. Does `finally` run when there is a `return` in the `try` block?
Yes. The `finally` block runs before the function actually returns, and a `return` inside `finally` would even override it.

### 20. What is EAFP and LBYL?
LBYL: "look before you leap" (`if file.exists(): open(file)`). EAFP: "easier to ask forgiveness than permission" (`try: open(file) except FileNotFoundError`). Python prefers EAFP, and it avoids race conditions between the check and the action.

### 21. What does `raise NewError(...) from error` do?
It raises a new exception and keeps the original as its cause (`__cause__`), so the traceback shows both. A bare `raise` inside `except` re-raises the same exception.

### 22. How would you implement a retry mechanism?
Loop up to N attempts, catch only the retryable exception (`ConnectionError`), log a warning, wait with exponential backoff (`time.sleep(2 ** attempt)`), and re-raise the exception after the last attempt so the caller knows it failed.

### 23. Why configure logging in `main()` and not at the top of the file?
Code at the top level runs when the module is imported, and `basicConfig` only works the first time, so an import can change logging for the whole program. Configure it once at the entry point.

### 24. Why use `logging.info("Value: %s", value)` instead of an f-string?
The `%s` form builds the message only if the level is enabled. An f-string is always built, even when the message is discarded.

### 25. How do you handle errors when processing many items?
Put the `try / except` **inside** the loop, log the failures, continue with the rest, and return a summary (processed and failed counts). One bad item must not stop the batch.

### 26. What should a good exception message contain?
What went wrong and with which value ("Balance 5000 is less than 7000"), not just "Error". Custom exceptions can also store the values as attributes.

### 27. What is the difference between handling an exception and ignoring it?
Handling means doing something useful: a message, a fallback, a retry, a log entry, cleanup. `except: pass` ignores it and hides the problem, which makes bugs very hard to find.

### 28. What is exception chaining and why does it matter?
When one exception causes another (inside an `except` block), Python links them and shows both. It helps you find the root cause, so keep the original with `from error` when you wrap errors.

## Practical Tasks

1. Fix the `finally: file.close()` bug.
2. Write a custom exception hierarchy with a base `AppError`.
3. Write a function that validates user input and raises specific errors.
4. Write a retry function with backoff that re-raises after the last attempt.
5. Log an error with its traceback.
6. Process a list of files, continue after failures, and return a summary.
7. Replace `except Exception` with specific exceptions in a small program.
8. Explain in your own words the difference between `else` and `finally`.