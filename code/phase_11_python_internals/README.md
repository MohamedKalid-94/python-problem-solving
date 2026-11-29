# Phase 11 - Python Internals

## Overview

This phase explains what Python does behind the scenes: how names point to objects, why copies surprise people, what hashing does for dictionaries, how scope lookup works, and how memory is managed.

## What You Will Learn

- Names vs objects, `id`, reference counting and the cycle collector
- What `sys.getsizeof` really measures (and what it does not)
- How passing arguments works: mutation vs rebinding
- Assignment vs shallow copy vs deep copy, and when each is right
- Mutable vs immutable objects and the two classic bugs (mutable default, `[[0] * 3] * 3`)
- Hashing: why dictionary keys must be hashable, collisions, hash randomization
- `==` vs `is`, small-int cache and string interning
- LEGB scope, `global`, `nonlocal`, closures, `UnboundLocalError`, late binding
- `__slots__`, list over-allocation, bytecode with `dis`, memory measurement with `tracemalloc`

## Folder Structure

```
phase_11_python_internals/
├── 01_memory_model/
├── 02_references/
├── 03_copy/
├── 04_deep_copy/
├── 05_shallow_copy/
├── 06_mutable_objects/
├── 07_immutable_objects/
├── 08_hashing/
├── 09_identity/
├── 10_namespaces/
├── 11_python_internals_real_world_problems/
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## Files

| # | Topic | Key idea | Trap shown in the file |
|---|---|---|---|
| 01 | Memory model | names point to objects | `getsizeof` is shallow; cycles need `gc` |
| 02 | References | assignment never copies | rebinding inside a function does not change the caller |
| 03 | Copy | assignment vs shallow vs deep | nested objects are shared by shallow copies |
| 04 | Deep copy | copy everything | handles shared items and self-references |
| 05 | Shallow copy | copy only the outer layer | changing a nested item changes the original; speed measured |
| 06 | Mutable | change in place | mutable default argument, shared grid rows |
| 07 | Immutable | cannot change | tuple holding a list is mutable inside and unhashable |
| 08 | Hashing | hash + `==` find the slot | `hash(-1) == hash(-2)`, random str hashes, mutable hash |
| 09 | Identity | `is` vs `==` | small-int cache, interning, `== None` can lie |
| 10 | Namespaces | LEGB lookup | `UnboundLocalError`, late-binding lambdas |
| 11 | Real world | the bugs in production | `hash()` as cache key, shared config, mutable default |

## How to Run

```
cd code/phase_11_python_internals/08_hashing
python 08_hashing_complete.py
```

## How to Study Each File

1. Read the docstring at the top (the rule in two lines).
2. Before running, predict what expects.
3. Run it. Fix any prediction you got wrong and write down why.
4. Change one value and see which breaks.
5. Explain the file out loud in 30 seconds.

## Skills After This Phase

- Predict the output of code that shares, copies or mutates objects
- Choose between assignment, shallow copy and deep copy
- Avoid mutable default arguments and shared-row grids
- Write correct `__eq__` and `__hash__`
- Explain LEGB, closures and `UnboundLocalError`
- Explain how CPython frees memory and measure it