# Practice - Functional Programming

Write each answer as a function that **returns** the result, and add `assert` checks including an empty input. Then solve the same problem with a list comprehension and compare.

## map

1. Convert a list of prices in rupees to dollars (rate 85).
2. Turn `["1", "2", "x"]` into integers. What happens with `"x"`? Handle it.
3. Add two lists of different lengths with `map`. What happens?
4. Show that a `map` object is used up after one `list()`. Fix it so you can use the result twice.
5. Capitalize every word in a sentence with `map`.

## filter

6. Keep strings longer than 3 characters.
7. Remove `None` but keep `0` and `False`.
8. Predict `list(filter(None, [0, 1, "", "a", [], [0]]))`, then check.
9. Keep users who are active **and** older than 18.
10. Count how many orders are above 1000 without building a list.

## reduce

11. Find the maximum with `reduce`. What happens on an empty list?
12. Multiply all numbers, handling the empty list.
13. Flatten a list of lists with `reduce`.
14. Rewrite your answers to 11-13 with `max`, `math.prod` and a comprehension. Which are clearer?
15. Build a dictionary of word counts with `reduce`, then with `collections.Counter`.

## zip and enumerate

16. Combine names, ages and cities into a list of dictionaries.
17. Unzip `[("a", 1), ("b", 2)]` into two lists.
18. Check that two lists of equal length are element-wise equal, using `zip(strict=True)`.
19. Compute the differences between neighbouring numbers with `zip(n, n[1:])`.
20. Return the positions of every vowel in a word.
21. Write `enumerate` yourself as a generator function.
22. Print a numbered menu starting at 1.

## any and all

23. Check that a password has a digit **and** an uppercase letter.
24. Check that every field of a record is filled.
25. Check that a list has no duplicates using `all`.
26. What do `any([])` and `all([])` return? Why? Write a bug that this could cause (for example "all students passed" with no students).
27. Prove that `any(generator)` stops early, using a counter.
28. Check that a list is sorted in descending order.

## sorted and key

29. Sort names ignoring case.
30. Sort a list of dictionaries by `salary` descending, then `name` ascending.
31. Sort words by length, then alphabetically.
32. Show that `sorted` is stable with an example.
33. Sort a dictionary by value and return the top 3 items.
34. Sort `[3, -1, -7, 2]` by absolute value.
35. Rewrite a lambda key with `itemgetter` and `attrgetter`.
36. Use `max(..., default=None)` on an empty list.

## Higher-order functions

37. Write `apply_n_times(function, value, n)`.
38. Write a closure `make_counter()`. Show that two counters are independent.
39. Write `compose(*functions)` for any number of functions.
40. Write a decorator `timer` that returns the result and stores the time taken.
41. Write a decorator that retries a function 3 times if it raises an error.
42. Use `partial` to create `square` and `cube` from `power(base, exp)`.
43. Add `@lru_cache` to a slow recursive function and read `cache_info()`.
44. What is lost if you forget `@wraps` in a decorator? Show it with `__name__`.

## Real-World

45. From a list of orders, return the total of those above 1000 (use `filter` and `sum`).
46. From log lines, return the number of `ERROR` lines per module.
47. From employees, return the top 3 paid names.
48. Clean a dataset: strip spaces, drop empty strings, lowercase, remove duplicates keeping order.
49. Rewrite a pipeline of `map(filter(...))` as a comprehension and as a generator.
50. Process a million numbers lazily with generator expressions and show that memory stays small.