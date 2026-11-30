# Practice - File Handling

Run each file from the phase folder first. Then solve these. Use `with open(..., encoding="utf-8")` and write functions that **return** results. For tests use a temporary folder (`tempfile.TemporaryDirectory()`).

## Read and Write

1. Write 5 lines to a file and read them back as a list of stripped lines.
2. Count the lines, words and characters of a file.
3. Find the longest line and the most common word of a file.
4. Search for a word and return the line numbers where it appears.
5. Replace a whole word only (use `re` with `\b`) and compare it with `str.replace`.
6. Copy a file in chunks of 1 KB.
7. Read a file that does not exist. Handle it with `try / except FileNotFoundError`.
8. What happens to a file when you open it with `"w"` twice? Prove it.
9. Open an existing file with mode `"x"`. What happens?

## Append

10. Write `log(message)` that appends a timestamped line to `app.log`.
11. Run the program twice. What happens to the line count? Why is the "error count" higher the second time?
12. Make `count_errors(path)` count only the lines of the **current** run (clear the file at the start).
13. Add a rotating rule: when the log has more than 1000 lines, rename it to `app.log.1` and start a new one.
14. Append one transaction per line as `id,amount,status` and read the total of the successful ones.

## CSV

15. Write a CSV with 5 rows using `csv.writer` and read it with `csv.reader`.
16. Read it with `DictReader` and print the names of everyone earning above the average.
17. Write a CSV with `DictWriter` from a list of dictionaries.
18. Why do you pass `newline=""`? What happens on Windows without it?
19. Show that every CSV value is a string. Convert the salary column to `int`.
20. Handle an empty CSV in `employee_salary_analysis` (no division by zero).
21. Filter the rows of a role into a new CSV file.
22. Remove duplicate rows from a CSV.
23. Handle a field that contains a comma (`"Smith, John"`). How does `csv` write it?

## JSON

24. Write a nested dictionary to JSON and read it back. Is the result equal?
25. Store `{1: "a"}` in JSON and read it back. What type is the key now?
26. Add a key to a JSON file and save it under a new name.
27. Use `json.dumps` with `indent=2` and `sort_keys=True`.
28. Parse a broken JSON string and handle `json.JSONDecodeError`.
29. Write a config loader that returns defaults when `config.json` is missing.
30. Convert a CSV file into a JSON file with `DictReader`.
31. What happens to `True`, `None` and a tuple in JSON?

## Context Managers

32. Write the same file operation with `open`/`close` and with `with`. Raise an error between them. What happens in each?
33. Write a context manager class `Indent` that increases an indentation level inside `with`.
34. Write a `Timer` context manager with `time.perf_counter()` that stores the elapsed time in an attribute.
35. Write a `suppress_errors` context manager whose `__exit__` returns `True`. What does it do to exceptions?
36. Write the same `Timer` with `contextlib.contextmanager` and `yield`.
37. Write a `Transaction` that prints "rollback" when an exception happened.

## Pathlib

38. Print `name`, `stem`, `suffix` and `parent` of `Path("documents/report.final.pdf")`.
39. Create a folder tree `data/raw/2024` in one call.
40. List the five largest files of a folder.
41. Find all `.txt` files recursively and count their lines.
42. Move all `.csv` files into a `csv/` folder without overwriting existing files.
43. Rename `.txt` files to `.md` with `Path.with_suffix`.
44. Delete a file only if it exists, without `exists()` (use `missing_ok=True`).
45. Why can `rglob("*")` be slow in the repo root? How would you limit it?

## Real-World

46. Fix `log_analyzer` so it ignores blank lines.
47. Extend the log analyzer to count per hour, using a timestamp at the start of each line.
48. Write a CSV → JSON → CSV round trip and check that the data is the same.
49. Write a duplicate file finder that groups by size first, then hashes in chunks.
50. Make a configuration manager with defaults, validation and a `save()` method.
51. Build a document loader that reads all `.txt` files, adds metadata and splits text into chunks of 200 characters.
52. Write all test files into `tempfile.TemporaryDirectory()` so nothing is left behind.