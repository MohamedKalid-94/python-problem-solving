# Practice - Modules and Packages

Run each file from its own folder. Then solve these. Use **functions that return values** where possible.

## 01 Import Basics

1. Import `math` and calculate `sqrt(144)`, `ceil(4.2)`, `floor(4.8)` and `pi`.
2. Use `from math import factorial` to compute `factorial(10)`.
3. Import `datetime as dt` and print today's weekday name.
4. Use `random.choice` and `random.shuffle`. Run twice. Why is the output different? Use `random.seed(1)` to make it repeatable.
5. Use `os.getcwd()` and `os.listdir()` to list the files of the current folder.
6. Use `Path("data/report.csv")` and print `.name`, `.stem`, `.suffix` and `.parent`.
7. Write `days_until(year, month, day)` using `datetime.date`.
8. Compare `math.pow(2, 5)` and `2 ** 5`. What is the type of each result?
9. Why is `from math import *` a bad idea?
10. Create a file `random.py` in your folder and then run `import random`. What happens? Delete it again.

## 02 Custom Modules

11. Create `string_tools.py` with `reverse(text)` and `is_palindrome(text)` and import it.
12. Add `power(a, b)` and `average(numbers)` to `calculator.py`. What should `average([])` do?
13. Call `calculator.divide(5, 0)` inside `try / except ValueError`.
14. Import with `from calculator import add as plus`. When is an alias useful?
15. Add `print("loading calculator")` at the top level of `calculator.py` and import it twice. How many times does it print? Why?
16. Print `calculator.__name__` and `calculator.__file__`.

## 03 Packages

17. Build a package `shapes/` with `circle.py` and `rectangle.py`. Import from it.
18. Re-export the functions in `utils/__init__.py` so that `from utils import add` works.
19. Add `__all__` to `__init__.py`. What does `from utils import *` import now?
20. Add a sub-package `utils/text/` with its own `__init__.py`. Import from it.
21. Write a relative import (`from .math_utils import add`) inside the package.
22. Create two modules that import each other. What error do you get? How do you fix it?
23. Add `subtract` and `divide` to `math_utils.py` and use them from `03_package_structure_complete.py`.

## 04 `__name__`

24. Print `__name__` in a file. Run it, then import it from another file and compare.
25. Move the print of a file into `main()` under `if __name__ == "__main__"`. What changes when you import it?
26. Write a module with a `calculate_total()` function that other files can import without running anything.
27. Run a module with `python -m package.module`.

## 05 pip

28. Install `requests` and show its version with `pip show requests`.
29. Write `installed_version(name)` using `importlib.metadata.version(name)`.
30. Check whether a package is installed, without importing it, with `importlib.util.find_spec`.
31. Upgrade a package, then install a specific older version of it.
32. Write a function that returns the number of installed packages (do not print all of them).

## 06 Virtual Environments

33. Create a venv, activate it and print `sys.executable` before and after.
34. Write `in_virtualenv()` using `sys.prefix != sys.base_prefix`.
35. Run the venv's Python directly (without activating) and check what `in_virtualenv()` and `os.environ.get("VIRTUAL_ENV")` return.
36. Install a package inside the venv and show that it is missing outside.
37. Add the venv folder to `.gitignore`.
38. Create a venv from Python code with the `venv` module (`venv.create`).

## 07 requirements.txt

39. Write a `requirements.txt` with an exact version, a minimum version and a compatible version.
40. Explain what `~=2.1.0` allows and what it blocks.
41. Create a venv, install two packages, run `pip freeze` and read the output. Why are there more packages than you installed?
42. Write `read_requirements(path)` that returns a list of `(name, specifier)` tuples and ignores blank lines and comments.
43. Write the sample requirements file into a temporary folder (`tempfile`) and read it back.
44. Rebuild the environment on a clean venv with `pip install -r requirements.txt`.

## 08 Real-World

45. Add a new `Config` value read from an environment variable with a default.
46. Replace `application_logger` with the `logging` module (levels INFO and ERROR).
47. Make `save_report` write into a `reports/` folder and create the folder if it is missing.
48. Extend `document_processing_system` so it rejects empty file names and files larger than a limit.
49. Split file 08 into real modules: `config.py`, `utils.py`, `services.py`, `logger.py`, and a `main.py` that imports them.
50. Draw the folder structure for a small AI project and explain what each folder is for.