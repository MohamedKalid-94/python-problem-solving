# Interview Questions & Answers - Data Structures and Python Built-ins

## Beginner

### 1. What is the difference between a list and a tuple?
A list is mutable (you can change it), a tuple is immutable. Tuples are slightly smaller, can be dictionary keys (if all items are hashable), and suit fixed records.

### 2. How do you create a tuple with one item?
`(10,)`. The comma makes it a tuple. `(10)` is just the integer 10.

### 3. What is the difference between `sort()` and `sorted()`?
`list.sort()` sorts in place and returns `None`. `sorted(items)` returns a new sorted list and leaves the original unchanged.

### 4. What is the difference between `d["key"]` and `d.get("key")`?
`d["key"]` raises `KeyError` if the key is missing. `d.get("key")` returns `None` (or a default you give).

### 5. How do you create an empty set?
`set()`. `{}` creates an empty dictionary.

### 6. What does a set do with duplicate values?
It removes them automatically. A set stores unique values only.

### 7. What is the difference between `remove()` and `discard()` on a set?
`remove(x)` raises `KeyError` if `x` is missing. `discard(x)` does nothing in that case.

## Intermediate

### 8. What is the difference between assignment, shallow copy and deep copy of a list?
`b = a` makes a second name for the same list. A shallow copy (`a.copy()`, `a[:]`, `list(a)`) makes a new outer list but shares the inner objects. A deep copy (`copy.deepcopy`) copies everything, so nested changes do not affect the original.

### 9. Why do keys of a dictionary have to be hashable?
A dictionary uses `hash(key)` to find the slot. Immutable objects (`int`, `str`, `tuple` of hashables, `frozenset`) have a stable hash. Mutable ones (`list`, `dict`, `set`) do not, so they cannot be keys.

### 10. What happens with `{1: "Integer", True: "Boolean"}`?
`1 == True` and they have the same hash, so they are one key. The result is `{1: "Boolean"}`: the key stays `1` and the value is replaced.

### 11. What is the time complexity of dictionary and set operations?
Lookup, insert, update and delete are O(1) on average. Iteration is O(n). `x in list` is O(n), but `x in set` and `key in dict` are O(1) on average.

### 12. How do you remove duplicates from a list while keeping the order?
`list(dict.fromkeys(items))`. `list(set(items))` removes duplicates but does not guarantee the order.

### 13. How do you find the common elements of two lists efficiently?
Convert to sets: `set(a) & set(b)`, which is O(n + m). The comprehension `[x for x in a if x in b]` is O(n × m) because `x in list` scans the list.

### 14. What is the difference between `|`, `&`, `-` and `^` on sets?
Union (all items), intersection (items in both), difference (in the first but not the second), symmetric difference (in exactly one of them).

### 15. What is a `frozenset`?
An immutable, hashable set. It can be a dictionary key or an element of another set.

### 16. How do you count items in a list?
`collections.Counter(items)`. Missing keys count as 0, and `most_common(n)` gives the top `n`. Without `Counter`: `freq[x] = freq.get(x, 0) + 1`.

### 17. What does `defaultdict` do?
It creates a default value for a missing key (`int` gives 0, `list` gives `[]`), so `d[key].append(x)` works without checking. It is used for counting and grouping.

## Advanced

### 18. Does reading a missing key from a `defaultdict` change it?
Yes. `d["x"]` creates `x` with the default value. `"x" in d` does not create it.

### 19. When do you use `deque` instead of a list?
For queues and sliding windows. `deque.append`, `appendleft`, `pop` and `popleft` are O(1). `list.pop(0)` and `list.insert(0, x)` are O(n). Indexing in the middle of a deque is O(n).

### 20. What does `deque(maxlen=3)` do?
When the deque is full, adding an item drops the item at the opposite end, so it keeps a fixed-size window (browser history, last N events). It is **not** an LRU cache because using an item does not move it.

### 21. How would you implement an LRU cache?
Use `collections.OrderedDict`: on every access call `move_to_end(key)`, and when the cache is full remove the oldest item with `popitem(last=False)`. Or use `functools.lru_cache` for function results.

### 22. What does `extendleft([1, 2, 3])` produce on `deque([4, 5, 6])`?
`deque([3, 2, 1, 4, 5, 6])`. Items are added one by one on the left, so their order is reversed.

### 23. What is a `namedtuple` and when do you use it?
A tuple subclass with named fields (`e.name`). It is immutable, light and readable, good for records and API results. For mutable data, validation or methods use a class or `@dataclass`.

### 24. Is a `namedtuple` more memory efficient than a tuple?
No, it has the same size as a plain tuple. It uses much less memory than a normal class instance with a `__dict__`.

### 25. Why can a tuple be unhashable?
A tuple is hashable only if all its items are hashable. `([1, 2], 3)` contains a list, so `hash()` raises `TypeError`. Such a tuple is also not fully immutable, because the list inside can change.

### 26. Why does `dict.fromkeys(["a", "b"], [])` cause problems?
All keys share the **same** list object, so appending to one appears in all. Use a comprehension: `{k: [] for k in keys}`.

### 27. Why does the output order of a set of strings change between runs?
Sets have no order and string hashes are randomized for every process, so the iteration order changes. Use `sorted(my_set)` for stable output.

### 28. Is a tuple faster than a list?
A constant tuple literal such as `(1, 2, 3)` is built once at compile time and is faster than `[1, 2, 3]`. Building a tuple from a generator is slower than a list comprehension. Always measure with `timeit`.

### 29. How do `Counter` operations `+`, `-`, `&` and `|` work?
`+` adds counts, `-` subtracts and keeps only positive counts, `&` keeps the minimum count of each key, `|` keeps the maximum.

### 30. How do you merge two dictionaries?
`a | b` (Python 3.9+) or `{**a, **b}`. For the same key the right-hand value wins. `a.update(b)` changes `a` in place.

### 31. What happens if you add or delete keys while iterating over a dictionary?
Python raises `RuntimeError: dictionary changed size during iteration`. Loop over a copy (`list(d)`) or build a new dictionary with a comprehension.

### 32. Which data structure would you choose for each case?
Unique visitors: set. Task queue: `deque`. Fixed order data (id, name, role): tuple or `namedtuple`. Prices by product name: dictionary. Word counts: `Counter`. Items grouped by category: `defaultdict(list)`.

## Practical Tasks

1. Count word frequencies of a sentence and print the top three.
2. Remove duplicates from a list and keep the order.
3. Find the common and the different elements of two lists with sets.
4. Group names by their course with `defaultdict(list)`.
5. Build a sliding window average with `deque(maxlen=k)`.
6. Show that a shallow copy of a nested list shares the inner lists.
7. Explain why `{1: "a", True: "b"}` has one key.
8. Implement an LRU cache with `OrderedDict`.