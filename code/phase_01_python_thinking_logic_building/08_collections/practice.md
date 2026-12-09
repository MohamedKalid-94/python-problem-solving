# Practice - Collections

Run each script first. Then solve these.

## Lists

1. Create a list of five fruits. Print the first, last and second last.
2. Print `fruits[1:4]`, `fruits[::-1]` and `fruits[::2]`.
3. Replace the second fruit and print the list and its length.
4. Add an item at the end, at index 1, and extend with two items.
5. Remove an item by value and the last item with `pop()`. What do they return?
6. What happens with `remove("Kiwi")` when Kiwi is not in the list? Handle it safely.
7. What happens with `[].pop()`? Handle it.
8. Create a list that mixes numbers, text and `True`.

## Traversal, Searching, Sorting

9. Loop over a list with `for`, `while` and `enumerate`.
10. Print every item of a 3×3 matrix with nested loops.
11. Check whether a value is in a list. Find its index and count it.
12. Sort a list ascending and descending in place.
13. Sort a copy with `sorted()` and show that the original is unchanged.
14. Print `numbers.sort()`. What do you see? Why?
15. Reverse a list with `reverse()` and with a slice.
16. Find the largest and smallest item without `max` and `min`.

## Copying

17. Make `b = a`, change `b`, and print `a`. Explain.
18. Make a copy with `copy()` and with a slice. Change the copy and print the original.
19. Copy `[[1, 2], [3, 4]]` with `copy()`, change an inner value, and print both lists.
20. Repeat with `copy.deepcopy`. What is different?
21. Use `a is b` and `id()` to show which lists share memory.

## Tuples

22. Create a tuple and print the first item and a slice.
23. Create a tuple with one item (`(100,)`). Print its type. What is `type((100))`?
24. Unpack `("Kalid", 25, "Python")` into three variables.
25. Use `count` and `index` on a tuple.
26. Try `point[0] = 5` and write the error.
27. Swap two variables using a tuple.

## Sets

28. Create a set from a list with duplicates. What is left?
29. Add and remove items. What is the difference between `remove` and `discard` for a missing item?
30. Print the union, intersection, difference and symmetric difference of two sets.
31. Find the students who are in both the Python and the AI course.
32. Check membership with `in`.
33. Run the same script twice. Does a printed set always have the same order? What would you use for a stable order?
34. What does `{}` create? How do you create an empty set?

## Dictionaries

35. Create a student dictionary with four keys.
36. Read a value with `[]` and with `get()`. What does each do for a missing key?
37. Add a key, update a key, delete a key.
38. Loop over `keys()`, `values()` and `items()`.
39. Use `pop("age")` and print the result. Use `clear()`.
40. Check whether a key exists with `in`.
41. Merge two dictionaries with `update()`.
42. Create a dictionary from two lists.

## Nested Collections

43. Create a 3×3 matrix and print `matrix[1][2]`.
44. Create a list of three student dictionaries and print all names.
45. Create a dictionary of lists (course → students) and print each course with its students.
46. Create a nested dictionary of employees and print an employee's salary.
47. Find the student with the highest marks in a list of dictionaries.
48. Add a new key to every dictionary of a list.

## Patterns

49. Count how often each number appears in `[1, 2, 2, 3, 3, 3, 4]`.
50. Count the characters of a word with a dictionary.
51. Remove duplicates from a list in two ways. Which one keeps the order?
52. Build a student record system: add, view and search students (list of dictionaries).
53. Build an inventory: increase and decrease quantities, print low stock.
54. Build a contact book: add, search (with a "not found" message) and delete.
55. Group a list of words by their length in a dictionary of lists.

## Challenge

56. Find the common elements of two lists, using sets.
57. Find the item that appears most often in a list.
58. Merge two sorted lists into one sorted list.
59. Explain in a comment when you would choose each of the four collections.