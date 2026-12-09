# Interview Questions & Answers - Collections

## Beginner

### 1. What are the four main collections in Python?
List (ordered, mutable), tuple (ordered, immutable), set (unique, unordered) and dictionary (key-value pairs).

### 2. What is the difference between a list and a tuple?
A list can be changed after it is created. A tuple cannot. Tuples are used for fixed data and can be dictionary keys.

### 3. What is a set and what is it used for?
A collection of unique values with no order. It is used to remove duplicates, test membership quickly and do set math (union, intersection).

### 4. How do you create an empty set?
`set()`. `{}` creates an empty dictionary.

### 5. How do you access a value in a dictionary?
`student["name"]` (raises `KeyError` if the key is missing) or `student.get("name", default)`.

### 6. What is the difference between `sort()` and `sorted()`?
`list.sort()` sorts in place and returns `None`. `sorted(items)` returns a new sorted list and leaves the original unchanged.

### 7. What is the difference between `append()` and `extend()`?
`append(x)` adds `x` as one item. `extend(items)` adds every item of `items`.

## Intermediate

### 8. What is the difference between `remove()` and `pop()` on a list?
`remove(value)` deletes the first item equal to the value and raises `ValueError` if it is missing. `pop(index)` removes and returns the item at the index (the last one by default).

### 9. What is the difference between `remove()` and `discard()` on a set?
`remove(x)` raises `KeyError` when `x` is missing. `discard(x)` does nothing.

### 10. What is the difference between assignment, shallow copy and deep copy?
`b = a` makes both names refer to the same list. A shallow copy (`a.copy()`, `a[:]`) creates a new outer list but shares the inner lists. A deep copy (`copy.deepcopy`) copies everything.

### 11. Why does a shallow copy of a nested list still change?
The inner lists are shared. Changing `original[0][0]` also changes `shallow[0][0]`, because both point to the same inner list.

### 12. How do you create a tuple with one item?
`(100,)`. The comma makes it a tuple. `(100)` is just an int.

### 13. What are union, intersection, difference and symmetric difference?
`a | b` all items, `a & b` items in both, `a - b` items in `a` but not in `b`, `a ^ b` items in exactly one of them.

### 14. Does a printed set always have the same order?
No. Sets are unordered, and for strings the order can change from one run to the next. Use `sorted(my_set)` for a stable result.

### 15. How do you remove duplicates from a list?
`list(set(items))` (the order is lost) or `list(dict.fromkeys(items))` (the order is kept).

### 16. How do you count how often each item appears?
Use a dictionary: `frequency[item] = frequency.get(item, 0) + 1`, or `collections.Counter(items)`.

### 17. How do you loop over a dictionary?
`for key in d`, `for value in d.values()`, or `for key, value in d.items()`.

## Advanced

### 18. Why can a tuple be a dictionary key but a list cannot?
A dictionary key must be hashable, which needs an immutable object. Tuples of immutable items are hashable. Lists can change, so they are not.

### 19. What is the time complexity of `in` for a list, a set and a dictionary?
List: O(n). Set and dictionary: O(1) on average, because they use hashing.

### 20. What happens with `numbers = numbers.sort()`?
`sort()` returns `None`, so `numbers` becomes `None` and the list is lost.

### 21. How would you store several records and find one by an ID quickly?
A dictionary keyed by the ID (`students[101]`) gives O(1) lookup. A list of dictionaries needs a loop (O(n)).

### 22. Which collection would you pick for a shopping cart, a pair of coordinates, a set of unique visitors and a phone book?
Shopping cart: list. Coordinates: tuple. Unique visitors: set. Phone book: dictionary (name → number).

### 23. How do you merge two lists, two sets and two dictionaries?
Lists: `a + b` or `a.extend(b)`. Sets: `a | b`. Dictionaries: `a | b` (Python 3.9+), `{**a, **b}` or `a.update(b)`.

### 24. Why does `get()` help in the contact book example?
`contacts.get(name, "Contact Not Found")` returns a message instead of raising `KeyError` when the name does not exist.

### 25. How do you access `matrix[1][2]` and what does it mean?
The first index picks the row (the second inner list), the second index picks the item inside that row. For `[[1, 2, 3], [4, 5, 6]]` the result is `6`.

### 26. How would you find the common elements of two lists efficiently?
`set(a) & set(b)`, which is O(n + m). A nested loop is O(n × m).

## Practical Tasks

1. Remove duplicates from a list and keep the order.
2. Count the frequency of items in a list with a dictionary.
3. Show that a shallow copy of a nested list shares the inner lists.
4. Find the common and different items of two lists with sets.
5. Build a small student record system with a list of dictionaries.
6. Read a value from a dictionary safely.
7. Choose the right collection for four given situations and explain why.