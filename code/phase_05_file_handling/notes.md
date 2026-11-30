# Notes - File Handling

## 1. Opening Files

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Python is powerful\n")
```

| Mode | Meaning |
|---|---|
| `"r"` | read (error if the file is missing) |
| `"w"` | write: creates the file or **erases** it |
| `"a"` | append: adds to the end, creates if missing |
| `"x"` | create: error if the file already exists |
| `"b"` | binary, add to the others (`"rb"`, `"wb"`) |
| `"+"` | read and write |

- Always use `with`: the file is closed even if an error happens.
- Add `encoding="utf-8"` to text files so they work the same on every computer.
- `write()` does not add `\n`. Add it yourself.

## 2. Reading

| Method | Gives |
|---|---|
| `file.read()` | the whole file as one string |
| `file.readline()` | one line |
| `file.readlines()` | list of lines |
| `for line in file:` | one line at a time (best for big files) |

```python
with open("sample.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())          # strip() removes the newline
```

- Word frequency: `Counter(content.lower().split())`.
- Search: `search_word.lower() in content.lower()` (a substring check).
- Replace: `content.replace("Python", "Python Programming")` (replaces every substring, not whole words).
- Copy: read one file, write another (for big files use `shutil.copyfile`).
- Split text into sentences/chunks: `[s.strip() for s in content.split(".") if s.strip()]`.

## 3. Appending

```python
with open("application.log", "a", encoding="utf-8") as file:
    file.write(f"{datetime.now()} - User Login Successful\n")
```

- Use it for logs, activity history, transactions and metadata.
- Every run **adds** more lines. Count functions that read the whole file include old runs.
- `Path("report.txt").touch()` creates an empty file if it does not exist.
- For real application logs prefer the `logging` module (phase 6).

## 4. CSV

```python
import csv

with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows([["id", "name"], [1, "Alice"]])

with open("employees.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["name"])
```

| Tool | Use |
|---|---|
| `csv.writer` / `reader` | rows as lists |
| `csv.DictWriter` / `DictReader` | rows as dictionaries (the header gives the keys) |
| `writeheader()` | writes the header line for `DictWriter` |

- Open CSV files with `newline=""`, otherwise Windows may add blank lines.
- **Every value read is a string.** Convert: `int(row["salary"])`.
- Analysis: sum / count / max with a loop, `Counter` for roles.
- Filtering: read with `DictReader`, keep rows, write with `DictWriter`.
- Remove duplicates: keep a `seen` set of tuples (lists cannot go in a set).
- Cleaning: `[u for u in users if u["name"] and "@" in u["email"]]`.
- Guard against an empty file before dividing by the row count.

## 5. JSON

```python
import json

with open("user.json", "w", encoding="utf-8") as file:
    json.dump(user_data, file, indent=4)

with open("user.json", encoding="utf-8") as file:
    data = json.load(file)
```

| Function | Does |
|---|---|
| `json.dump(obj, file)` | write an object to a file |
| `json.load(file)` | read a file into an object |
| `json.dumps(obj)` | object → JSON **string** |
| `json.loads(text)` | JSON string → object |

- JSON types: object ↔ `dict`, array ↔ `list`, string, number, `true` / `false` ↔ `True` / `False`, `null` ↔ `None`.
- Dictionary keys become **strings** (`{1: "a"}` is stored as `{"1": "a"}`). Tuples become lists.
- `indent=4` makes the file readable.
- Update JSON: load → change the dictionary → dump again.
- Invalid JSON raises `json.JSONDecodeError`.
- Typical uses: configuration files (`config.json`), API responses, metadata (RAG documents).

## 6. Context Managers

```python
with open("context_file.txt", "w") as file:
    file.write("Using Context Manager")
# the file is closed here, even if an error happened inside
```

Manual version needs `try / finally`:

```python
file = open("normal_file.txt", "w")
try:
    file.write("...")
finally:
    file.close()
```

A custom context manager:

```python
class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("Execution Time:", time.perf_counter() - self.start)
```

- `__enter__` runs at the start of `with` and its return value goes to `as`.
- `__exit__` runs at the end, **even if an error occurs**. If it returns `True`, it swallows the exception. Returning `None` lets the exception continue.
- Patterns in the file: `FileLogger` (open, log start / end, close), `Timer`, `Transaction` (print rollback if an error happened), AI request logger.
- `contextlib.contextmanager` builds one from a generator function.

## 7. Pathlib

```python
from pathlib import Path

file = Path("documents/data.txt")
file.parent.mkdir(parents=True, exist_ok=True)
file.write_text("Python Pathlib Example", encoding="utf-8")
file.read_text(encoding="utf-8")
```

| Task | Code |
|---|---|
| parts | `.name`, `.stem`, `.suffix`, `.parent` |
| join | `Path("documents") / "data.txt"` |
| exists / type | `.exists()`, `.is_file()`, `.is_dir()` |
| size | `.stat().st_size` |
| create folder | `.mkdir(exist_ok=True)` |
| rename | `.rename(new_path)` |
| delete | `.unlink()` (file), `.rmdir()` (empty folder) |
| search | `.glob("*.py")`, `.rglob("*.py")` (recursive) |
| copy / move | `shutil.copy(src, dst)`, `shutil.move(src, dst)` |

- `glob("*.txt")` returns a generator. `list(...)` to get a list.
- `rename` silently replaces an existing target on Linux and macOS.
- Checking `exists()` and then acting can race with other programs. For safety use `try / except FileNotFoundError`.
- `project.rglob("*")` walks the whole tree and can be slow in big folders.

## 8. Real-World Patterns (file 07)

| Problem | Idea |
|---|---|
| Log analyzer | `Counter` of the first word of each line. **Skip blank lines**. |
| CSV → JSON | `DictReader` → list of dictionaries → `json.dump` |
| Document pipeline | write files, read them back, split into chunks, collect `{"file": ..., "chunks": [...]}` |
| Configuration manager | load JSON, change a value, save |
| Duplicate detector | hash the content (`hashlib.md5(content).hexdigest()`), same hash = same content |
| RAG loader | read text files, add metadata (`filename`, `size`), save `rag_metadata.json` |

Duplicate detection tips: group by size first, then hash, and hash big files in chunks.

## 9. Common Problems

| Problem | Cause / fix |
|---|---|
| `FileNotFoundError` | wrong path or working folder: print `Path.cwd()` |
| old content disappeared | opened with `"w"` instead of `"a"` |
| blank lines between CSV rows (Windows) | missing `newline=""` |
| strange characters | missing `encoding="utf-8"` |
| `IndexError` on `line.split()[0]` | blank line in the file |
| `json.JSONDecodeError` | invalid JSON, empty file |
| `ZeroDivisionError` in averages | empty file / no rows |
| files left in the project folder | write to a temp folder or add to `.gitignore` |

## Quick Revision

- Use `with open(..., encoding="utf-8")`. Modes: `r`, `w` (erases), `a`, `x`.
- Loop over the file for big files.
- CSV: `newline=""`, values are strings, `DictReader` / `DictWriter`.
- JSON: `dump` / `load` for files, `dumps` / `loads` for strings.
- `with` closes the file even on errors. `__exit__` always runs.
- `pathlib.Path` is the modern way: `/`, `read_text`, `glob`, `rglob`.
- Skip blank lines and guard empty files.