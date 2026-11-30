# Interview Questions & Answers - Comprehensions

## Beginner

### 1. What is a list comprehension?
A short way to build a list from an iterable: `[expression for item in iterable if condition]`. It replaces a loop with `append()`.

### 2. What is the syntax of a dictionary comprehension?
`{key_expression: value_expression for item in iterable if condition}`, for example `{x: x * x for x in range(1, 6)}`.

### 3. What is a set comprehension?
`{expression for item in iterable}`. It builds a set, so duplicates are removed and there is no order.

### 4. What is the difference between a list comprehension and a loop?
They give the same result. The comprehension is shorter and usually faster, but a loop is better when the logic is long or has side effects.

### 5. How do you filter in a comprehension?
Put an `if` after the `for`: `[n for n in numbers if n % 2 == 0]`.

### 6. How do you create an empty set?
`set()`. `{}` creates an empty dictionary.

### 7. What does this return: `[x * x for x in range(1, 4)]`?
`[1, 4, 9]`.

## Intermediate

### 8. What is the difference between `if` after `for` and `if ... else` before `for`?
`[x for x in data if cond]` is a **filter** and gives fewer items. `[a if cond else b for x in data]` is a **conditional expression**: every item is kept and one of two values is used. The `else` is required in the second form.

### 9. How do you write a nested comprehension?
Write the loops in the same order as nested `for` loops: `[(r, c) for r in range(3) for c in range(3)]`. To flatten: `[item for row in matrix for item in row]`.

### 10. How do you build a matrix with a comprehension?
`[[0 for _ in range(cols)] for _ in range(rows)]`. `[[0] * cols] * rows` is wrong because every row is the same list object.

### 11. How do you swap keys and values of a dictionary?
`{value: key for key, value in data.items()}`. If two keys have the same value, one entry is lost because the later key overwrites the earlier one.

### 12. How do you build a dictionary from two lists?
`{k: v for k, v in zip(keys, values)}` or simply `dict(zip(keys, values))`.

### 13. Do two `if`s in a comprehension work like `and`?
Yes: `if x % 2 == 0 if x % 5 == 0` is the same as `if x % 2 == 0 and x % 5 == 0`. Using `and` is clearer.

### 14. Why can the output order of a set comprehension change between runs?
Sets have no order, and string hashes are randomized for every run. Use `sorted(...)` for a stable order.

### 15. What is the time and space complexity of a comprehension?
O(n) time and O(n) space for one loop. Two nested loops are O(n × m). It always creates a new collection.

### 16. How do you remove only `None` values?
`[v for v in values if v is not None]`. `if v` would also remove `0`, `""` and `False`.

### 17. Does the loop variable of a comprehension leak into the outside scope?
No, not in Python 3. The variable exists only inside the comprehension.

## Advanced

### 18. Why is `[x for x in list1 if x in list2]` slow for big lists?
`x in list2` scans the list, so the whole thing is O(n × m). Convert `list2` to a set first: `s2 = set(list2)`; then each check is O(1) and the total is O(n + m).

### 19. Why is `{c: text.count(c) for c in set(text)}` not ideal?
`text.count(c)` scans the whole text for each distinct character: O(n × k). `collections.Counter(text)` counts everything in one pass: O(n).

### 20. When should you not use a comprehension?
When you need side effects (printing, writing files), when the logic needs several statements, or when it has more than two loops or conditions. A normal loop is more readable.

### 21. What is the difference between a list comprehension and a generator expression?
`[x * x for x in data]` builds the whole list in memory. `(x * x for x in data)` is lazy and gives one value at a time, using almost no memory. It can be used only once.

### 22. How would you write a comprehension that both filters and transforms?
`[x * 10 if x > 3 else x for x in numbers if x % 2 == 0]`: the `if` at the end filters, and the `if ... else` at the start chooses the value.

### 23. How would you group items with a comprehension?
A comprehension can build a lookup table (`{user["id"]: user["role"] for user in users}`), but real grouping (several items per key) needs `defaultdict(list)` or `itertools.groupby`, because a comprehension cannot append to an existing value.

### 24. Is a comprehension faster than a loop?
Usually a bit faster, because the loop and `append` run inside the interpreter's optimized code. The difference matters less than readability. Measure with `timeit` for important code.

### 25. What happens with duplicate keys in a dictionary comprehension?
The last value wins. `{x % 2: x for x in range(5)}` is `{0: 4, 1: 3}`.

### 26. How do you flatten a list of lists of different depths?
A comprehension handles one level. For unknown depth use recursion or a generator with `yield from`.

### 27. Why can `float` results such as `price * 0.9` be a problem?
Floats cannot represent every decimal exactly (`0.1 + 0.2` is `0.30000000000000004`). For money use integers (cents) or `decimal.Decimal`.

## Practical Tasks

1. Convert a loop with `append` into a list comprehension.
2. Build a dictionary of passed students from a dictionary of marks.
3. Flatten a matrix with a nested comprehension.
4. Create a correct 3x3 matrix and explain the `[[0] * 3] * 3` bug.
5. Find common elements fast using a set.
6. Replace `None` values with 0 without touching existing zeros.
7. Build `{id: name}` from a list of API user dictionaries.
8. Explain when you would use a generator expression instead.