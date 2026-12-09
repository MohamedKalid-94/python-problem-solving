# Topic 06 - Functions

## Overview

A function is a named block of code you can run again and again. This topic covers defining and calling functions, parameters and arguments, return values, default and keyword arguments, `*args` and `**kwargs`, scope (local, global, `nonlocal`), lambda functions, basic recursion and common function patterns.

## What You Will Learn

- `def`, calling a function, and why functions avoid repeated code
- Parameters (in the definition) vs arguments (in the call)
- `return` a value, return several values (a tuple), and the difference from `print`
- Default values, keyword arguments, positional arguments and mixing them
- `*args` (any number of values) and `**kwargs` (any number of named values)
- Local and global scope, the `global` keyword, nested functions and `nonlocal`
- `lambda` for small one-line functions
- Recursion: base case and recursive case
- Function patterns: validation, calculation, search, conversion, menu

## Folder Structure

```
06_functions/
├── 01_function_basics/               (4 scripts)
├── 02_parameters_arguments/          (4)
├── 03_return_values/                 (4)
├── 04_default_keyword_arguments/     (4)
├── 05_variable_arguments/            (4)
├── 06_scope/                         (4)
├── 07_nonlocal_scope/                (4)
├── 08_lambda_functions/              (4)
├── 09_recursion_basics/              (4)
├── 10_function_patterns/             (5)
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## What Each Subfolder Shows

| Subfolder | Scripts and results |
|---|---|
| 01 Basics | `greet()` defined and called, called 3 times, `welcome()` and `goodbye()`, `greet(name)` with `input()` |
| 02 Parameters | one parameter, `student(name, age)`, `add(10, 20)` prints `Sum: 30`, parameter vs argument |
| 03 Return values | returns `100`, a string, a tuple `("Kalid", 25)` unpacked into two names, `add(15, 25)` → `40` |
| 04 Default / keyword | `greet()` → "Hello Guest", keyword arguments in any order, positional arguments, mixed `student("Kalid", city="Chennai", age=25)` |
| 05 `*args` / `**kwargs` | sum of `10, 20, 30, 40` → `100`, `details["name"]`, both together (`Numbers: (10, 20, 30)`, `Details: {'name': 'Kalid', 'city': 'Chennai'}`), marks loop |
| 06 Scope | local variable, global variable read, `global count` (`10` → `15`), local and global together |
| 07 Nonlocal | `nonlocal count` (`10` → `15`), nested functions, local vs global `name`, `nonlocal value` → `2` |
| 08 Lambda | `square(5)` → `25`, `add(10, 20)` → `30`, sort students by age, `multiply(6, 8)` → `48` |
| 09 Recursion | prints `1..5`, `factorial(5)` → `120`, countdown `5..1`, recursion vs loop |
| 10 Patterns | `is_valid_age(20)` → `True`, `total_marks(80, 90, 85)` → `255`, `search([10, 20, 30, 40], 30)` → `True`, `celsius_to_fahrenheit(25)` → `77.0`, `show_menu()` |

## How to Run

```
cd code/phase_01_python_thinking_logic_building/06_functions/03_return_values
python 03_return_multiple_values.py
```

## Things to Know About These Files

- **Many functions print instead of return** (`greet`, `add` in folder 02, `student`, the scope examples). Folders 03 and 10 use `return`. A function that returns can be reused, tested and combined.
- **`factorial` has the base case `number == 1`.** `factorial(0)` and negative numbers never reach it and end with `RecursionError`. Use `if number <= 1: return 1` and reject negatives.
- **`student(**details)` reads `details["name"]` directly.** A missing key raises `KeyError`. Use `details.get("name", "Unknown")`.
- **`04_function_with_input.py` asks for input**, so it waits for you to type a name.
- **Lambdas are assigned to names** (`square = lambda ...`). PEP 8 prefers a normal `def` for named functions. Use `lambda` inline, for example as a `key=`.
- **`global`** works, but it is better to pass values in and return results out.
- **Positional arguments must come before keyword arguments** (`student("Kalid", city="Chennai", age=25)` is valid, `student(age=25, "Kalid")` is a syntax error).
- **`is_valid_age`** can be shortened to `return age >= 18`.
- **`show_menu()`** only prints. A real menu function returns the user's choice.
- Python's recursion limit is about 1000 calls.

## Skills After This Topic

- Write functions with parameters and return values
- Use default, keyword and variable arguments
- Explain local, global and nonlocal scope
- Write a correct recursive function with a base case
- Choose between `print` and `return`