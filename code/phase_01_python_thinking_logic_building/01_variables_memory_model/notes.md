# Notes - Variables & Memory Model

## 1. Variables

A variable is a **name** that refers to an object. It does not hold the value itself.

```python
student_name = "Kalid"        # a str object, and the name points to it
area = length * width         # calculation, then the result gets a name
```

- Use `snake_case`. A name starts with a letter or `_`, never a digit, and cannot be a keyword.
- `round(area, 2)` rounds the number. `f"{area:.2f}"` always shows two decimals.
- Circle area: `math.pi * radius ** 2` (radius 7 gives `153.94`).

## 2. Object References

```python
cart = ["Laptop", "Mouse"]
customer_1 = cart
customer_2 = cart
customer_1.append("Keyboard")
print(customer_2)             # ['Laptop', 'Mouse', 'Keyboard']
```

- `b = a` never copies. Both names refer to **one** object.
- **Mutation** (`append`, `d["k"] = v`) is visible through every name.
- **Rebinding** (`b = [9]`) changes only that name.
- The dictionary example works the same: `primary_account["Balance"] = 15000` changes `bank_account` too.

## 3. Assignment

```python
a, b = b, a                       # swap (Python builds a temporary tuple)
name, age, course = ("Kalid", 28, "Python")    # tuple unpacking
x = y = z = 0                     # chained assignment (same object)
first, *rest = [1, 2, 3, 4]       # extended unpacking
salary = 50000
salary = 55000                    # reassignment: the name points to a new object
```

## 4. Dynamic Typing

Types belong to **objects**, not names.

```python
data = 100          # int
data = "Python"     # str
data = 10.5         # float
```

| Task | Code |
|---|---|
| type of an object | `type(x)`, `isinstance(x, int)` |
| convert | `int("100")`, `float("10.5")`, `str(25)`, `bool(0)` |
| invalid conversion | `int("abc")` and `int("10.5")` raise `ValueError` |
| user input | `input()` always returns a **string**: `age = int(input("Age: "))` |

- `True` and `False` are `bool`, a subclass of `int`.
- Python checks types when the code runs, not before.

## 5. Mutable vs Immutable

| Mutable | Immutable |
|---|---|
| list, dict, set | int, float, bool, str, tuple |

```python
numbers = [10, 20, 30]
numbers.append(40)              # same object, changed in place
name = "Python"
name = name + " Programming"    # a NEW string, the name is rebound
coordinates = (10, 20)
# coordinates[0] = 50           # TypeError: tuples cannot be changed
```

- Immutable objects cannot be changed. "Changing" one creates a new object.
- `name[0] = "J"` raises `TypeError`. That is the real proof of immutability.
- Comment out or catch the tuple assignment, or the script stops with an error.

## 6. Copy vs Reference

| Way | Result |
|---|---|
| `b = a` | same object |
| `a.copy()`, `a[:]`, `list(a)` | shallow copy: new outer list |
| `copy.deepcopy(a)` | deep copy: everything new |

```python
original = [1, 2, 3]
reference = original
copy_list = original.copy()
reference.append(4)       # original sees it, copy_list does not
```

- A shallow copy is safe for flat lists. For nested lists the inner lists are still shared.

## 7. Memory and Identity

```python
id(obj)         # the identity of the object (changes on every run)
a is b          # same object?
a == b          # same value?
```

```python
list_1 = [1, 2, 3]
list_2 = [1, 2, 3]
list_1 == list_2     # True
list_1 is list_2     # False
```

- Rebinding changes the `id` the name points to: `value = 100` then `value = 200` shows two different ids.
- Use `==` for values. Use `is` only for `None`: `if x is None`.
- CPython keeps one object for each int from -5 to 256, so `is` on small ints can be `True`. Do not rely on it.

## 8. Garbage Collection

- CPython counts references to each object. At **0** the object is freed immediately.
- `del name` removes a name (and lowers the count). The object is freed only when no names remain.

```python
import sys
data = [10, 20, 30]
reference = data
sys.getrefcount(data)    # 3: data, reference, and the function argument
del reference
sys.getrefcount(data)    # 2
```

- The **cycle collector** frees objects that only refer to each other (`a` and `b` point at each other), which counting alone cannot free.
- `gc.isenabled()` is `True` by default. `gc.collect()` returns how many unreachable objects it found (`0` when there are none).

## Common Mistakes

| Mistake | Result |
|---|---|
| `b = a` and expecting a copy | both names change |
| shallow copy of a nested list | inner lists are shared |
| `is` to compare numbers or strings | unreliable results |
| uncommented `tuple[0] = 50` | the script crashes with `TypeError` |
| `int("abc")` or `int("10.5")` | `ValueError` |
| `input()` without conversion | the value is a string |
| using a deleted name | `NameError` |

## Quick Revision

- A variable is a name for an object. Assignment never copies.
- Mutation is seen by all names. Rebinding changes one name.
- Mutable: list, dict, set. Immutable: int, str, tuple.
- `==` compares values. `is` compares identity. `is None` is the correct use.
- `.copy()` is shallow. `deepcopy` is deep.
- Reference counting frees objects. The cycle collector frees cycles.