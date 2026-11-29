# Phase 10 - Functional Programming

## Overview

Python's built-in tools `map`, `filter`, `reduce`, `zip`, `enumerate`, `any`, `all` and `sorted` let you process data without writing loops by hand.

## What You Will Learn

- Apply, filter and combine data with `map`, `filter` and `reduce`
- Walk several lists together with `zip`, and number items with `enumerate`
- Check conditions with `any` and `all`, and know what they do on an empty list
- Sort anything with `sorted` and `key=`
- Know that `map`, `filter` and `zip` are **lazy** and can be used only once
- Choose between these tools and a list comprehension

## Folder Structure

```
phase_10_functional_programming/
├── 01_map_function/
├── 02_filter_function/
├── 03_reduce_function/
├── 04_zip_function/
├── 05_enumerate_function/
├── 06_any_function/
├── 07_all_function/
├── 08_sorted_function/
├── 09_key_functions/
├── 10_higher_order_functions/
├── 11_functional_programming_real_world_problems/
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## Files

| # | Tool | One-line idea | Trap shown in the file |
|---|---|---|---|
| 01 | `map` | change every item | lazy: usable once |
| 02 | `filter` | keep some items | `filter(None, ...)` also removes `0` and `False` |
| 03 | `reduce` | combine into one value | empty list needs a start value |
| 04 | `zip` | walk lists together | stops at the shortest; `strict=True` |
| 05 | `enumerate` | index + item | replaces `range(len(x))` |
| 06 | `any` | at least one true | `any([])` is `False`; generator short-circuits |
| 07 | `all` | every one true | `all([])` is `True` |
| 08 | `sorted` | new sorted list | `.sort()` returns `None`; stable |
| 09 | `key=` | sort by a computed value | multi-key sort with a tuple |
| 10 | higher-order | functions as values | closures, decorators, `partial`, `lru_cache` |
| 11 | real world | combine the tools | comprehension is often clearer |

## How to Run

```
cd code/phase_10_functional_programming/02_filter_function
python 02_filter_function_complete.py
```

It prints `filter(): all checks passed`. If a check fails, Python shows the exact `assert` line. Requires Python 3.10+ (`zip(strict=True)` in file 04).

## How to Study Each File

1. Read the one-line idea at the top.
2. Cover the code and write each function from its name and the asserts.
3. Run the file and fix any failing.
4. Add two inputs of your own, one for an empty input.
5. Rewrite one `map` or `filter` as a list comprehension and compare.

## Skills After This Phase

- Process data in one expression instead of a hand-written loop
- Avoid the lazy-iterator and empty-list traps
- Sort by one or many keys
- Write and explain a closure and a decorator
- Decide when a comprehension is better than `map` / `filter`