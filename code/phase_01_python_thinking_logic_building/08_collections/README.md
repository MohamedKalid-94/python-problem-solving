# Topic 08 - Collections

## Overview

Collections store many values in one variable. This topic is a beginner tour of Python's four main collections: **lists**, **tuples**, **sets** and **dictionaries**, followed by nested collections and four small collection programs (frequency counter, duplicate removal, student record system, inventory, contact book).

Phase 3 goes deeper into the same structures (methods, hashing, complexity, `collections` module).

## What You Will Learn

- Lists: creating, indexing, slicing, changing, adding, removing
- Traversing and searching lists, `sort()` vs `sorted()`, `reverse()`
- Copying lists and the shallow vs deep copy problem
- Tuples: creation, indexing, unpacking, methods
- Sets: unique values, add / remove, union, intersection, difference
- Dictionaries: key-value pairs, access, update, methods
- Nested collections (list of lists, list of dictionaries, dictionary of lists, nested dictionaries)
- Collection patterns: frequency counter, remove duplicates, record systems

## Folder Structure

```
08_collections/
├── 01_lists/                    (4 scripts)
├── 02_list_operations/          (4)
├── 03_list_traversal/           (4)
├── 04_list_searching_sorting/   (4)
├── 05_list_copying/             (4)
├── 06_tuples/                   (4)
├── 07_sets/                     (4)
├── 08_dictionaries/             (4)
├── 09_nested_collections/       (4)
├── 10_collection_patterns/      (5)
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## What Each Subfolder Shows

| Subfolder | Scripts |
|---|---|
| 01 Lists | create a list, access elements, indexing (positive and negative), slicing (`[:3]`, `[2:5]`, `[4:]`, `[::-1]`, `[::2]`) |
| 02 List operations | `append`, `insert`, `extend` and `+`, `remove`, `pop`, `clear`, update an element |
| 03 List traversal | `for`, `while`, `enumerate`, nested lists |
| 04 Searching / sorting | `in`, `index`, `count`, `sort()` vs `sorted()`, `reverse()` |
| 05 List copying | assignment, `copy()`, slice copy, shallow vs deep copy |
| 06 Tuples | create, indexing, unpacking, `count`, `index` |
| 07 Sets | create, `add` / `remove`, union / intersection / difference / symmetric difference, set methods |
| 08 Dictionaries | create, access with `[]` and `get`, update, methods (`keys`, `values`, `items`, `pop`, `clear`) |
| 09 Nested collections | nested lists (`matrix[1][2]`), list of dictionaries, dictionary of lists, nested dictionary |
| 10 Patterns | frequency counter `{1: 1, 2: 2, 3: 3, 4: 1}`, remove duplicates, student record system, inventory management, contact book (reads input) |

## How to Run

```
cd code/phase_01_python_thinking_logic_building/08_collections/01_lists
python 01_create_list.py
```

## Things to Know About These Files

- **Set output order is not fixed.** Sets have no order, so a printed set (`{40, 10, 20, 30}`) can look different from one run to the next. Use `sorted(my_set)` when you need a stable order.
- **`list(set(numbers))` removes duplicates but does not keep the order.** `list(dict.fromkeys(numbers))` keeps it.
- **`remove()` raises `ValueError` when the item is missing.** `pop()` on an empty list raises `IndexError`, and `pop()` without an index removes the **last** item.
- **Shallow copy shares inner lists.** In `04_deep_vs_shallow.py`, changing `original[0][0]` also changes the shallow copy but not the deep copy.
- **Dictionary access:** `student["grade"]` raises `KeyError` for a missing key. `student.get("grade", "Not Found")` returns a default.
- **The contact book script uses `input()`**, so it waits for you to type.
- **`sort()` changes the list and returns `None`.** `sorted()` returns a new list and leaves the original.
- **A single-item tuple needs a comma:** `(100,)`. `(100)` is just the number.
- **`{}` is an empty dictionary.** Use `set()` for an empty set.
- Several scripts reuse the same variable names (`numbers`, `student`) in different sections. A later assignment replaces the earlier value.

## Skills After This Topic

- Choose between a list, tuple, set and dictionary
- Add, remove, search, sort and copy lists safely
- Read and update dictionaries
- Handle nested data
- Solve small counting and record-keeping problems