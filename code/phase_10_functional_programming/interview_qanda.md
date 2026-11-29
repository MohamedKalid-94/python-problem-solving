# Interview Questions & Answers - Functional Programming

## Beginner

### 1. What does `map()` do?
It applies a function to every item and returns a lazy iterator of the results: `list(map(square, [1, 2, 3]))` is `[1, 4, 9]`.

### 2. What does `filter()` do?
It keeps the items for which the function returns a truthy value. `filter(None, items)` keeps the truthy items.

### 3. What does `reduce()` do and where is it?
It combines all items into one value by applying a two-argument function step by step. It lives in `functools` and must be imported.

### 4. What does `zip()` do?
It walks several iterables together and gives tuples of items at the same position. It stops at the shortest iterable.

### 5. Why use `enumerate()`?
It gives `(index, item)` pairs, so you do not need `range(len(items))`. `start=1` changes the first number.

### 6. What do `any()` and `all()` return?
`any` is `True` if at least one item is truthy. `all` is `True` if every item is truthy.

### 7. What is the difference between `sorted()` and `list.sort()`?
`sorted()` returns a new list and works on any iterable. `.sort()` sorts the list in place and returns `None`.

## Intermediate

### 8. Why does `list(m)` give `[]` the second time for `m = map(...)`?
`map`, `filter`, `zip` and `enumerate` return iterators. An iterator is used up after one pass. Store the result in a list if you need it twice.

### 9. What does `filter(None, [0, "", None, "AI", False])` return?
`["AI"]`. `None` as the function means "keep truthy items", so `0`, `""` and `False` are removed too. To remove only `None`, use `lambda x: x is not None`.

### 10. What happens with `reduce(f, [])`?
`TypeError: reduce() of empty iterable with no initial value`. Give a start value: `reduce(f, items, 0)`.

### 11. What do `any([])` and `all([])` return, and why?
`any([])` is `False` (nothing is true) and `all([])` is `True` ("every item passes" is vacuously true). It can cause bugs like "all students passed" when there are no students.

### 12. Why prefer `any(x > 2 for x in data)` over `any([x > 2 for x in data])`?
The generator version stops at the first `True`. The list version evaluates every item first.

### 13. How do you sort by two fields, one descending?
Use a tuple key and negate the number: `sorted(people, key=lambda p: (-p["salary"], p["name"]))`.

### 14. What does "sorting is stable" mean?
Items with equal keys keep their original relative order. This is why you can sort by one field, then by another.

### 15. What does `zip(*pairs)` do?
`*` unpacks the list of pairs into separate arguments, and `zip` regroups them, which "unzips" the data. `zip(*matrix)` transposes a matrix.

### 16. What does `zip(strict=True)` do?
In Python 3.10+, it raises `ValueError` when the iterables have different lengths instead of silently stopping at the shortest.

### 17. When would you use `reduce` instead of a loop or a built-in?
Rarely. `sum`, `max`, `min`, `math.prod`, `" ".join` and `Counter` are clearer. Use `reduce` when you combine items with a custom rule that no built-in covers.

## Advanced

### 18. What is a higher-order function?
A function that takes a function as an argument, returns a function, or both: `map`, `sorted(key=...)`, decorators.

### 19. What is a closure?
An inner function that remembers variables from the outer function after the outer function has finished. `multiplier(2)` returns a function that still remembers `factor = 2`.

### 20. How does a decorator work?
`@decorator` above `def f` means `f = decorator(f)`. The decorator returns a wrapper that runs extra code around the original function.

### 21. Why use `functools.wraps` inside a decorator?
It copies the original function's `__name__` and `__doc__` onto the wrapper. Without it, every decorated function looks like `wrapper`, which breaks debugging and documentation.

### 22. What does `functools.partial` do?
It fixes some arguments of a function and returns a new function: `partial(multiply, 5)` is a function that multiplies by 5.

### 23. What does `lru_cache` do?
It remembers the results of a function for given arguments, so repeated calls are instant. It makes the recursive Fibonacci O(n).

### 24. Why is `reduce(lambda a, b: a + " " + b, words)` slow for big lists?
Each `+` creates a new string, so the work grows as O(n²). `" ".join(words)` builds the result once in O(n).

### 25. `itemgetter("marks")` vs `lambda s: s["marks"]`?
Same result. `itemgetter` is implemented in C, so it is a little faster, and it is easier to read.

### 26. Comprehension or `map` / `filter`?
Prefer a comprehension when you need a lambda, because it is easier to read. Use `map` / `filter` when you already have a named function. Use a generator expression for large data.

### 27. What does `key=` run once per item mean for performance?
Python computes `key(item)` once per item (not once per comparison), then sorts by those values. A slow key function is called only n times.

### 28. How would you process a huge file without loading it into memory?
Chain lazy tools or generator expressions: `sum(1 for line in file if line.startswith("ERROR"))`. Each line is processed and discarded.

### 29. Write a pure function and explain why it matters.
A pure function returns the same output for the same input and changes nothing outside itself: `def add_tax(price): return price * 1.18`. It is easy to test and safe to use with `map`.

### 30. What is wrong with a lambda that changes an outside list inside `map`?
`map` is lazy, so the side effects may not happen until you consume it, and the order is unclear. Use a normal `for` loop for side effects.

## Practical Tasks

1. Return the names of employees earning above average, highest salary first.
2. Remove `None` values without removing `0`.
3. Show the lazy-iterator trap and fix it.
4. Write a decorator that counts calls and keeps the function name.
5. Sort records by salary descending, then name ascending.
6. Check whether a list is sorted using `all` and `zip`.
7. Combine two lists into a dictionary and detect a length mismatch.