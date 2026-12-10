# Interview Questions & Answers - Expressions & Operators

## Beginner

### 1. What are the arithmetic operators in Python?
`+`, `-`, `*`, `/`, `//` (floor division), `%` (remainder) and `**` (power).

### 2. What is the difference between `/` and `//`?
`/` always returns a float (`7 / 2` is `3.5`). `//` returns the floor of the division (`7 // 2` is `3`).

### 3. What does `%` do?
It returns the remainder: `7 % 2` is `1`. It is often used to test for even numbers (`n % 2 == 0`).

### 4. What is the difference between `=` and `==`?
`=` assigns a value. `==` compares two values and returns `True` or `False`.

### 5. What are the logical operators?
`and` (both true), `or` (at least one true) and `not` (reverses a boolean).

### 6. What do `in` and `not in` do?
They test membership: an item in a list, a character in a string, a key in a dictionary.

### 7. What does `x += 5` mean?
`x = x + 5`. Other forms are `-=`, `*=`, `/=`, `//=`, `%=` and `**=`.

## Intermediate

### 8. What is operator precedence?
The order in which Python evaluates operators: `**`, then `* / // %`, then `+ -`, then comparisons, then `not`, `and`, `or`. Use parentheses to make it clear.

### 9. What is short-circuit evaluation?
`a and b` does not evaluate `b` if `a` is false, and `a or b` does not evaluate `b` if `a` is true. It saves work and allows `x is not None and x.value > 0`.

### 10. What do `and` and `or` return?
One of their operands, not always a boolean. `"" or "Guest"` returns `"Guest"` and `"Kalid" and "Admin"` returns `"Admin"`.

### 11. What is a chained comparison?
`18 <= age < 60` means `age >= 18 and age < 60`. It reads like math and evaluates `age` once.

### 12. What is the difference between `==` and `is`?
`==` compares values. `is` checks whether two names refer to the same object. `[1, 2] == [1, 2]` is `True`, but `[1, 2] is [1, 2]` is `False`.

### 13. When should you use `is`?
Almost only for `None` (`if x is None`). Never compare numbers or strings with `is`.

### 14. What does `in` check on a dictionary and on a string?
On a dictionary it checks the **keys**. On a string it checks for a **substring** (`"th" in "Python"` is `True`).

### 15. Why is `if flag == True:` not recommended?
It is redundant. Write `if flag:` and `if not flag:`. It also fails for truthy values that are not exactly `True`.

### 16. What values are false in Python?
`False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}` and `set()`. Almost everything else is true.

## Advanced

### 17. Why is `0.1 + 0.2 == 0.3` false?
Floats cannot represent every decimal exactly, so `0.1 + 0.2` is `0.30000000000000004`. Compare with `math.isclose(a, b)` or use `Decimal`.

### 18. What does `True or False and False` evaluate to?
`True`. `and` has higher precedence than `or`, so it is `True or (False and False)`.

### 19. How does `+=` behave differently for lists and tuples?
On a list it changes the same object in place (`a += [3]`, other names see it). On a tuple or int it creates a new object and rebinds the name.

### 20. Why can `a = 256; b = 256; a is b` be `True` but `257` be `False`?
CPython caches the ints from -5 to 256. It is an implementation detail, so never use `is` for numbers.

### 21. Why is naming a variable `math`, `list` or `max` a problem?
It hides the module or built-in. After `math = 90`, `math.sqrt(25)` raises `AttributeError`, and after `max = 10`, `max([1, 2])` raises `TypeError`.

### 22. Which is faster for membership: a list or a set?
A set (O(1) on average) beats a list (O(n)) for large collections, because sets use hashing.

### 23. Why should passwords not be compared as plain text?
Plain text passwords can leak. Real programs store a salted hash and compare hashes with a safe function such as `hmac.compare_digest`.

### 24. How would you write "member with a total over 1000 gets 10%, a single condition gets 5%"?
```python
is_member = True
big_order = total > 1000
if is_member and big_order:
    discount = 10
elif is_member or big_order:
    discount = 5
else:
    discount = 0
```

## Practical Tasks

1. Predict `2 + 3 * 4 ** 2` and `(2 + 3) * 4 ** 2`.
2. Write a login check with three conditions and print which failed.
3. Show the difference between `==` and `is` with lists.
4. Show that `"" or "Guest"` returns `"Guest"`.
5. Write a counter that uses `+=` and prints the result.
6. Check eligibility with a chained comparison.