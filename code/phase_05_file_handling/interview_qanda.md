# Interview Questions & Answers - File Handling

## Beginner

### 1. What are the file modes?
`r` read, `w` write (erases the file), `a` append, `x` create (fails if it exists), `b` binary, `+` read and write.

### 2. What is the difference between `w` and `a`?
`w` creates the file or **erases** its content before writing. `a` adds to the end and keeps the content.

### 3. Why use `with open(...)`?
The file is closed automatically at the end of the block, even if an error occurs. It replaces `try / finally` with `close()`.

### 4. What is the difference between `read()`, `readline()` and `readlines()`?
`read()` returns the whole file as a string, `readline()` one line, `readlines()` a list of lines. Looping `for line in file` reads one line at a time and is best for big files.

### 5. What is CSV and which module reads it?
A text format with comma-separated values. Use the `csv` module: `reader`, `writer`, `DictReader`, `DictWriter`.

### 6. What is JSON and which functions do you use?
A text format for structured data. `json.dump` / `json.load` work with files, `json.dumps` / `json.loads` with strings.

### 7. What is `pathlib`?
The modern module for paths: `Path("a/b.txt")`, `/` to join, `.read_text()`, `.exists()`, `.glob()`, and more.

## Intermediate

### 8. Why do you open CSV files with `newline=""`?
So the `csv` module controls line endings. Without it, Windows can write blank lines between rows.

### 9. What type are the values you read from a CSV file?
Always strings. Convert them yourself: `int(row["salary"])`.

### 10. What is the difference between `csv.reader` and `csv.DictReader`?
`reader` gives each row as a list. `DictReader` uses the header row and gives each row as a dictionary (`row["name"]`).

### 11. What is the difference between `json.dump` and `json.dumps`?
`dump` writes to a file object. `dumps` returns a JSON string. `load` and `loads` are the reverse.

### 12. What happens to dictionary keys and tuples in JSON?
Keys become strings (`{1: "a"}` is stored as `{"1": "a"}`), and tuples become lists. `True`, `False`, `None` become `true`, `false`, `null`.

### 13. How do you update a JSON file?
Load it into a dictionary, change the dictionary, and dump it again (to the same or a new file).

### 14. What does `__exit__` do in a context manager?
It runs when the `with` block ends, even if an exception occurred, and is used for cleanup. If it returns `True` the exception is suppressed. If it returns `None` the exception continues.

### 15. Why specify `encoding="utf-8"`?
Without it Python uses the platform default, which differs between computers (for example cp1252 on some Windows setups), so non-ASCII text can break or look wrong.

### 16. What is the difference between `Path.glob` and `Path.rglob`?
`glob("*.py")` searches one folder. `rglob("*.py")` searches the folder and all sub-folders.

### 17. How do you find the size and extension of a file?
`Path(file).stat().st_size` (bytes) and `Path(file).suffix`.

## Advanced

### 18. Why does `log_analyzer` fail with `IndexError`?
The log text starts with a newline, so the first line is empty, and `"".split()[0]` raises `IndexError`. Skip blank lines (`if not line.strip(): continue`) or strip the text before writing.

### 19. How do you process a file that is bigger than memory?
Loop over the file object line by line (or read in chunks with `read(size)`) and keep only running results such as counts. Never call `read()` on it.

### 20. Why do the append examples show a growing error count when you run them again?
Mode `"a"` adds the lines again on every run, and the counter reads the whole file, including older runs. Clear the file first or use a new file per run.

### 21. How do you find duplicate files efficiently?
Group files by size first (different sizes cannot be equal), then hash the files in each group (`hashlib`) in chunks, and compare the hashes. MD5 is fine for this, but not for security.

### 22. What is a race condition when you check `exists()` before opening?
Another program can create or delete the file between your check and your action. Use `try / except FileNotFoundError` (or `unlink(missing_ok=True)`, or mode `"x"`) instead of check-then-act.

### 23. How do you write a file safely so a crash does not leave a half-written file?
Write to a temporary file in the same folder and then replace the target with `os.replace(temp, target)`, which is atomic.

### 24. How would you write your own context manager?
A class with `__enter__` and `__exit__`, or a generator function decorated with `contextlib.contextmanager` that has one `yield` (setup before it, cleanup in `finally` after it).

### 25. Why prefer `time.perf_counter()` over `time.time()` for timing?
`perf_counter` is a monotonic, high-resolution clock made for measuring durations. `time.time()` can jump when the system clock changes.

### 26. How would you read a large CSV into dictionaries without loading it all?
Use `csv.DictReader` and iterate, handling one row at a time (or write a generator that yields rows).

### 27. How do you validate a JSON file before using it?
Wrap `json.load` in `try / except json.JSONDecodeError`, check that the result has the required keys and types, and give clear errors. For bigger projects use a schema library.

### 28. Why is `shutil.copy` often better than reading and writing yourself?
It handles buffering and large files properly, can copy metadata (`copy2`), and is shorter and less error-prone.

## Practical Tasks

1. Read a log file and count the levels, ignoring blank lines.
2. Convert a CSV file to JSON and back.
3. Write a context manager that times a block of code.
4. Find all `.py` files below a folder and list the biggest five.
5. Fix a function that fails on an empty CSV.
6. Write a function that appends one line to a log per call and returns the number of lines.
7. Write a duplicate file finder.
8. Write a configuration loader with defaults.