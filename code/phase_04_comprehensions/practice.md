# Practice - Comprehensions

Run each file first. Then solve these. For each problem write the loop version **and** the comprehension version and compare them.

## List Comprehension

1. Create the cubes of 1 to 10.
2. Convert a list of prices to a list with 18% tax added, rounded to 2 decimals.
3. Make a list of the lengths of the words in a sentence.
4. Capitalize every name in a list.
5. Keep only the numbers divisible by 3 from 1 to 50.
6. Remove empty and whitespace-only strings from `["Alice", "", "  ", "Bob"]`.
7. Replace negative numbers with 0 in `[5, -2, 8, -1]`.
8. Create `["Even", "Odd", ...]` for 1 to 10.
9. Get the file names that end in `.csv` or `.json`.
10. From a list of document dictionaries, keep the content longer than 10 characters.
11. Find the common elements of two lists. Then make it faster with a set.
12. Create `["a1", "a2", "b1", "b2"]` from two lists.
13. Write the comprehension for numbers divisible by 2 **and** 5 below 100 two ways (`if ... if` and `and`).

## Dictionary Comprehension

14. Create a dictionary of numbers 1 to 5 and their squares.
15. Build `{index: name}` from a list with `enumerate(names, start=1)`.
16. Apply a 10% discount to a dictionary of prices.
17. Keep only the students who passed (score >= 50).
18. Swap keys and values. What happens when two values are equal?
19. Count the characters of a word without `Counter`. What is the time complexity? Rewrite it with `Counter`.
20. Build a dictionary from two lists with `zip`.
21. Convert a list of user dictionaries into `{id: name}`.
22. Create `{number: "Even" or "Odd"}` for 1 to 6.
23. Create `{name: {"marks": m, "status": "Pass" or "Fail"}}` from a list of tuples.
24. Uppercase all the keys of a dictionary.

## Set Comprehension

25. Remove duplicates from `[10, 20, 20, 30]`.
26. Find the unique characters of "programming". Run it three times. Why does the order change?
27. Get the unique file extensions from a list of file names.
28. Find the unique words of a sentence, ignoring case and punctuation.
29. Find the unique roles in a list of users.
30. Find the characters that two words have in common.
31. What does `{}` create? How do you create an empty set?
32. Compare the time of `x in a_list` and `x in a_set` for 100,000 items.

## Nested Comprehension

33. Create a 4x4 identity matrix.
34. Create a multiplication table for 1 to 9.
35. Flatten `[[1, 2], [3, 4], [5]]`.
36. Create all `(color, size)` combinations.
37. Transpose a matrix with a comprehension.
38. Collect the names of all students in a dictionary of classes.
39. Keep only the even numbers of a matrix, flattened.
40. Normalize an image (list of rows of pixels) to values between 0 and 1.
41. Why is `[[0] * 3] * 3` wrong for a matrix? Show the bug and write the fix.
42. Build `{department: {team: [] for team in teams} for department in departments}`.

## Conditional Comprehension

43. Convert marks to grades A, B, C and F with a nested `if ... else`.
44. Replace `None` with 0 without removing existing zeros.
45. Keep only the active users and return their names.
46. Keep API responses with `status == "success"` and return their ids.
47. Clean tokens: lowercase and keep words longer than 3 characters.
48. Build `{name: "Senior" or "Junior"}` from a dictionary of salaries.
49. What is the difference between `if value` and `if value is not None` when the data contains `0`?

## Challenge Problems

50. Rewrite five of your own loops from earlier phases as comprehensions.
51. Take a comprehension with three loops and rewrite it as a normal loop. Which is clearer?
52. Write a generator expression for the same data as a list comprehension and compare the memory.
53. Explain in a comment when you should NOT use a comprehension.