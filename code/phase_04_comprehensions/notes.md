# Notes - Comprehensions

## 1. List Comprehension

```python
[expression for item in iterable]
[expression for item in iterable if condition]
```

```python
numbers = []
for i in range(1, 6):
    numbers.append(i)                # loop

numbers = [i for i in range(1, 6)]   # comprehension
```

| Goal | Example |
|---|---|
| copy / convert | `[char for char in "Python"]` → `['P', 'y', 't', 'h', 'o', 'n']` |
| transform | `[x * x for x in range(1, 11)]` |
| methods | `[language.upper() for language in languages]` |
| filter | `[n for n in range(1, 21) if n % 2 == 0]` |
| remove empty | `[name for name in names if name]` |
| tokens | `[word.lower() for word in sentence.split()]` |
| files | `[f for f in files if f.endswith(".py")]` |

- The loop variable does **not** leak outside the comprehension (Python 3).
- A comprehension always builds a **new** list in memory.

## 2. Filter (`if` after `for`) vs Expression (`if ... else` before `for`)

```python
[x for x in numbers if x % 2 == 0]               # FILTER: keeps some items (fewer items out)
["Even" if x % 2 == 0 else "Odd" for x in numbers]   # TRANSFORM: every item stays (same count out)
[x * 10 if x > 3 else x for x in numbers]        # replace values
[value if value is not None else 0 for value in values]   # fill missing values
```

| | Position | Needs `else`? | Output length |
|---|---|---|---|
| filter | after `for` | no | same or shorter |
| `if ... else` expression | before `for` | **yes** | same |

Both together: `[x * 2 if x > 3 else x for x in numbers if x % 2 == 0]`.

## 3. Several Conditions

```python
[x for x in range(1, 50) if x % 2 == 0 if x % 5 == 0]       # two ifs
[x for x in range(1, 50) if x % 2 == 0 and x % 5 == 0]      # same result: [10, 20, 30, 40]
```

- Chained `if`s and `and` behave the same. Use `and` / `or` for clearer code.
- Use `is not None` to remove only `None`. `if value` also removes `0`, `""` and `False`.
- `name.strip()` as the condition removes empty and whitespace-only strings.

## 4. Dictionary Comprehension

```python
{key_expression: value_expression for item in iterable}
{key: value for key, value in data.items() if condition}
```

| Goal | Example |
|---|---|
| build | `{x: x * x for x in range(1, 6)}` |
| index map | `{index: name for index, name in enumerate(names)}` |
| transform values | `{item: price * 0.9 for item, price in prices.items()}` |
| filter | `{name: score for name, score in marks.items() if score >= 50}` |
| swap | `{value: key for key, value in data.items()}` |
| from two lists | `{key: value for key, value in zip(keys, values)}` |
| lookup table | `{user["id"]: user["role"] for user in users}` |
| token ids | `{token: index for index, token in enumerate(tokens)}` |
| conditional value | `{x: "Even" if x % 2 == 0 else "Odd" for x in range(1, 6)}` |
| nested | `{name: {"marks": m, "status": "Pass" if m >= 50 else "Fail"} for name, m in students}` |

- If two items give the same key, the **last** one wins.
- Swapping keys and values loses data when values repeat.
- `dict(zip(keys, values))` is shorter than the comprehension when no change is needed.
- Character frequency: `{c: text.count(c) for c in set(text)}` works but is O(n × k). Use `Counter(text)`.

## 5. Set Comprehension

```python
{expression for item in iterable}
{expression for item in iterable if condition}
```

- A set keeps **unique** values, has **no order**, and `x in my_set` is O(1) on average.
- Remove duplicates: `{value for value in values}` (same as `set(values)`).
- Unique characters, extensions (`file.split(".")[-1]`), roles, topics, unique emails.
- Common values: `{x for x in set1 if x in set2}` (same as `set1 & set2`).
- Order of a set of strings changes between runs. Use `sorted(my_set)` for a stable result.
- `{}` is an empty **dict**, not an empty set. Use `set()`.

## 6. Nested Comprehensions

```python
[(row, col) for row in range(3) for col in range(3)]       # outer loop first
[[col for col in range(3)] for row in range(3)]            # a list of lists (matrix)
[value for row in matrix for value in row]                 # flatten
```

| Pattern | Example |
|---|---|
| matrix | `[[row * col for col in range(5)] for row in range(5)]` |
| flatten | `[item for row in matrix for item in row]` |
| Cartesian product | `[(c, s) for c in colors for s in sizes]` |
| nested data | `[s["name"] for group in students.values() for s in group]` |
| with filter | `[s["name"] for group in students.values() for s in group if s["marks"] >= 90]` |
| transform each cell | `[[pixel / 255 for pixel in row] for row in image]` |
| nested dict | `{d: {t: [] for t in teams} for d in departments}` |

- Read the loops **left to right** in the same order as nested `for` loops.
- A matrix must use a **nested** comprehension. `[[0] * 3] * 3` makes three references to the same row (phase 11).
- Two loops are fine. Three or more are usually better as a normal loop with names and comments.

## 7. Complexity

| | Time | Space |
|---|---|---|
| list / dict / set comprehension | O(n) | O(n) |
| two nested loops | O(n × m) | O(n × m) |
| `x in list` inside a comprehension | O(n) per check | - |
| `x in set` inside a comprehension | O(1) per check | - |

Filtering reduces the output size, but the whole input is still scanned.

## 8. When Not to Use a Comprehension

- When you need `print`, file writes or other **side effects**. Use a loop.
- When the logic needs several statements or comments.
- When it has more than two loops or conditions.
- When the data is huge and you only need one pass: use a **generator expression** `( ... )` (phase 9).

## Quick Revision

- `[expr for x in data if cond]`: `if` after `for` filters.
- `[a if cond else b for x in data]`: `if ... else` before `for` transforms.
- `{k: v for ...}` dictionary, `{x for ...}` set.
- Nested: outer loop first.
- Sets have no order. `{}` is a dict.
- Use a set for fast membership checks.
- Keep comprehensions short and readable.