# Topic 01 - Variables & Memory Model

## Overview

This topic builds the mental model that everything else in Python depends on: a variable is a **name** that refers to an **object**. You learn what happens when you assign, share, copy, change and delete values, and how Python frees memory. Every file is a short script with hardcoded data.

## What You Will Learn

- Variables as names for objects, and simple calculations with them
- Shared references: several names for one object
- Assignment: swap, multiple assignment, tuple unpacking, reassignment
- Dynamic typing: `type()`, changing type, type conversion
- Mutable (list, dict) vs immutable (str, tuple, int) objects
- Reference vs copy, and the memory behavior behind it
- Object identity with `id()`, `is` and `==`
- Reference counting, `del` and the `gc` module

## Folder Structure

```
01_variables_memory_model/
├── 01_variables/               (4 scripts)
├── 02_object_references/       (4)
├── 03_assignment/              (4)
├── 04_dynamic_typing/          (4)
├── 05_mutable_vs_immutable/    (5)
├── 06_memory_concepts/         (5)
├── 07_object_identity/         (4)
├── 08_garbage_collection/      (4)
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## What Each Subfolder Shows

| Subfolder | Scripts and results |
|---|---|
| 01 Variables | student info (Kalid, 28), employee salary (gross from basic + HRA + allowance), rectangle 10 × 5 → area `50`, circle radius 7 → `153.94` |
| 02 Object references | shared shopping cart (both names show `['Laptop', 'Mouse', 'Keyboard']`), team members, bank account dictionary (balance `15000` through both names), reference vs copy |
| 03 Assignment | swap `10, 20` → `20, 10`, multiple assignment, tuple unpacking, salary reassigned `50000 → 55000 → 60000` |
| 04 Dynamic typing | `100` (int) → `"Python"` (str) → `10.5` (float), `type()` of str / int / float / bool, `"100"` → `100`, `"28"` → `28` |
| 05 Mutable vs immutable | list `append`, string concatenation, tuple, dictionary update, reference vs copy (`[1, 2, 3, 4]`, `[1, 2, 3, 4]`, `[1, 2, 3, 5]`) |
| 06 Memory concepts | same reference, list copy, integer rebinding (`100 100` → `100 200`), string rebinding, `id()` of two names for one string |
| 07 Object identity | `id()`, `==` is `True` but `is` is `False` for equal lists, same-object lists, `id` changes when `100` becomes `200` |
| 08 Garbage collection | reference example, `del`, `gc.isenabled()` → `True`, `gc.collect()` → `0` |

## How to Run

```
cd code/phase_01_python_thinking_logic_building/01_variables_memory_model
python 02_object_references/01_shared_shopping_cart.py
```

## Things to Know About These Files

- **`05_mutable_vs_immutable/03_tuple_immutable.py` crashes.** The line `coordinates[0] = 50` is not commented out, so the script ends with `TypeError: 'tuple' object does not support item assignment` and the message "Tuple cannot be modified" never prints. Comment the line out, or wrap it in `try / except TypeError as error: print(error)`.
- **`02_string_immutable.py` shows rebinding, not immutability.** `name = name + " Programming"` makes a new string and rebinds the name, so it looks like the string changed. The real proof is `name[0] = "J"`, which raises `TypeError`, and `id(name)` before and after.
- **`03_integer_memory.py` and `04_string_memory.py`** also only rebind a name (`100 100` → `100 200`). Print `id()` before and after to show a new object.
- **`04_user_input_conversion.py` does not call `input()`.** It converts a fixed string `"28"`.
- **`01_reference_counting.py` prints the data but never a count.** Use `sys.getrefcount(data)`. It reads one higher than you expect, because passing the object as an argument adds a temporary reference.
- **`02_del_keyword.py` says "deleted successfully" without proof.** `del` removes the **name**, not the object. After it, using the name raises `NameError`.
- **`04_gc_collect.py` prints `Objects Collected: 0`.** No reference cycle exists, so there is nothing to collect. A cycle (`a = []; b = [a]; a.append(b)`, then `del a, b`) gives a non-zero number.
- **`id()` values change on every run** (for example `140117528269888`). Never hard-code them.
- **`.copy()` is a shallow copy.** It is fine for flat lists. With nested lists the inner lists are still shared (`copy.deepcopy` copies everything).
- `02_object_references/04_reference_vs_copy.py`, `05_mutable_vs_immutable/05_copy_vs_reference.py` and `06_memory_concepts/02_list_copy.py` repeat the same idea.
- Never use `is` to compare values. The correct use is `is None`.

## Skills After This Topic

- Predict the output of code that shares, copies or changes objects
- Tell mutation from rebinding
- Identify mutable and immutable objects
- Use `id()`, `is` and `==` correctly
- Explain how Python frees memory