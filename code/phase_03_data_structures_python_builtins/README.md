# Phase 3 - Data Structures and Python Built-ins

## Overview

Data structures decide how you store and process data. This phase covers Python's four core containers, **lists, tuples, dictionaries and sets**, and the `collections` module (`Counter`, `defaultdict`, `deque`, `namedtuple`). It ends each topic with interview-style problems and real-world examples.

## What You Will Learn

- Lists: creation, indexing, methods, traversal, searching, sorting, copying, nested lists, comprehensions
- Tuples: creation, the single-element tuple, packing and unpacking, nested tuples, tuple vs list
- Dictionaries: access with `[]` and `get()`, update, delete, iteration, nested data, comprehensions, hashing
- Sets: uniqueness, add / remove, set math (union, intersection, difference), `frozenset`
- `Counter`, `defaultdict`, `deque`, `namedtuple`
- Mutability, hashability, shallow vs deep copy
- Time complexity of the main operations
- Choosing the right structure for a problem

## Folder Structure

```
phase_03_data_structures_python_builtins/
├── 01_lists_everything/
│   ├── 01_list_creation_access_indexing.py
│   ├── 02_list_operations_methods.py
│   ├── 03_list_traversal_search_sort.py
│   ├── 04_list_copy_nested_memory.py
│   └── 05_list_comprehension_interview.py
├── 02_tuples_everything/
│   ├── 01_tuple_creation_access.py
│   ├── 02_tuple_operations_unpacking.py
│   ├── 03_nested_tuple_methods.py
│   ├── 04_tuple_vs_list_memory.py
│   └── 05_tuple_interview_examples.py
├── 03_dictionaries_everything/
│   ├── 01_dictionary_creation_access.py
│   ├── 02_dictionary_update_delete_methods.py
│   ├── 03_dictionary_iteration_nested.py
│   ├── 04_dictionary_comprehension_hashing.py
│   └── 05_dictionary_interview_examples.py
├── 04_sets_everything/
│   ├── 01_set_creation_operations.py
│   ├── 02_set_add_remove_methods.py
│   ├── 03_set_mathematical_operations.py
│   ├── 04_frozenset_hashing_complexity.py
│   └── 05_set_interview_examples.py
├── 05_collections_module/
│   ├── 01_counter_complete.py
│   ├── 02_defaultdict_complete.py
│   ├── 03_deque_complete.py
│   ├── 04_namedtuple_complete.py
│   └── 05_collections_real_world_examples.py
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## What Is In Each Folder

| Folder | Examples |
|---|---|
| 01 Lists | `[]`, mixed types, indexing, `append` / `insert` / `extend` / `remove` / `pop` / `clear`, `enumerate`, `index`, `count`, `sort` vs `sorted`, `reverse`, assignment vs `copy()` vs slice vs `deepcopy`, list comprehensions, Celsius to Fahrenheit |
| 02 Tuples | `()`, `(10)` vs `(10,)`, slicing, packing / unpacking, swap, `*middle`, nested tuples, `count` / `index`, list vs tuple (size, speed, hashing), returning several values, sorting tuples, `enumerate`, `zip` |
| 03 Dictionaries | `{}`, `dict(...)`, `[]` vs `get()`, `keys` / `values` / `items`, valid key types, duplicate keys, `update`, `setdefault`, `pop`, `popitem`, `del`, `fromkeys`, nested dictionaries, dictionary comprehension, hashing, frequency, `max(..., key=...)`, `\|`, sorting, inverting, grouping |
| 04 Sets | `set()`, `{}` trap, duplicates, `add` / `update` / `remove` / `discard` / `pop`, union `\|`, intersection `&`, difference `-`, symmetric difference `^`, subset / superset / disjoint, `frozenset`, interview problems |
| 05 Collections | `Counter` (`update`, `subtract`, `elements`, `most_common`, `total`, arithmetic), `defaultdict` (`int`, `list`, `set`, nested), `deque` (`appendleft`, `popleft`, `rotate`, `maxlen`), `namedtuple` (`_make`, `_asdict`, `_replace`), real-world systems |

## Expected Results of Some Examples

| Example | Output |
|---|---|
| `[10, 20, 30]` after append 40, insert 15 at 1, extend 50 and 60, remove 20, pop | `[10, 15, 30, 40, 50]` (pop returns `60`) |
| `[50, 20, 40, 10, 30]` sorted ascending / descending | `[10, 20, 30, 40, 50]` / `[50, 40, 30, 20, 10]` |
| Celsius `[0, 20, 30]` to Fahrenheit | `[32.0, 68.0, 86.0]` |
| `first, *middle, last = (10, 20, 30, 40, 50)` | `10`, `[20, 30, 40]`, `50` |
| marks `(85, 92, 78, 95, 88)`: max / min / sum / average | `95`, `78`, `438`, `87.6` |
| `max(employees, key=employees.get)` for Alice 75000, Bob 90000, Chris 82000, David 95000 | `David` |
| `Counter("MISSISSIPPI")` | `Counter({'I': 4, 'S': 4, 'P': 2, 'M': 1})` |
| `Counter("programming").most_common(3)` | `[('r', 2), ('g', 2), ('m', 2)]` |
| `deque([1, 2, 3, 4, 5]).rotate(2)` | `deque([4, 5, 1, 2, 3])` |
| moving average of `[10, 20, 30, 40, 50]`, window 3 | `20.0`, `30.0`, `40.0` |
| BFS order of the small graph | `A B C D E` |

## How to Run

```
cd code/phase_03_data_structures_python_builtins/01_lists_everything
python 01_list_creation_access_indexing.py
```

## Things to Know About These Files

- **Dictionary keys `1` and `True` are the same key.** In the "Valid Dictionary Keys" example the entry `1: "Integer Key"` is silently replaced by `True: "Boolean Key"`. The dictionary prints as `{1: 'Boolean Key', 3.14: 'Float Key', 'Python': 'String Key', (10, 20): 'Tuple Key'}`. `1 == True` and `hash(1) == hash(True)`, so Python treats them as one key.
- **The tuple speed test is misleading.** The file compares `[i for i in range(100000)]` with `tuple(i for i in range(100000))`. The tuple version goes through a generator and is **slower** (about 0.004 s vs 0.003 s on my run), although the text says "tuples are usually faster to create". Tuples are faster when you write a **constant** tuple literal: `(1, 2, 3, 4)` is built once at compile time. Use `timeit` for fair measurements.
- **Memory:** a 4-item list is 88 bytes and a tuple 72 bytes (`sys.getsizeof`). A `namedtuple` has the **same** size as a plain tuple (64 bytes for 3 items). Its memory advantage is against a normal class instance (about 344 bytes with `__dict__` in my test).
- **"LRU Cache Concept" is not an LRU cache.** `deque(maxlen=3)` only drops the **oldest inserted** item (a fixed-size FIFO buffer). A real LRU moves an item to the front when it is used (`collections.OrderedDict.move_to_end` or `functools.lru_cache`).
- **Set printing order changes between runs.** Sets of strings (unique characters, students, skills) can print in any order, because string hashes are randomized for each run. `pop()` removes an arbitrary element. Use `sorted(...)` for stable output.
- **`list(set(numbers))` removes duplicates but does not keep the order.** Use `list(dict.fromkeys(numbers))` to keep the first-seen order.
- **`[value for value in list1 if value in list2]`** is O(n × m). Use a set for `list2` or `set(list1) & set(list2)`.
- **`deque.extendleft([1, 2, 3])`** adds items one by one on the left, so the result is `deque([3, 2, 1, 4, 5, 6])` (reversed).
- **`Counter(marks)` with a dictionary** uses the values as counts. It does not count the dictionary's items.
- **Version notes:** `dict | dict` needs Python 3.9+, `Counter.total()` needs 3.10+.
- Variables are reused between sections (for example `students`, `employee`, `numbers`). A loop variable can overwrite an earlier dictionary of the same name.

## Skills After This Phase

- Choose between list, tuple, dictionary, set, `deque` and `Counter`
- Use the main methods of each structure correctly
- Avoid copy, mutability and hashing mistakes
- Solve common frequency, grouping, duplicate and set-math problems
- Estimate the time complexity of common operations