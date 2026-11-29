# Notes - Variables & Memory Model

## 1. Variables

A variable is a **name** that refers to an object. It does not hold the value itself.

```python
student_name = "Kalid"
```

Python creates a `str` object and binds the name `student_name` to it.

Naming rules:
- Use `snake_case`
- Start with a letter or `_`, never a digit
- Do not use keywords (`class`, `for`, ...)

## 2. Object References

Several names can refer to the same object.

```python
cart = ["Laptop", "Mouse"]
customer_1 = cart
customer_2 = cart
customer_1.append("Keyboard")
print(customer_2)   # ['Laptop', 'Mouse', 'Keyboard']
```

**Mutation vs rebinding**

```python
a = [1, 2]
b = a
b.append(3)      # mutation: a and b both see [1, 2, 3]
b = [9, 9]       # rebinding: b now points elsewhere, a is unchanged
```

This also works for dicts: changing `account["Balance"]` through one name is visible through every name.

## 3. Assignment

```python
a, b = b, a                  # swap (Python builds a temporary tuple internally)
x = y = z = 0                # chained: all names refer to the same object
x, y, z = 1, 2, 3            # multiple assignment (parentheses optional)
name, age, course = ("Kalid", 28, "Python")   # tuple unpacking
first, *rest = [1, 2, 3, 4]  # first=1, rest=[2, 3, 4]
salary = 50000
salary = 55000               # reassignment: name now refers to a new object
```

## 4. Dynamic Typing

Types belong to **objects**, not to names.

```python
data = 100       # int
data = "Python"  # str
data = 10.5      # float
```

Type checking and conversion:

```python
type(10)            # <class 'int'>
isinstance(10, int) # True (preferred in real code)
int("100")          # 100
float("10.5")       # 10.5
str(25)             # '25'
int("abc")          # ValueError
```

`input()` always returns a `str`, so convert it before doing math.

```python
age = int(input("Age: "))
```

## 5. Mutable vs Immutable

| Mutable | Immutable |
|---|---|
| list, dict, set | int, float, bool, str, tuple |

Mutable: the same object changes in place.

```python
numbers = [10, 20, 30]
numbers.append(40)       # same object, now [10, 20, 30, 40]
```

Immutable: you cannot change the object. `name = name + "x"` creates a **new** object and rebinds the name.

```python
name = "Python"
# name[0] = "J"          # TypeError: 'str' object does not support item assignment
coordinates = (10, 20)
# coordinates[0] = 50    # TypeError: 'tuple' object does not support item assignment
```

Caution: a tuple is immutable, but a mutable object inside it can still change.

```python
t = ([1, 2], 3)
t[0].append(99)          # allowed: the list changed, the tuple still holds the same list
```

`+=` behaves differently:

```python
nums = [1, 2]; nums += [3]    # mutates the same list
tup = (1, 2);  tup += (3,)    # creates a new tuple
```

## 6. Memory Concepts

Reference (same object) vs copy (new object):

```python
original = [10, 20, 30]
reference = original          # same object
copy = original.copy()        # new object (shallow copy)
```

- `.copy()` and `[:]` make a **shallow** copy. Nested objects are still shared.
- Use `copy.deepcopy()` for nested structures.

```python
import copy
nested = [[1, 2], [3, 4]]
shallow = nested.copy()
deep = copy.deepcopy(nested)
nested[0].append(99)
# shallow[0] -> [1, 2, 99]   (shared)
# deep[0]    -> [1, 2]       (independent)
```

Immutable behavior:

```python
number_1 = 100
number_2 = number_1
number_2 = 200        # rebinding: number_1 is still 100
```

## 7. Object Identity

```python
id(obj)        # identity of an object during its lifetime (differs per run)
a is b         # True only if a and b are the same object
a == b         # True if values are equal
```

```python
list_1 = [1, 2, 3]
list_2 = [1, 2, 3]
list_1 == list_2    # True  (same values)
list_1 is list_2    # False (different objects)
```

Rules:
- Use `==` to compare values.
- Use `is` only for `None` (`if x is None`).
- Small integers (-5 to 256) are cached in CPython, so `a = 256; b = 256; a is b` is `True`. Never rely on this.

## 8. Garbage Collection

CPython frees memory using two mechanisms:

1. **Reference counting**: each object tracks how many names refer to it. At 0, it is freed immediately.
2. **Cyclic garbage collector** (`gc` module): finds groups of objects that only refer to each other (reference cycles), which reference counting alone can never free.

```python
import sys
data = [1, 2, 3]
ref = data
print(sys.getrefcount(data))   # 3 (data, ref, and the function argument)
del ref
print(sys.getrefcount(data))   # 2
```

`getrefcount` reads one higher than you expect because passing the object as an argument creates a temporary reference.

`del` removes a **name**, not the object.

```python
student = "Kalid"
del student
print(student)    # NameError: name 'student' is not defined
```

Reference cycle and `gc.collect()`:

```python
import gc
a = []
b = [a]
a.append(b)       # a and b refer to each other
del a, b          # counts never reach 0
print(gc.collect())   # non-zero: the cycle was found and freed
```

Useful `gc` functions: `gc.isenabled()`, `gc.collect()`, `gc.get_threshold()`, `gc.get_count()`.

## Quick Revision

Name → Reference → Object → Identity (`id`) → Reference count → Garbage collection

- A name refers to an object; the object has the type.
- Mutation changes the object. Rebinding changes the name.
- `==` for values, `is` for identity (and `is None`).
- Shallow copy shares nested objects; deep copy does not.
- Reference counting frees most objects; the cyclic GC handles cycles.