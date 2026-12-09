# Topic 03 - Expressions & Operators

## Overview

An expression combines values and operators into a result. This topic covers the six operator families you use every day: arithmetic, comparison, logical, membership, identity and assignment, each with small real-world scripts (salary, discount, login, permissions, shopping list, counters).

## What You Will Learn

- Arithmetic operators `+ - * / // % **` and precedence
- Comparison operators `== != > < >= <=` (they return `True` or `False`)
- Logical operators `and`, `or`, `not`, and how they combine conditions
- Membership operators `in` and `not in`
- Identity operators `is` and `is not` (and how they differ from `==`)
- Assignment operators `=` and `+=`, and multiple assignment
- Using expressions for validation (login, eligibility, access)

## Folder Structure

```
03_expressions_operators/
├── 01_arithmetic_operators/    (4 scripts)
├── 02_comparison_operators/    (4)
├── 03_logical_operators/       (4)
├── 04_membership_operators/    (4)
├── 05_identity_operators/      (4)
├── 06_assignment_operators/    (4)
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## What Each Subfolder Shows

| Subfolder | Scripts and results |
|---|---|
| 01 Arithmetic | basic calculation (`20, 5` → addition `25`, subtraction `15`, multiplication `100`, ...), salary (basic 50000 + HRA 10000 + bonus 5000), discount (price 2000, 10% → discount `200.0`), average marks (90, 85, 95 → total `270`, average `90.0`) |
| 02 Comparison | number comparison (`Equal: False`, `Not Equal: True`, `Greater: True`), age check (age 20, adult age 18 → `True`), password check (stored vs entered), marks comparison |
| 03 Logical | login (username and password both correct → `True`), student eligibility (attendance 85, marks 70 → `True`), bank transaction, permission check (`Admin: False`, `Manager: True` → access granted) |
| 04 Membership | item in a shopping list (`True` / `False`), character in a string, username already exists (`True`), product search |
| 05 Identity | `is`, `is not`, same-object check (`True`), identity practice (`==` is `True` but `is` is `False` for equal lists) |
| 06 Assignment | simple assignment (name, age), `+=` on a salary (`50000 → 55000`), multiple assignment (Kalid, 28, Bangalore), counter `0 → 3` |

## How to Run

```
cd code/phase_01_python_thinking_logic_building/03_expressions_operators/01_arithmetic_operators
python 03_discount_calculation.py
```

## Things to Know About These Files

- **All data is hardcoded, so each file shows one result.** To see the other outcome (`False`, access denied), change the values yourself.
- **Some scripts compare a boolean with `True` / `False`** (`flag == True`). Write `if flag:` and `if not flag:` instead.
- **`04_average_marks.py` uses variables named after subjects, such as `math`.** Naming a variable `math` hides the `math` module if you import it later. Use `math_marks`.
- **Floats:** `2000 * 10 / 100` gives `200.0` because `/` always returns a float. `//` gives an int result for ints.
- **`is` vs `==`:** the identity files compare lists. Never use `is` to compare numbers or strings. The correct use is `is None`.
- **`in` on a dictionary checks keys only**, and on a string it checks for a substring. This matters for the username and character examples.
- **Plain passwords in code** (`python123`) are for learning only. Real programs compare hashes, never plain text.
- The scripts do not use `input()`, so they never run the failure paths unless you change the values.

## Skills After This Topic

- Write correct arithmetic, comparison and logical expressions
- Combine conditions with `and`, `or`, `not` and know the precedence
- Use `in`, `is`, `==` and `+=` correctly
- Read a boolean expression and predict `True` or `False`