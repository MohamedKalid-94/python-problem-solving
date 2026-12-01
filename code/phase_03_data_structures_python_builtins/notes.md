# Notes - Data Structures and Python Built-ins

## Quick Chooser

| I need... | Use |
|---|---|
| an ordered, changeable collection | `list` |
| a fixed record that must not change / a dictionary key | `tuple` |
| lookup by key | `dict` |
| unique values, fast membership, set math | `set` |
| counting items | `Counter` |
| grouping items under a key | `defaultdict(list)` |
| fast queue / sliding window / history | `deque` |
| a readable fixed record | `namedtuple` |

## 1. Lists

```python
numbers = [10, 20, 30, 40]
mixed = [100, "Python", True, 3.14]
numbers[0]      # 10
numbers[-1]     # 40 (last)
numbers[1] = 99 # lists are mutable
len(numbers)
```

| Method | Does | Notes |
|---|---|---|
| `append(x)` | add at the end | O(1) |
| `insert(i, x)` | add at index `i` | O(n) |
| `extend(items)` | add many | |
| `remove(x)` | remove the first `x` | `ValueError` if missing |
| `pop()` / `pop(i)` | remove and return | `IndexError` on an empty list; `pop(0)` is O(n) |
| `clear()` | empty the list | |
| `index(x)` / `count(x)` | position / how many | `index` raises `ValueError` if missing |
| `sort()` | sort **in place**, returns `None` | `reverse=True`, `key=` |
| `sorted(list)` | **new** sorted list | original unchanged |
| `reverse()` | reverse in place | |

- `x in numbers` is O(n).
- Traverse with `for item in numbers`, or `for index, value in enumerate(numbers)`.

### Copying lists

| Way | Result |
|---|---|
| `b = a` | **same** list (`a is b`) |
| `a.copy()`, `a[:]`, `list(a)` | shallow copy |
| `copy.deepcopy(a)` | deep copy |

```python
students = [["John", 90], ["David", 85]]
copy1 = students.copy()
copy1[0][1] = 95          # students[0][1] is 95 too: the inner lists are shared
```

- Shallow copy is safe for flat lists. For nested lists use `deepcopy` (phase 11).
- `id(a) == id(b)` shows whether two names point to the same object.

### List comprehension

```python
[n * n for n in numbers]
[n for n in numbers if n % 2 == 0]
["Even" if n % 2 == 0 else "Odd" for n in numbers]
[v for row in matrix for v in row]        # flatten
```

- Remove duplicates: `list(set(numbers))` loses the order. `list(dict.fromkeys(numbers))` keeps it.
- Common elements: `[v for v in list1 if v in list2]` is O(n × m). Use a set for `list2`.
- Celsius to Fahrenheit: `[(t * 9 / 5) + 32 for t in temperatures]` gives `[32.0, 68.0, 86.0]` for `[0, 20, 30]`.

## 2. Tuples

```python
point = (10, 20)
single = (10,)       # the comma makes the tuple
not_a_tuple = (10)   # just the int 10
```

- A tuple is **immutable**: `t[0] = 1` raises `TypeError`. It is ordered, allows duplicates, and supports indexing and slicing (`numbers[::-1]`).
- Methods: `count(x)`, `index(x)`.
- A tuple can **contain** mutable objects: `t = ([1], 2); t[0].append(9)` works. Such a tuple is **not hashable**.

| Feature | Example |
|---|---|
| packing | `person = "John", 25, "Engineer"` |
| unpacking | `name, age, course = student` |
| swap | `a, b = b, a` |
| extended unpacking | `first, *middle, last = (10, 20, 30, 40, 50)` |
| join / repeat | `t1 + t2`, `("Python",) * 5` |
| return several values | `return a + b, a - b, a * b` |
| loop with unpacking | `for emp_id, name, role in employees:` |
| sort by a field | `students.sort(key=lambda s: s[1])` |
| tuple as key | `seats[(1, 2)]` |

`enumerate(items)` yields `(index, item)` tuples and `zip(a, b)` yields tuples.

### Tuple vs list

| | list | tuple |
|---|---|---|
| mutable | yes | no |
| size (4 items) | 88 bytes | 72 bytes |
| hashable / dict key | no | yes (if all items are hashable) |
| typical use | collection that changes | fixed record, coordinates, dictionary key |

- A constant tuple literal is built once at compile time and is much faster than a list literal. Creating a tuple from a generator is **not** faster than a list comprehension. Measure with `timeit`.

## 3. Dictionaries

```python
student = {"id": 101, "name": "Alice"}
student["name"]            # KeyError if missing
student.get("grade")       # None
student.get("grade", "NA") # default
```

- Keys are unique and must be **hashable**. Values can be anything.
- Insertion order is kept (Python 3.7+). Lookup, insert, update and delete are O(1) on average.
- `in` checks **keys** only.
- A repeated key keeps the **last** value. `1` and `True` count as the same key, so `{1: "a", True: "b"}` is `{1: "b"}`.
- `{}` is an empty dict. Use `set()` for an empty set.

| Method | Does |
|---|---|
| `keys()`, `values()`, `items()` | views for iteration |
| `update(other)` | add / overwrite many keys |
| `setdefault(k, v)` | add only if the key is missing, returns the value |
| `pop(k, default)` | remove and return a value |
| `popitem()` | remove the **last inserted** pair |
| `del d[k]` | remove a key (`KeyError` if missing) |
| `clear()`, `copy()` | empty / shallow copy |
| `dict.fromkeys(keys, value)` | build from keys. A mutable `value` (like `[]`) is **shared** by all keys |
| `d1 \| d2` | merge (3.9+), the right side wins |

- Iterate: `for key in d`, `for value in d.values()`, `for key, value in d.items()`.
- Do not add or remove keys while looping over a dictionary (`RuntimeError`).
- Nested data: `company["IT"]["Manager"]`, a dictionary of lists (`classroom["Python"]`), a list of dictionaries (`employees[0]["name"]`).
- Comprehension: `{n: n ** 2 for n in range(1, 6)}`, with a filter `if salary >= 70000`.
- Swap keys and values: `{v: k for k, v in d.items()}` (loses data when values repeat).
- Highest value: `max(d, key=d.get)`. Sort by value: `dict(sorted(d.items(), key=lambda item: item[1]))`.
- Frequency: `freq[ch] = freq.get(ch, 0) + 1`.

### Hashing

- `hash(obj)` turns an object into an int. A dictionary or set uses it to find the slot, which is why lookup is fast.
- Hashable: `int`, `str`, `float`, `bool`, `tuple` of hashables, `frozenset`. Not hashable: `list`, `dict`, `set`.
- Equal objects must have equal hashes (that is why `1` and `True` collide).
- Hashes of strings change between runs (randomized).

## 4. Sets

```python
{10, 20, 30}          # unique, unordered, mutable
set([10, 20, 20])     # {10, 20}
set()                 # empty set
```

| Method | Does |
|---|---|
| `add(x)`, `update(items)` | add one / many |
| `remove(x)` | remove, `KeyError` if missing |
| `discard(x)` | remove, **no error** if missing |
| `pop()` | remove an **arbitrary** element |
| `clear()`, `copy()` | empty / copy |

| Operation | Operator | Method |
|---|---|---|
| union | `A \| B` | `union` |
| intersection | `A & B` | `intersection` |
| difference | `A - B` | `difference` |
| symmetric difference | `A ^ B` | `symmetric_difference` |
| subset / superset | `A <= B`, `A >= B` | `issubset`, `issuperset` |
| no common items | | `isdisjoint` |

- Membership `x in my_set` is O(1) on average. A set has no order and no indexing.
- Set items must be hashable. A list cannot be in a set. A `frozenset` can.
- Typical problems: remove duplicates, common elements, missing numbers (`set(range(1, 11)) - received`), duplicate detection with a `seen` set, common characters, permission checks (`required <= user_permissions`).

### frozenset

- An **immutable, hashable** set: `frozenset({"Read", "Write"})`.
- Use it as a dictionary key or as an element of another set (`roles[frozenset({"Read"})]`).

### Complexity

| Operation | list | dict / set |
|---|---|---|
| index / lookup by key | O(1) by index | O(1) average |
| `x in container` | O(n) | O(1) average |
| append / add | O(1) | O(1) average |
| insert / pop at front | O(n) | - |
| delete | O(n) | O(1) average |
| iteration | O(n) | O(n) |
| union / intersection | - | O(len(A) + len(B)) / O(min) |

## 5. collections

### Counter

```python
from collections import Counter
c = Counter("MISSISSIPPI")      # Counter({'I': 4, 'S': 4, 'P': 2, 'M': 1})
c["Z"]                          # 0 (missing keys give 0, no KeyError)
c.update("PI")                  # add counts
c.subtract("ana")               # subtract counts (can go to 0 or negative)
c.most_common(3)                # [('I', 4), ('S', 4), ...]
list(c.elements())              # repeats each key count times
c.total()                       # sum of counts (3.10+)
```

- `a + b` adds counts, `a - b` keeps only positive results, `a & b` takes the minimum, `a | b` the maximum.
- `Counter({"Math": 90})` uses the values as counts.

### defaultdict

```python
from collections import defaultdict
groups = defaultdict(list)
groups["IT"].append("Alice")        # no KeyError
count = defaultdict(int)
count["python"] += 1
```

- The argument is a factory (`int`, `list`, `set`, `str`, `lambda: "N/A"`, `lambda: defaultdict(list)`).
- **Reading a missing key creates it**: `d["x"]` adds `x` with the default. `"x" in d` does not.
- Convert with `dict(d)` when you are done.

### deque

```python
from collections import deque
q = deque([1, 2, 3])
q.append(4); q.appendleft(0)        # O(1) at both ends
q.pop(); q.popleft()                # O(1) at both ends
q.rotate(2)                         # deque([1, 2, 3, 4, 5]) -> deque([4, 5, 1, 2, 3])
deque(maxlen=3)                     # old items fall off automatically
```

- Use it as a queue (`append` + `popleft`) or a stack (`append` + `pop`). `list.pop(0)` is O(n).
- `extendleft([1, 2, 3])` reverses the order (`deque([3, 2, 1, ...])`).
- Sliding window and moving average: `window = deque(maxlen=3)`.
- BFS: `queue.popleft()`, then `queue.extend(graph[node])`, with a `visited` set.
- A `deque(maxlen=n)` is a fixed-size buffer. It is **not** an LRU cache.
- Indexing in the middle of a `deque` is O(n).

### namedtuple

```python
from collections import namedtuple
Employee = namedtuple("Employee", ["name", "role", "salary"])
e = Employee("Mohamed", "AI Engineer", 80000)
e.name, e[0]                        # by name or by index
e._asdict(), e._replace(salary=100000), Employee._make([...]), Employee._fields
```

- Immutable like a tuple, so `e.salary = 1` raises `AttributeError`. `_replace` returns a **new** object.
- Same size as a plain tuple. It uses less memory than a normal class instance.
- For mutable records or validation use a class or `@dataclass` (phase 8).

## Common Mistakes

| Mistake | Result |
|---|---|
| `b = a` for lists | both names change together |
| shallow copy of a nested list | the inner lists are shared |
| `(10)` instead of `(10,)` | an int, not a tuple |
| `{}` for an empty set | creates a dict |
| `d["missing"]` | `KeyError` (use `get`) |
| `{1: "a", True: "b"}` | one key only |
| `list.remove(x)` when missing | `ValueError` (`set.remove` gives `KeyError`) |
| `list(set(data))` for order | order is not kept |
| `dict.fromkeys(keys, [])` | all keys share one list |
| `x in big_list` in a loop | O(n) each time, use a set |
| changing a dictionary while looping | `RuntimeError` |

## Quick Revision

- List: mutable, ordered, `sort()` returns `None`. Tuple: immutable, hashable. Dict: key lookup O(1). Set: unique, no order, O(1) membership.
- Copy: `=` is the same object, `.copy()` is shallow, `deepcopy` is deep.
- Hashable means immutable all the way down.
- `Counter` counts, `defaultdict` groups, `deque` is a fast queue, `namedtuple` is a readable record.