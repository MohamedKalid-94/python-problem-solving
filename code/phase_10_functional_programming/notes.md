# Notes - Functional Programming

## Quick Chooser

| I want to... | Use |
|---|---|
| change every item | `map` or `[f(x) for x in items]` |
| keep some items | `filter` or `[x for x in items if cond]` |
| one value from many | `sum`, `max`, `min`, `" ".join`; `reduce` only when nothing else fits |
| walk lists together | `zip` |
| need the index | `enumerate` |
| is there at least one? | `any` |
| are they all ok? | `all` |
| sorted copy | `sorted(items, key=...)` |

## 1. map(function, items)

```python
list(map(square, [1, 2, 3]))                 # [1, 4, 9]
list(map(lambda x, y: x + y, [1, 2], [10, 20]))   # [11, 22]  (one item from each list)
list(map(int, ["1", "2"]))                   # [1, 2]
```

- Pass the function, do not call it: `map(square, ...)`, not `map(square(), ...)`.
- It returns a **lazy iterator**. It is used up after one pass:

```python
m = map(square, [1, 2, 3])
list(m)    # [1, 4, 9]
list(m)    # []   <- already used
```

- A comprehension `[square(n) for n in numbers]` gives the same result and is usually easier to read.

## 2. filter(function, items)

```python
list(filter(lambda n: n > 20, [10, 25, 30]))     # [25, 30]
list(filter(None, [0, "", None, "AI", [], 5]))   # ['AI', 5]
```

- `filter(None, items)` keeps only **truthy** items. It also removes `0`, `False` and `""`. To remove only `None`, use `filter(lambda x: x is not None, items)`.
- Lazy and one-use, like `map`.

## 3. reduce(function, items, start)

```python
from functools import reduce
reduce(lambda total, n: total + n, [1, 2, 3], 0)     # ((0+1)+2)+3 = 6
```

- It must be imported from `functools`.
- **Always give a start value.** `reduce(f, [])` without one raises `TypeError`.
- Real code usually has a clearer tool: `sum`, `max`, `min`, `math.prod`, `" ".join(words)`, `collections.Counter`.
- Joining strings with `reduce(lambda a, b: a + " " + b, words)` is slower than `" ".join(words)`.

## 4. zip

```python
list(zip(["a", "b"], [1, 2]))            # [('a', 1), ('b', 2)]
dict(zip(keys, values))                  # build a dictionary
names, marks = zip(*pairs)               # "unzip"
[list(row) for row in zip(*matrix)]      # transpose a matrix
```

- Stops at the **shortest** input without warning.
- `zip(a, b, strict=True)` (Python 3.10+) raises `ValueError` if the lengths differ.
- `itertools.zip_longest(a, b, fillvalue=0)` continues to the longest.
- `zip(numbers, numbers[1:])` gives neighbouring pairs.

## 5. enumerate

```python
for index, item in enumerate(items, start=1):
    ...
```

- Cleaner than `range(len(items))`.
- `enumerate(data.items())` needs `for i, (key, value) in ...`.
- `max(enumerate(numbers), key=lambda p: p[1])` gives the index of the maximum.

## 6. any / all

| Call | Meaning | On an empty list |
|---|---|---|
| `any(items)` | at least one is truthy | `False` |
| `all(items)` | every one is truthy | **`True`** |

- They work on truthiness: `all([10, 0])` is `False` because `0` is falsy.
- Use a **generator expression** `any(x > 2 for x in data)`. It stops at the first `True`. A list `any([x > 2 for x in data])` builds the whole list first.
- `all(a <= b for a, b in zip(n, n[1:]))` checks that a list is sorted.
- `all(record.values())` checks that no field is empty.

## 7. sorted

```python
sorted(numbers)                       # new list, original unchanged
sorted(numbers, reverse=True)
numbers.sort()                        # in place, returns None
sorted(words, key=str.lower)          # ignore case
sorted(data.items(), key=lambda p: p[1], reverse=True)   # dict by value
```

- Works on any iterable and always returns a **list**.
- **Stable:** items with equal keys keep their original order.
- Uppercase letters sort before lowercase (`"Cherry" < "apple"`). Use `key=str.lower` to ignore case.
- Time O(n log n).

## 8. key functions

```python
sorted(words, key=len)
sorted(employees, key=lambda e: (-e["salary"], e["name"]))    # salary high -> low, then name
min(words, key=len); max(people, key=attrgetter("age"), default=None)
```

- `key` runs once per item and the result decides the order.
- A **tuple** key sorts by several fields. Use `-value` to reverse a number inside the tuple.
- `operator.itemgetter("marks")` and `attrgetter("age")` are faster and clearer than lambdas.
- `default=` stops `min` / `max` from raising on an empty input.

## 9. Higher-Order Functions

| Idea | Example |
|---|---|
| function as argument | `calculate(add, 10, 5)` |
| function returned (closure) | `double = multiplier(2)` remembers `factor` |
| callback | `run_task(callback)` |
| decorator | `@count_calls` wraps a function and adds behavior |
| `functools.partial` | `partial(multiply, 5)` fixes the first argument |
| `functools.lru_cache` | remembers results, `fibonacci(80)` is instant |

A decorator:

```python
def count_calls(function):
    @wraps(function)               # keeps __name__ and __doc__
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return function(*args, **kwargs)
    wrapper.calls = 0
    return wrapper
```

`@count_calls` above `def greet` means `greet = count_calls(greet)`.

## 10. Comprehension or map / filter?

```python
[n ** 2 for n in numbers if n % 2 == 0]
list(map(lambda n: n ** 2, filter(lambda n: n % 2 == 0, numbers)))
```

Same result. The comprehension is usually easier to read. Use `map` / `filter` when you already have a named function (`map(int, texts)`), and use a generator expression when the data is large and you want it lazy.

## Complexity

| Tool | Time | Space |
|---|---|---|
| `map`, `filter`, `zip`, `enumerate` (lazy) | O(n) | O(1) |
| `list(map(...))` | O(n) | O(n) |
| `reduce` | O(n) | O(1) |
| `any`, `all` | O(n), stop early | O(1) |
| `sorted` | O(n log n) | O(n) |

## Quick Revision

- `map` / `filter` / `zip` / `enumerate` are lazy and one-use. Wrap in `list()`.
- `reduce` needs a start value. Prefer `sum`, `max`, `join`.
- `any([])` is `False`, `all([])` is `True`.
- `sorted` returns a new list and is stable. `.sort()` returns `None`.
- `key=` with a tuple sorts by many fields.
- Closures remember values. Decorators wrap functions. `lru_cache` remembers results.