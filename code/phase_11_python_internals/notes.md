# Notes - Python Internals

## 1. Memory Model

- A variable is a **name**. It points to an **object** that has an identity (`id`), a type and a value.
- `id(x)` is the identity during the object's life (in CPython, its address). It differs between runs.
- CPython frees an object when its **reference count** reaches 0. Objects that only point to each other (a **cycle**) are freed by the cycle collector (`gc.collect()`).
- `sys.getrefcount(x)` shows one more than you expect, because the call itself adds a temporary reference.

```python
a = [1, 2, 3]
b = a                 # count +1
del b                 # count -1
```

### Measuring memory

- `sys.getsizeof(obj)` is **shallow**: a list of 10,000 ints reports about 85 KB, but the int objects add about 280 KB more.
- A generator is tiny (about 200 bytes) because it makes values on demand.
- `tracemalloc` measures the real peak memory of a piece of code.
- A list **over-allocates**, so `append` is amortized O(1) (the size jumps only now and then).
- `__slots__` removes the per-object `__dict__`, which saves memory but blocks new attributes.
- Python runs **bytecode**. `dis.dis(function)` shows it.

## 2. References and Passing Arguments

`b = a` never copies. Both names refer to the same object.

| Action | Effect |
|---|---|
| `lst.append(1)` (mutation) | seen through every name |
| `lst = [9]` (rebinding) | only that name changes |

Arguments are passed by **object reference**:

```python
def f(data):
    data.append(1)       # changes the caller's list
    data = [0]           # rebinds the local name, caller unaffected
```

Integers and strings are immutable, so a function can never change the caller's value.

## 3. Copying

| Way | Result |
|---|---|
| `b = a` | same object |
| `a[:]`, `list(a)`, `a.copy()`, `copy.copy(a)` | shallow copy |
| `copy.deepcopy(a)` | deep copy |
| `[*items, x]`, `{**d, k: v}` | new container with a change, original untouched |

- **Shallow:** new outer object, the same inner objects. Safe for **flat** data.
- **Deep:** everything copied. Needed for **nested** data you will change.

```python
employee = {"name": "Kalid", "skills": ["Python"]}
shallow = employee.copy()
shallow["skills"].append("AI")      # employee["skills"] changed too!
```

- `deepcopy` keeps shared structure inside the copy (`[x, x]` stays `[y, y]`) and handles self-references.
- Deep copy is slower and uses more memory. Measure with `timeit`.

## 4. Mutable and Immutable

| Mutable | Immutable |
|---|---|
| list, dict, set, most classes | int, float, bool, str, tuple, frozenset, bytes |

- Mutation keeps the `id`. "Changing" an immutable creates a new object.
- `+=` mutates a **list** in place but creates a new **str** or **tuple**.
- A tuple is immutable, but a list **inside** it can still change (`t = ([1], 2); t[0].append(3)`). Such a tuple is **not hashable**.
- Build text with `"".join(parts)`, not `+=` in a loop.

### Two classic bugs

```python
def add(item, items=[]):          # BAD: the list is created ONCE
    items.append(item)
    return items

def add(item, items=None):        # GOOD
    if items is None:
        items = []
    items.append(item)
    return items

grid = [[0] * 3] * 3              # BAD: 3 names for the SAME row
grid = [[0] * 3 for _ in range(3)]   # GOOD
```

## 5. Hashing

- `hash(obj)` gives an int. Dictionaries and sets use it to find the slot, so lookup is O(1) on average.
- **Rules:** equal objects must have equal hashes; the hash must not change while the object is in a dict or set; only immutable objects should be hashable.
- Hashable: int, str, tuple of hashables, frozenset. Not hashable: list, dict, set, tuple containing a list.
- **Collisions** happen: `hash(-1) == hash(-2)` in CPython. A dict handles it by comparing keys with `==`.
- **String hashes are randomized** per run (`PYTHONHASHSEED`). Never use `hash(text)` as a cache key or ID that must survive a restart or must be unique. Use the text itself or `hashlib.sha256`.
- Custom classes: define `__eq__` and `__hash__` from the same fields.

```python
def __eq__(self, other):
    if not isinstance(other, Employee):
        return NotImplemented        # do not crash on other types
    return self.employee_id == other.employee_id

def __hash__(self):
    return hash(self.employee_id)
```

- If an object's hash changes after it was put in a set, it is **lost**: `point not in points`.

## 6. Identity

| Operator | Asks |
|---|---|
| `==` | same **value**? |
| `is` | same **object** (same `id`)? |

- Use `==` for values. Use `is` only for `None` (and `True` / `False`): `if x is None`.
- `x == None` can be fooled by a custom `__eq__`. `x is None` cannot.
- CPython caches ints from -5 to 256, so `int("256") is int("256")` is `True` but `int("257") is int("257")` is `False`. This is an implementation detail. Never rely on it.
- Strings built at run time are different objects. `sys.intern(s)` returns one shared object.
- `a is b` for two names means they are aliases. Use it to debug unexpected shared changes.

## 7. Namespaces and Scope

LEGB lookup order: **L**ocal → **E**nclosing → **G**lobal → **B**uilt-in.

```python
def outer():
    enclosing = "e"
    def inner():
        local = "l"
        return local, enclosing, global_name, len("abc")   # L, E, G, B
```

- Assigning to a name anywhere in a function makes it **local for the whole function**:

```python
def f():
    print(company)        # UnboundLocalError
    company = "x"
```

- `global name` lets a function **rebind** a global. `nonlocal name` lets an inner function rebind an enclosing variable. Reading needs neither.
- A **closure** keeps its outer variables alive (`func.__closure__[0].cell_contents`).
- `locals()` and `globals()` return the namespace dictionaries. Built-ins like `len` live in `builtins`.

### Late binding

```python
funcs = [lambda: i for i in range(3)]       # all return 2
funcs = [lambda i=i: i for i in range(3)]   # 0, 1, 2 (default value freezes i)
```

## 8. Real-World Bugs and Fixes

| Bug | Fix |
|---|---|
| `hash(prompt)` as cache key | use the prompt string or a `sha256` digest |
| experiment config changes production config | `copy.deepcopy(config)` |
| function mutates its input state | copy first and return a new state |
| `documents=[]` default | `documents=None` |
| `getsizeof` looks small | measure with `tracemalloc` |
| unexpected shared change | find aliases with `is` |

## Quick Revision

- Names point to objects. Assignment never copies.
- Mutation is seen everywhere. Rebinding is local.
- Shallow copy shares inner objects. Deep copy does not.
- Immutable objects cannot change. A tuple can hold a mutable object.
- Hash + `==` find dictionary keys. Never `hash(str)` for stable IDs.
- `is` for `None` only. `==` for values.
- LEGB. Assigning makes a name local. Closures remember.
- `getsizeof` is shallow. Use `tracemalloc`.