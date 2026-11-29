# Topic 01 - Variables & Memory Model

## Overview

This topic builds the foundation of Python: how variables, objects, references and memory actually work. Everything later (loops, functions, OOP, algorithms) depends on this mental model.

## What You Will Learn

- Variables as names that refer to objects
- Object references and shared objects
- Assignment, multiple assignment and unpacking
- Dynamic typing
- Mutable vs immutable objects
- Copy vs reference
- Object identity with `id()`, `==` and `is`
- Reference counting and garbage collection

## Learning Flow

Variables → Object References → Assignment → Dynamic Typing → Mutable vs Immutable → Memory Concepts → Object Identity → Garbage Collection

## Folder Structure

```
01_variables_memory_model/
├── 01_variables/
├── 02_object_references/
├── 03_assignment/
├── 04_dynamic_typing/
├── 05_mutable_vs_immutable/
├── 06_memory_concepts/
├── 07_object_identity/
├── 08_garbage_collection/
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## Steps

### 1. Variables (`01_variables/`)
Files: student info, employee salary, rectangle area, circle area.
Key idea: a variable is a name that refers to an object.

```python
student_name = "Kalid"   # the name student_name refers to a str object
```

### 2. Object References (`02_object_references/`)
Files: shared shopping cart, team members, bank account, reference vs copy.
Key idea: mutating an object through one name is visible through every name that refers to it.

```python
cart_1 = cart
cart_2 = cart            # one list, three names
```

### 3. Assignment (`03_assignment/`)
Files: swap numbers, multiple assignment, tuple unpacking, reassignment.

```python
a, b = b, a              # swap in one statement
x = y = 0                # chained assignment
name, age = ("Kalid", 28)
first, *rest = [1, 2, 3, 4]
```

### 4. Dynamic Typing (`04_dynamic_typing/`)
Files: change data type, type checking, type conversion, user input conversion.
Key idea: types belong to objects, not names. A name can be rebound to an object of any type.

### 5. Mutable vs Immutable (`05_mutable_vs_immutable/`)
Files: list, string, tuple, dictionary, copy vs reference.
- Mutable: list, dict, set
- Immutable: int, float, str, tuple, bool

### 6. Memory Concepts (`06_memory_concepts/`)
Files: same reference, list copy, integer memory, string memory, memory visualization.

```
Reference:  name_a ─┐
                    ├──► [one object]
            name_b ─┘

Copy:       name_a ───► [object 1]
            name_b ───► [object 2]
```

### 7. Object Identity (`07_object_identity/`)
Files: `id()`, `is` vs `==`, identity examples, identity practice.
- `==` compares values
- `is` compares identity (same object)

### 8. Garbage Collection (`08_garbage_collection/`)
Files: reference counting, `del`, `gc` module, `gc.collect()`.
- CPython frees an object when its reference count reaches 0.
- The cyclic garbage collector handles reference cycles.

## How to Run

From the repository root:

```
python code/phase_01_python_thinking_logic_building/01_variables_memory_model/01_variables/01_student_info.py
```

Or `cd` into the topic folder and run:

```
python 01_variables/01_student_info.py
```

## Notes

- `id()` values are different on every run. Do not hard-code them.
- Never use `is` to compare values (use `==`). The one correct use is `is None`.

## Skills After This Topic

- Predict the output of code that shares or copies objects
- Tell mutation apart from rebinding
- Identify mutable and immutable objects
- Debug reference-related bugs
- Explain Python memory management in interviews