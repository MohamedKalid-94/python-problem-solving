# Notes - Modules and Packages

## 1. Importing

| Form | Example | Use as |
|---|---|---|
| import a module | `import math` | `math.sqrt(25)` |
| import one name | `from math import factorial` | `factorial(5)` |
| alias | `import datetime as dt` | `dt.datetime.now()` |
| import several names | `from pathlib import Path` | `Path("a.txt")` |

- Put imports at the top of the file in three groups, separated by a blank line: standard library, third-party packages, your own modules.
- `from x import *` is discouraged: you cannot tell where a name comes from and it can overwrite your names.
- An import inside a function (as in `module_alias`) works and runs when the function runs. Normally imports go at the top.

### Standard library modules used

| Module | Examples |
|---|---|
| `math` | `sqrt(25)` = `5.0`, `pow(2, 5)` = `32.0`, `factorial(5)` = `120` |
| `random` | `choice(list)`, `shuffle(list)` (changes the list in place) |
| `datetime` | `datetime.date.today()`, `.year`, `datetime.datetime.now()` |
| `os` | `os.getcwd()` current folder |
| `pathlib` | `Path("sample.txt").name`, `.suffix` (`.txt`) |

## 2. How Python Finds and Runs an Import

1. Python looks in `sys.modules` (a cache). If the module is already there, it is reused.
2. Otherwise it searches the folders in `sys.path`: the script's folder first, then the standard library, then `site-packages`.
3. It runs the module's code **once** and stores it in `sys.modules`.

So importing the same module twice does not run it twice. Python also saves compiled code in `__pycache__/`.

- A file named `math.py` or `random.py` in your folder will **shadow** the real module. Avoid those names.
- `import calculator` works in file 02 because the script's folder is on `sys.path`.

## 3. Custom Modules

```python
# calculator.py
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

```python
import calculator
calculator.divide(20, 10)     # 2.0
```

- Any `.py` file is a module. The file name is the module name.
- Put reusable functions in a module and import them instead of copying code.
- `calculator.divide` raises `ValueError` for zero. Catch it with `try / except`.
- Keep modules free of side effects: no printing or work at the top level, only definitions.

## 4. Packages

```
utils/
├── __init__.py
├── math_utils.py
└── string_utils.py
```

```python
from utils.math_utils import add, multiply
from utils.string_utils import clean_text, word_count
```

- A package is a folder of modules. `__init__.py` marks it as a package and runs when the package is imported.
- `__init__.py` can re-export names so users write less:

```python
# utils/__init__.py
from .math_utils import add, multiply
from .string_utils import clean_text, word_count
__all__ = ["add", "multiply", "clean_text", "word_count"]
```

then `from utils import add`.
- `.` in `from .math_utils import add` is a **relative import** ("from this package"). Absolute imports (`from utils.math_utils import add`) are clearer for beginners.
- Circular imports (A imports B and B imports A) cause errors. Move shared code into a third module.

## 5. `if __name__ == "__main__"`

- Every module has a `__name__`. When you **run** a file it is `"__main__"`. When another file **imports** it, it is the module name.
- Code under the `if` runs only when the file is executed directly:

```python
def main():
    ...

if __name__ == "__main__":
    main()
```

- Without it, importing the file would run `main()` too.
- `calculate_total()` returns `60` and can be reused from another file.
- You can also run a module with `python -m package.module`.

## 6. pip

| Task | Command |
|---|---|
| install | `pip install requests` |
| install a version | `pip install requests==2.32.3` |
| uninstall | `pip uninstall requests` |
| details | `pip show requests` |
| list installed | `pip list` |
| upgrade | `pip install --upgrade requests` |
| save dependencies | `pip freeze > requirements.txt` |

- Prefer `python -m pip ...`. It uses the pip of the exact Python you are running (`sys.executable -m pip` in the file does this).
- `pip freeze` lists **every** installed package, including packages installed by other packages (transitive).
- `import requests` works only if `requests` is installed in the active environment.

## 7. Virtual Environments

A virtual environment is an isolated copy of Python with its own packages for one project.

```
python -m venv venv                 # create
venv\Scripts\activate               # activate on Windows (PowerShell: venv\Scripts\Activate.ps1)
source venv/bin/activate            # activate on Linux / Mac
deactivate                          # leave
```

- Why: different projects need different versions of the same package.
- Do **not** commit the `venv/` folder. Put it in `.gitignore`.
- Detect whether you are inside one:

```python
import sys
in_venv = sys.prefix != sys.base_prefix     # true inside any venv, activated or not
```

- `sys.executable` shows which Python is running.
- The `VIRTUAL_ENV` environment variable is set only by the activation script, so it is unreliable.

## 8. requirements.txt

```
fastapi==0.115.0
requests>=2.31.0
numpy~=2.1.0
```

| Specifier | Meaning |
|---|---|
| `==2.32.3` | exactly this version |
| `>=0.100.0` | this version or newer |
| `~=2.1.0` | compatible release: `>=2.1.0` and `<2.2.0` |
| (no version) | any version |

- Create: `pip freeze > requirements.txt`. Install: `pip install -r requirements.txt`.
- Each line is one package. `pip` strips spaces at the start of lines, but keep files clean.
- Workflow: create venv → install → freeze → commit `requirements.txt` → teammate clones, creates venv, runs `pip install -r requirements.txt`.
- Pinned versions (`==`) give the same result on every machine. Unpinned versions can change.

## 9. Project Layout (file 08)

```
ai_application/
├── main.py
├── config/settings.py
├── loaders/pdf_loader.py
├── embeddings/embedding_service.py
├── vector_store/database.py
├── utils/text_utils.py
└── requirements.txt
```

- **Config** class: constants such as `APP_NAME`, `VERSION`, `DEBUG`. Real projects read them from environment variables (`os.getenv("APP_DEBUG")`) or a `.env` file.
- **Utility** functions: `clean_text` (`strip().lower()`), `count_words`.
- **Service** function: `save_report(filename, content)` writes a file and returns its `Path`.
- **Logger**: `application_logger` prints a timestamp and message. Real code uses the `logging` module.
- **Document processing**: raise `ValueError` for anything that is not a `.pdf`, catch it, and log the error.

## 10. Common Problems

| Problem | Cause / Fix |
|---|---|
| `ModuleNotFoundError: No module named 'x'` | package not installed in this environment, or wrong file name / folder |
| import works in one terminal, not another | different Python or venv; check `sys.executable` |
| changes in a module do not show | the module is cached; restart the program |
| code runs on import | missing `if __name__ == "__main__"` |
| `ImportError` with circular import | move shared code to a third module |
| `math.py` file breaks `import math` | do not name files like standard modules |
| files appear after running examples | `sample_requirements.txt`, `report.txt` are created in the current folder |

## Quick Revision

- Module = file. Package = folder with modules (`__init__.py`).
- Python caches imports in `sys.modules` and searches `sys.path`.
- `if __name__ == "__main__"` runs code only when the file is executed directly.
- `pip` installs packages. A venv isolates them per project.
- `requirements.txt` lists dependencies. `==` exact, `>=` minimum, `~=` compatible.
- Detect a venv with `sys.prefix != sys.base_prefix`.