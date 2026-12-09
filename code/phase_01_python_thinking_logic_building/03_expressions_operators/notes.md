# Notes - Expressions & Operators

## 1. Arithmetic Operators

| Operator | Meaning | Example |
|---|---|---|
| `+` `-` `*` | add, subtract, multiply | `20 + 5` → `25` |
| `/` | division (always float) | `20 / 5` → `4.0` |
| `//` | floor division | `7 // 2` → `3` |
| `%` | remainder | `7 % 2` → `1` |
| `**` | power | `2 ** 5` → `32` |

- **Precedence (high to low):** `**`, then `* / // %`, then `+ -`. Use parentheses to be clear: `(a + b) * c`.
- Salary: `gross = basic + hra + bonus` (50000 + 10000 + 5000).
- Discount: `discount_amount = price * discount_percent / 100` (2000 × 10 / 100 = `200.0`), `final_price = price - discount_amount`.
- Average: `total / count` (270 / 3 = `90.0`).
- `%` is useful for even / odd (`n % 2 == 0`) and for wrapping around.
- Floats are not exact: `0.1 + 0.2` is `0.30000000000000004`. Use `round()` for display.

## 2. Comparison Operators

| Operator | Meaning |
|---|---|
| `==` / `!=` | equal / not equal |
| `>` / `<` | greater / smaller |
| `>=` / `<=` | greater or equal / smaller or equal |

- They return `True` or `False`.
- `=` assigns, `==` compares. Mixing them is a classic mistake.
- Chained comparison: `18 <= age < 60` means `age >= 18 and age < 60`.
- String comparison is case-sensitive: `"Python" == "python"` is `False`.
- Password check: `entered == stored` (case matters).
- Boundaries matter: `age >= 18` includes 18, `age > 18` does not.

## 3. Logical Operators

| Operator | `True` when |
|---|---|
| `a and b` | both are true |
| `a or b` | at least one is true |
| `not a` | `a` is false |

```python
login_success = username_correct and password_correct
eligible = attendance >= 75 and marks >= 40
access = is_admin or is_manager
```

- **Precedence:** `not`, then `and`, then `or`. Use parentheses: `(a or b) and c`.
- **Short-circuit:** `a and b` stops if `a` is false. `a or b` stops if `a` is true.
- `and` / `or` return one of the operands, not always a boolean: `"" or "default"` is `"default"`.
- Write `if flag:` and `if not flag:` instead of `if flag == True:`.
- Truthiness: `0`, `""`, `[]`, `{}`, `None` are false. Most other values are true.

## 4. Membership Operators

```python
"Banana" in fruits           # True if it is an item of the list
"y" in "Python"              # True: a character (substring) in a string
"kalid" in usernames         # username already taken?
```

- `not in` is the opposite.
- On a list or tuple: checks items (O(n)). On a **set** or **dict**: O(1) on average, and a dict checks **keys** only.
- On a string it checks for a **substring**: `"th" in "Python"` is `True`.

## 5. Identity Operators

```python
a is b          # same object?
a is not b      # different objects?
a == b          # same value?
```

```python
list_1 = [1, 2, 3]
list_2 = [1, 2, 3]
list_1 == list_2     # True
list_1 is list_2     # False (two objects)
list_3 = list_1
list_1 is list_3     # True (same object)
```

- Use `==` for values. Use `is` only for `None`: `if x is None`.
- CPython caches small ints (-5 to 256), so `is` may give `True` for them. Do not rely on it.

## 6. Assignment Operators

| Operator | Same as |
|---|---|
| `x = 5` | assign |
| `x += 5` | `x = x + 5` |
| `x -= 5`, `x *= 2`, `x /= 2`, `x //= 2`, `x %= 3`, `x **= 2` | the same idea |

```python
salary = 50000
salary += 5000            # 55000
counter = 0
counter += 1              # update a counter
name, age, city = "Kalid", 28, "Bangalore"      # multiple assignment
x = y = 0                 # chained assignment
```

- `+=` on a **list** changes the same list in place. On an int, str or tuple it creates a new object.

## 7. Precedence Summary

1. `**`
2. `* / // %`
3. `+ -`
4. comparisons (`== != > < >= <=`, `in`, `is`)
5. `not`
6. `and`
7. `or`

When in doubt, use parentheses.

## Common Mistakes

| Mistake | Result |
|---|---|
| `=` instead of `==` | assignment (or a syntax error in an `if`) |
| `flag == True` | works but is not Pythonic |
| `a or b == 5` | means `a or (b == 5)`, not `(a or b) == 5` |
| comparing strings with different case | `False` |
| `is` instead of `==` for values | unreliable |
| `in` on a dict for a value | checks keys only |
| variable named `math`, `list`, `max` | hides the module or built-in |

## Quick Revision

- Arithmetic: `/` float, `//` floor, `%` remainder, `**` power.
- Comparison gives `True` / `False`. `=` assigns, `==` compares.
- `and` / `or` / `not` combine conditions and short-circuit.
- `in` for membership, `is` for identity (and `is None`).
- `x += 1` updates a variable.
- Use parentheses when precedence is unclear.