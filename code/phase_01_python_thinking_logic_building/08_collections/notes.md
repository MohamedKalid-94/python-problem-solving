# Notes - Collections

## Quick Chooser

| Need | Use |
|---|---|
| ordered, changeable items | `list` `[1, 2, 3]` |
| fixed items that must not change | `tuple` `(1, 2, 3)` |
| unique items, fast "is it there?" | `set` `{1, 2, 3}` |
| look up a value by a key | `dict` `{"name": "Alice"}` |

## 1. Lists

```python
numbers = [10, 20, 30, 40, 50]
numbers[0]       # 10
numbers[-1]      # 50
numbers[1] = 99  # lists are mutable
len(numbers)
```

### Slicing

`list[start:stop:step]` (the stop is not included).

| Slice | Meaning |
|---|---|
| `numbers[:3]` | first three |
| `numbers[2:5]` | items at index 2, 3, 4 |
| `numbers[4:]` | from index 4 to the end |
| `numbers[::-1]` | reversed |
| `numbers[::2]` | every second item |

## 2. List Operations

| Method | Does | Notes |
|---|---|---|
| `append(x)` | add at the end | |
| `insert(i, x)` | add at index `i` | |
| `extend(items)` or `a + b` | add many / join two lists | |
| `remove(x)` | remove the first `x` | `ValueError` if missing |
| `pop()` / `pop(i)` | remove and return the last / index `i` item | `IndexError` if empty |
| `clear()` | remove everything | |
| `numbers[i] = value` | update | |

```python
fruits = ["Apple", "Banana"]
fruits.insert(1, "Mango")     # ['Apple', 'Mango', 'Banana']
```

## 3. Traversal

```python
for item in numbers: ...
for index, value in enumerate(numbers): ...
index = 0
while index < len(numbers): ...; index += 1
for row in matrix:                 # nested list
    for value in row: ...
```

## 4. Searching and Sorting

```python
40 in numbers            # True / False
numbers.index(30)        # position (ValueError if missing)
numbers.count(20)        # how many
numbers.sort()           # in place, returns None
numbers.sort(reverse=True)
sorted(numbers)          # new list, original unchanged
numbers.reverse()        # in place
```

- `sort()` changes the list and returns `None`. `sorted()` returns a new list.
- `in` on a list scans the items (O(n)).

## 5. Copying Lists

| Way | Result |
|---|---|
| `b = a` | the **same** list (a change shows in both) |
| `a.copy()` / `a[:]` / `list(a)` | shallow copy: a new outer list |
| `copy.deepcopy(a)` | deep copy: everything new |

```python
original = [[1, 2], [3, 4]]
shallow = original.copy()
deep = copy.deepcopy(original)
original[0][0] = 100
# original -> [[100, 2], [3, 4]]
# shallow  -> [[100, 2], [3, 4]]   (inner list is shared)
# deep     -> [[1, 2], [3, 4]]     (independent)
```

- A shallow copy is fine for lists of numbers or strings. Use a deep copy for nested lists.
- `a is b` tells you if two names refer to the same object.

## 6. Tuples

```python
point = (10, 20, 30)
single = (100,)            # the comma matters
point[0]                   # 10
name, age, course = ("Kalid", 25, "Python")      # unpacking
point.count(20), point.index(30)
```

- A tuple is **immutable**: `point[0] = 5` raises `TypeError`.
- Use tuples for fixed records (coordinates, a row of data) and as dictionary keys.
- Only `count` and `index` exist as methods.

## 7. Sets

```python
numbers = {10, 20, 30, 40}
numbers.add(50)
numbers.remove(20)          # KeyError if missing
numbers.discard(99)         # no error if missing
10 in numbers               # True (fast)
```

| Operation | Operator | Method |
|---|---|---|
| union | `a \| b` | `a.union(b)` |
| intersection | `a & b` | `a.intersection(b)` |
| difference | `a - b` | `a.difference(b)` |
| symmetric difference | `a ^ b` | `a.symmetric_difference(b)` |

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
a | b      # {1, 2, 3, 4, 5, 6}
a & b      # {3, 4}
a - b      # {1, 2}
a ^ b      # {1, 2, 5, 6}
```

- A set keeps only **unique** values and has **no order** and no indexing.
- The printed order can change between runs. Use `sorted(...)`.
- `set()` is an empty set. `{}` is an empty dictionary.

## 8. Dictionaries

```python
student = {"name": "Alice", "age": 22}
student["name"]                       # Alice (KeyError if missing)
student.get("grade", "Not Found")     # safe access with a default
student["age"] = 26                   # update
student["course"] = "Python"          # add
del student["age"]                    # delete
```

| Method | Does |
|---|---|
| `keys()`, `values()`, `items()` | views to loop over |
| `pop(key)` | remove and return a value |
| `clear()` | remove everything |
| `update(other)` | add or overwrite many keys |

```python
for key, value in student.items():
    print(key, value)
```

- Keys are unique and must be immutable (strings, numbers, tuples). Values can be anything.
- A dictionary keeps the insertion order (Python 3.7+).
- `"name" in student` checks the **keys**.

## 9. Nested Collections

| Structure | Example | Access |
|---|---|---|
| list of lists | `matrix = [[1, 2, 3], [4, 5, 6]]` | `matrix[1][2]` → `6` |
| list of dictionaries | `[{"name": "Alice"}, {"name": "Bob"}]` | `students[0]["name"]` |
| dictionary of lists | `{"Python": ["Alice", "Bob"]}` | `courses["Python"][0]` |
| nested dictionary | `{"emp1": {"name": "Alice", "salary": 60000}}` | `data["emp1"]["salary"]` |

- Loop level by level with nested `for` loops.
- Access with several brackets, one per level.

## 10. Collection Patterns

### Frequency counter

```python
frequency = {}
for number in [1, 2, 2, 3, 3, 3, 4]:
    frequency[number] = frequency.get(number, 0) + 1
# {1: 1, 2: 2, 3: 3, 4: 1}
```

### Remove duplicates

```python
unique = list(set(numbers))               # order not guaranteed
unique = list(dict.fromkeys(numbers))     # keeps the first-seen order
```

### Record systems

- Student records: a list of dictionaries (`{"roll": 1, "name": "Alice"}`).
- Inventory: a dictionary of item → quantity (`inventory["Mouse"] += 5`).
- Contact book: a dictionary of name → phone, with `get(name, "Contact Not Found")`.

## Common Mistakes

| Mistake | Result |
|---|---|
| `b = a` and expecting a copy | both change |
| shallow copy of a nested list | inner lists shared |
| `remove()` for a missing item | `ValueError` |
| `d["missing"]` | `KeyError` (use `get`) |
| `(100)` instead of `(100,)` | an int, not a tuple |
| `{}` for an empty set | creates a dict |
| `sorted_list = numbers.sort()` | `None` |
| expecting set order | can change between runs |

## Quick Revision

- List: ordered, mutable. Tuple: ordered, immutable. Set: unique, unordered. Dict: key → value.
- Slice `[start:stop:step]`, stop excluded.
- `sort()` in place (returns `None`), `sorted()` new list.
- `.copy()` is shallow, `deepcopy` is deep.
- `get(key, default)` avoids `KeyError`.
- `a | b`, `a & b`, `a - b`, `a ^ b` for sets.
- `dict.get(key, 0) + 1` counts items.