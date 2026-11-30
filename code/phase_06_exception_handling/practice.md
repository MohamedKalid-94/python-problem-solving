# Practice - Exception Handling

Run each file first. Then solve these. Use specific exceptions and write functions that **return** results or **raise** errors.

## try / except

1. Write `safe_divide(a, b)` that returns `None` for division by zero.
2. Write `to_int(text, default=0)` that returns the default for invalid text.
3. Read a number with `input()` until the user types a valid one.
4. Print the error message of `int("12abc")` and the error type.
5. Open a missing file and handle `FileNotFoundError`. What is the message?
6. Cause a `TypeError`, an `IndexError` and a `KeyError` on purpose and handle each.
7. Why is a bare `except:` dangerous? Show what it hides (for example `KeyboardInterrupt`).
8. Write `read_age()` that rejects negative ages and ages over 120.

## Multiple Exceptions

9. Convert a list of strings to integers and collect the ones that fail.
10. Catch `ValueError` and `ZeroDivisionError` in one `except`, then in two blocks.
11. Put `except Exception` before `except ValueError`. What happens? Fix the order.
12. Catch `OSError` and show that it also catches `FileNotFoundError` and `PermissionError`.
13. Read a JSON file and handle missing file and invalid JSON separately.
14. Process 5 files in a loop so that one missing file does not stop the others.
15. Read a key from a nested dictionary without crashing (handle `KeyError` and `TypeError`).

## else and finally

16. Write a division function that prints "success" only in the `else` block.
17. Show that `finally` runs even if the function has a `return` in `try`.
18. Reproduce the `UnboundLocalError` in `finally: file.close()` and fix it with `with`.
19. Write a database-style pattern: connect, query, commit in `else`, close in `finally`.
20. What is the output order of `try`, `except`, `else` and `finally` when an exception occurs? When it does not?
21. Write a function that always prints "done" using `finally`, even when it raises.

## raise

22. Write `validate_password(password)` that raises `ValueError` with a clear message for each rule.
23. Validate marks between 0 and 100 with `raise ValueError`.
24. Raise `FileNotFoundError` when a required file is missing, and catch it in the caller.
25. Re-raise an exception with a bare `raise` after logging it.
26. Use `raise NewError(...) from original_error`. What does the traceback show?
27. Replace every `raise Exception(...)` in file 04 with a more specific type.
28. Why should validation use `raise` and not `assert`?

## Custom Exceptions

29. Create `InvalidAgeError` and use it in a function.
30. Create a base class `AppError` and three children. Catch all of them with one `except AppError`.
31. Add attributes to an exception (`balance`, `amount`) and print them in the handler.
32. Create `InsufficientBalanceError` with `__init__` that builds its own message.
33. Write a `BankAccount.withdraw` that raises your custom exception.
34. Make the custom exceptions of file 05 inherit from a shared `AppError`.

## Logging

35. Write messages at all five levels to `app.log` and read the file.
36. Set the level to `WARNING`. Which messages disappear?
37. Replace `logging.error(error)` with `logging.exception(...)` and compare the file contents.
38. Replace the f-string in a log call with `%s` formatting. Why is it better?
39. Move `logging.basicConfig` from the top of the file into `main()`.
40. Create a named logger `logging.getLogger("AI_System")` with its own `FileHandler`.
41. Log both to the console and to a file.
42. Add a rotating file handler (`logging.handlers.RotatingFileHandler`).

## Real-World

43. Add a delay to `retry_mechanism_example` with `time.sleep` and exponential backoff. Re-raise after the last attempt.
44. Write `retry(function, attempts=3)` as a reusable function.
45. Write a decorator `@retry(3)` using `functools.wraps`.
46. Write an API response handler that raises different custom errors for 400, 404 and 500.
47. Build a user registration function that collects **all** validation errors and raises one exception with the full list.
48. Write a function `process_documents(paths)` that logs failures, continues with the rest, and returns a summary (processed, failed).
49. Write a context manager that logs "started" and "finished" and logs the exception if one happens.
50. Review one of your phase 14 projects and replace every broad `except` with specific exceptions.