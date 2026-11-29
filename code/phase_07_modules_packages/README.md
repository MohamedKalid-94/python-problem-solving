# Phase 7 - Modules and Packages

## Overview

A **module** is a Python file you can import. A **package** is a folder of modules. This phase shows how to import built-in and custom modules, organize code into a package, use the `__name__ == "__main__"` entry point, and manage dependencies with `pip`, virtual environments (`venv`) and `requirements.txt`.

## What You Will Learn

- Importing modules: `import x`, `from x import y`, `import x as alias`
- Using standard library modules (`math`, `datetime`, `random`, `os`, `pathlib`)
- Creating your own module and importing it
- Building a package with `__init__.py`
- What `__name__ == "__main__"` does
- Installing and managing packages with `pip`
- Isolating projects with virtual environments
- Sharing dependencies with `requirements.txt` and version specifiers (`==`, `>=`, `~=`)
- A realistic project layout (config, utils, services, logger)

## Folder Structure

```
phase_07_modules_packages/
├── 01_import_basics/
│   └── 01_import_basics_complete.py
├── 02_create_custom_modules/
│   ├── 02_create_custom_modules_complete.py
│   └── calculator.py
├── 03_package_structure/
│   ├── 03_package_structure_complete.py
│   └── utils/
│       ├── __init__.py
│       ├── math_utils.py
│       └── string_utils.py
├── 04_name_main/
│   └── 04_name_main_complete.py
├── 05_pip_package_management/
│   └── 05_pip_package_management_complete.py
├── 06_virtual_environment/
│   └── 06_virtual_environment_complete.py
├── 07_requirements_txt/
│   └── 07_requirements_txt_complete.py
├── 08_modules_packages_real_world_problems/
│   └── 08_modules_packages_real_world_problems_complete.py
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## What Is In Each File

| File | Examples |
|---|---|
| 01 Import basics | `math.sqrt`, `from math import factorial`, `import datetime as dt`, `random.choice` / `shuffle`, `datetime.date.today()`, `os.getcwd()`, `Path("sample.txt").suffix` |
| 02 Custom modules | `calculator.py` (`add`, `subtract`, `multiply`, `divide`, `calculate_sum`) imported with `import calculator` |
| 03 Package structure | `utils/` package with `math_utils` and `string_utils`, `from utils.math_utils import add, multiply` |
| 04 `__name__` | `show_application_info`, `calculate_total`, printing `__name__`, "running directly" vs "imported as module" |
| 05 pip | Python version, `pip list` through `subprocess`, install / uninstall / show / upgrade / freeze commands |
| 06 venv | `sys.executable`, `VIRTUAL_ENV` check, `python -m venv venv`, activation commands, why use a venv |
| 07 requirements.txt | file concept, `pip freeze > requirements.txt`, `pip install -r requirements.txt`, version specifiers, creating a sample file |
| 08 Real world | `Config` class, utility functions, `save_report`, `application_logger`, AI project structure, document processing with `try / except` |

## Expected Results of the Small Examples

| Example | Output |
|---|---|
| `calculator.add(20, 10)` / `subtract` / `multiply` / `divide` | `30`, `10`, `200`, `2.0` |
| `calculator.calculate_sum([5, 10, 15])` | `30` |
| package: `add(10, 5)` / `multiply(10, 5)` | `15`, `50` |
| `clean_text("   Python is powerful for AI   ")` and `word_count` | `Python is powerful for AI`, `5` |
| `calculate_total()` in file 04 | `60` |
| `math.sqrt(25)`, `math.pow(2, 5)`, `factorial(5)` | `5.0`, `32.0`, `120` |

## How to Run

Run each file from its own folder, because `import calculator` and `import utils` work through the script's folder:

```
cd code/phase_07_modules_packages/02_create_custom_modules
python 02_create_custom_modules_complete.py
```

## Things to Know About These Files

- **Venv check:** `os.environ.get("VIRTUAL_ENV")` is set only when the venv is *activated*. If you run a venv's Python directly, it is not set, so the file can say "Running in Global Python Environment" even inside a venv. `sys.prefix != sys.base_prefix` is the reliable test.
- **Noisy output:** files 05, 06 and 07 print the entire `pip list` (130+ lines on a normal machine, different on every computer).
- **Leftover files:** file 07 creates `sample_requirements.txt` and file 08 creates `report.txt` in the folder you run from. Delete them or add them to `.gitignore`.
- **Indented text:** if the `packages` string in file 07 is indented inside the triple quotes, the lines in the file start with spaces. `pip` strips each line so it still works, but the file looks messy. Use `textwrap.dedent` or write one line per list item.
- **`utils/__init__.py`** contains only a docstring, so it is an (empty) package marker. It can also re-export names: `from .math_utils import add`.
- `math.pow(2, 5)` returns the float `32.0`. `2 ** 5` gives the int `32`.
- The `__name__` check in file 04 sits inside a function. It prints `File is running directly` only when you run the file. If another file imports it, `__name__` is the module name and the other branch runs.
- Never name your own file like a standard module (`math.py`, `random.py`). It hides the real one.

## Skills After This Phase

- Import and use modules and packages
- Organize code in a clean project layout
- Write a proper entry point with `if __name__ == "__main__"`
- Create and use virtual environments
- Create and install from a `requirements.txt`