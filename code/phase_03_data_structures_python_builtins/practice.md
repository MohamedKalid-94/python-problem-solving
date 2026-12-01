# Practice - Data Structures and Python Built-ins

Run each file first. Then solve these. Write functions that **return** results, and test with an empty input.

## Lists

1. Create a list of 5 numbers. Print the first, last and second last.
2. Change the second item and print the length.
3. Add an item at the end and at index 1, extend with two items, and remove one item. Print the list after each step.
4. What happens with `[1, 2].remove(9)` and `[].pop()`? Handle both errors.
5. Print the index of a value and how many times it appears.
6. Sort a list ascending and descending, once in place and once into a new list. What does `numbers.sort()` return?
7. Reverse a list without using `reverse()` or `[::-1]`.
8. Make `b = a` and `c = a.copy()`. Change `a` and compare `b` and `c`.
9. Copy a nested list with `copy()`, change an inner item, and explain the result. Fix it with `deepcopy`.
10. Use `id()` to show that `a.copy()` is a different object.
11. Remove duplicates from a list while keeping the order.
12. Find the common elements of two lists in O(n + m).
13. Flatten `[[1, 2], [3], [4, 5]]` with a comprehension.
14. Convert `[0, 37, 100]` degrees Celsius to Fahrenheit with a comprehension.
15. Find the second largest number without sorting.

## Tuples

16. Create `(10)` and `(10,)`. Print the type of each.
17. Slice a tuple: first three, the middle values, reversed.
18. Unpack `("Alice", 22, "Python")` into three variables.
19. Swap two variables in one line.
20. Use `first, *middle, last = numbers` on a tuple of 6 items.
21. Write a function that returns the minimum, maximum and average as a tuple.
22. Sort a list of `(name, marks)` tuples by marks, highest first.
23. Use a tuple `(row, column)` as a dictionary key for a seating plan.
24. Make a tuple that contains a list. Change the list. Is the tuple still hashable? Why?
25. Compare `sys.getsizeof` of a list and a tuple with the same 4 items.
26. Measure `[i for i in range(100000)]`, `tuple(i for i in range(100000))` and `tuple(range(100000))` with `timeit`. Which is fastest?
27. Measure creating the literals `(1, 2, 3, 4)` and `[1, 2, 3, 4]`. Why is the tuple faster?
28. Use `zip` to pair names and ages, then `dict(...)` to build a dictionary.

## Dictionaries

29. Create a student dictionary and read a value with `[]` and with `get()`. What does each do for a missing key?
30. Add, update and delete keys. Use `pop` with a default and `popitem`.
31. Use `setdefault` to add a key only when it is missing.
32. Loop over a dictionary three ways: keys, values, items.
33. Build `{1: "Integer", True: "Boolean"}` and print it. Why is there one key? How would you avoid it?
34. Try `{[1, 2]: "x"}`. What error do you get and why?
35. Build a dictionary from a list with a comprehension and filter it.
36. Swap keys and values. What goes wrong when two values are equal?
37. Count the characters of a word and the words of a sentence with `get()`.
38. Find the key with the highest value with `max(d, key=d.get)`.
39. Sort a dictionary by key and by value (descending).
40. Merge two dictionaries with `|` and with `{**a, **b}`. What if both have the same key?
41. Group students by course with a plain dictionary and `setdefault`, then with `defaultdict(list)`.
42. `dict.fromkeys(["a", "b"], [])`: append to one list. What happens? How do you fix it?
43. Delete a key while looping over the dictionary. What error do you get? How do you do it safely?
44. Print a nested dictionary of departments with their managers and employee counts.

## Sets

45. Create an empty set and an empty dictionary. Print their types.
46. Remove duplicates from a list with a set. Does the order stay the same?
47. Use `add`, `update`, `remove` and `discard`. What happens when you `remove` a missing item?
48. What does `pop()` remove? Why is the result unpredictable?
49. Print `A | B`, `A & B`, `A - B`, `A ^ B` for two sets.
50. Check subset, superset and disjoint for three sets of students.
51. Find the missing numbers in `[1, 2, 3, 5, 7, 9, 10]` out of 1..10.
52. Find the duplicates in a list with a `seen` set in one pass.
53. Find the characters two words have in common.
54. Check that a user has all required permissions with `<=`.
55. Create a `frozenset` and use it as a dictionary key and inside another set.
56. Try adding a list to a set. What error do you get?
57. Compare `x in a_list` and `x in a_set` with `timeit` for 100,000 items.
58. Run the sets file three times. Why does the order of the output change?

## collections

59. Count the items of a list with `Counter` and print the two most common.
60. What does `Counter("banana")["z"]` return? What does a normal dictionary do?
61. Use `update` and `subtract` on a `Counter`. Can a count become negative?
62. Compare `a + b`, `a - b`, `a & b`, `a | b` for two counters.
63. Predict `Counter({"Math": 90, "Science": 85})`. What does it count?
64. Use `defaultdict(int)` to count and `defaultdict(list)` to group.
65. Show that `d["x"]` creates the key in a `defaultdict` but `"x" in d` does not.
66. Build a nested `defaultdict` for company, department and employees.
67. Use a `deque` as a queue and as a stack.
68. Use `deque(maxlen=3)` for a browser history of 3 pages.
69. Predict `deque([4, 5, 6]).extendleft([1, 2, 3])`, then check.
70. Rotate a `deque` by 2 and by -2.
71. Write a moving average with `deque(maxlen=k)`.
72. Write a BFS with `deque` and a `visited` set.
73. Create an `Employee` namedtuple. Access a field by name and by index. Try to change a field.
74. Use `_replace`, `_asdict`, `_make` and `_fields`.
75. Compare the size of a tuple, a namedtuple and a normal class instance.
76. The file calls `deque(maxlen=3)` an "LRU cache". Why is it not one? Build a real LRU cache with `OrderedDict` and `move_to_end`.

## Challenge Problems

77. Write `most_common_word(text)` without `Counter`, then with `Counter`.
78. Write `group_anagrams(words)` using a dictionary of sorted-letter tuples.
79. Write `top_k_frequent(items, k)`.
80. Find the first non-repeating character with a dictionary.
81. Merge two lists of dictionaries by `id`.
82. Implement a stack and a queue with a list and with a `deque`. Time 100,000 `pop(0)` calls on each.
83. Explain in a comment which structure you would use for: unique visitors, a task queue, an order's fixed data, product prices by name, counting words.