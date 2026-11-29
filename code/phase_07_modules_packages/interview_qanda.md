# Interview Questions & Answers - Modules and Packages

## Beginner

### 1. What is a module?
A Python file (`.py`) that contains code you can import and reuse, such as `calculator.py`.

### 2. What is a package?
A folder of modules, usually with an `__init__.py` file, such as `utils/` with `math_utils.py` and `string_utils.py`.

### 3. What are the ways to import?
`import math`, `from math import factorial`, `import datetime as dt`, and `from math import *` (discouraged).

### 4. What is the purpose of `__init__.py`?
It marks a folder as a package and runs when the package is imported. It can re-export names (`from .math_utils import add`) and define `__all__`.

### 5. What does `if __name__ == "__main__":` do?
It runs the code below it only when the file is executed directly. When the file is imported, `__name__` is the module name, so the code is skipped.

### 6. What is pip?
Python's package installer: `pip install requests`, `pip uninstall`, `pip list`, `pip show`, `pip freeze`.

### 7. What is a virtual environment and why use one?
An isolated Python environment with its own packages for one project. It avoids version conflicts between projects and makes deployment reproducible.

## Intermediate

### 8. How does Python find a module when you import it?
It checks the cache `sys.modules` first, then searches `sys.path`: the script's folder, the standard library, then `site-packages`. The module runs once and is cached.

### 9. What happens if you import the same module twice?
Nothing runs the second time. Python returns the cached module from `sys.modules`.

### 10. Why can naming your file `random.py` break your program?
Your file is found first in the script's folder and hides the standard `random` module, so `import random` loads your file instead.

### 11. What is the difference between an absolute and a relative import?
Absolute: `from utils.math_utils import add` (full path from the project). Relative: `from .math_utils import add` (from the current package, `.` = this package, `..` = parent).

### 12. What is a circular import and how do you fix it?
Module A imports B and B imports A, which can fail with `ImportError`. Fix it by moving shared code to a third module, or by importing inside a function.

### 13. Why is `from module import *` discouraged?
You cannot tell where names come from, it can overwrite your own names, and it makes tools and readers confused. `__all__` can limit what `*` imports.

### 14. What does `requirements.txt` contain and how do you use it?
A list of dependencies, one per line. Create it with `pip freeze > requirements.txt`, install it with `pip install -r requirements.txt`.

### 15. What do `==`, `>=` and `~=` mean in a requirement?
`==2.32.3` exact version. `>=0.100.0` that version or newer. `~=2.1.0` compatible release: `>=2.1.0` and `<2.2.0`.

### 16. Why use `python -m pip` instead of `pip`?
`python -m pip` runs the pip that belongs to that exact Python (and active venv). `pip` alone may belong to another Python on your PATH. The examples use `sys.executable -m pip`.

### 17. How do you create and activate a virtual environment?
`python -m venv venv`, then `venv\Scripts\activate` on Windows (`PowerShell: venv\Scripts\Activate.ps1`) or `source venv/bin/activate` on Linux/Mac. `deactivate` leaves it.

## Advanced

### 18. How do you reliably detect that code runs inside a virtual environment?
Compare `sys.prefix` with `sys.base_prefix`: they differ inside a venv. The `VIRTUAL_ENV` variable is set only by the activation script, so it is missing when you run the venv's `python` directly.

### 19. Why does `pip freeze` list more packages than you installed?
It lists every installed package, including dependencies of the packages you installed. For a cleaner file keep a hand-written list of direct dependencies, or use tools such as `pip-tools`.

### 20. Why should the `venv/` folder not be committed to Git?
It is large, machine-specific and can be recreated from `requirements.txt`. Add it to `.gitignore`.

### 21. Why pin versions in `requirements.txt`?
`==` gives the same environment on every machine and in deployment. Unpinned packages can change and break the project.

### 22. How do you check that a package is installed without importing it?
`importlib.util.find_spec("requests")` returns `None` if it is missing. `importlib.metadata.version("requests")` gives the installed version.

### 23. Why should a module avoid running code at the top level?
Importing it would trigger work, prints or side effects. Put definitions at the top level and the work under `if __name__ == "__main__"`.

### 24. What is `__pycache__`?
A folder where Python stores compiled bytecode (`.pyc`) of imported modules to speed up the next import. It is created automatically and should be in `.gitignore`.

### 25. Why do the example files create `report.txt` and `sample_requirements.txt` in the current folder?
They use relative file names, so the files go to wherever you run the program. Writing to a temporary folder (`tempfile.gettempdir()`) or a configured output folder avoids littering the project.

### 26. How should real projects handle configuration like `DEBUG` or `APP_NAME`?
Read them from environment variables (`os.getenv`) or a `.env` / settings file, with defaults, instead of hardcoding them in a class.

### 27. Why use the `logging` module instead of `print` with a timestamp?
It has levels (INFO, ERROR), formatting, handlers (file, console), and can be switched on or off without editing the code.

### 28. What is a namespace package?
A folder without `__init__.py` that Python (3.3+) still treats as a package. Regular packages with `__init__.py` are clearer for most projects.

## Practical Tasks

1. Create a module, a package and import both.
2. Show that importing a module twice runs it once.
3. Write a script that works when run and when imported.
4. Create a venv, install a package, freeze it and rebuild it on a clean venv.
5. Write a function that returns whether you are inside a venv, and test it by running the venv's Python directly.
6. Explain `~=2.1.0` with an example.
7. Break an import on purpose (shadow `random`) and explain the error.