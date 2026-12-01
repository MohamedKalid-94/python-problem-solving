# Practice - Core Programming Logic Patterns

Run each script first. Then solve these. For each problem write a function that **returns** the result, handle empty input, and test with at least three inputs.

## 01 Counter

1. Count the negative numbers in a list.
2. Count the numbers greater than 50.
3. Count the consonants in a sentence (ignore spaces and punctuation).
4. Count the words that start with a capital letter.
5. Count the numbers divisible by both 3 and 5.
6. Count how many times a given character appears in a text without using `str.count`.

## 02 Accumulator

7. Find the sum of the digits of a number (`2024` → `8`).
8. Find the sum of only the even numbers of a list.
9. Calculate the factorial of `n` with a loop.
10. Join a list of words into one sentence without using `join`.
11. Calculate the average, and return `None` for an empty list.
12. Find the total price of a cart given `(item, price, quantity)` tuples.
13. Print the running total of a list of daily sales, and the day when it first passes 1000.

## 03 Max / Min

14. Find the second largest number without sorting.
15. Find the largest and smallest in **one** loop.
16. Find the index of the largest number.
17. Find the shortest word in a list. What happens when two words have the same length?
18. Find the employee with the highest salary and return the **name** (from `(name, salary)` tuples).
19. Find the largest negative number in a list that contains positive numbers too.

## 04 Search

20. Check whether a name exists in a list, ignoring upper / lower case.
21. Find the first number greater than 50. Return `None` if there is none.
22. Return the index of a target with linear search, or `-1`.
23. Find the first **and** the last occurrence in one function, with a clear message when the value is missing.
24. Find all positions of a value.
25. Find a student in a list of dictionaries by `id`.
26. Make the first-occurrence script print "Not found" when the value is missing.

## 05 Filter

27. Keep only the strings longer than 3 characters.
28. Remove `None` and empty strings from a list. What do `0` and `False` do with your condition?
29. Remove duplicates but keep the order, in O(n) with a set.
30. Keep the numbers between 10 and 50.
31. Keep the words that start with a vowel.
32. Keep the dictionaries whose `"active"` key is `True`.

## 06 Transform

33. Convert a list of Celsius temperatures to Fahrenheit.
34. Add 18% tax to a list of prices and round to 2 decimals.
35. Capitalize every word of a sentence.
36. Convert a list of numbers as text (`["1", "2", "x"]`) to integers, skipping the invalid ones.
37. Convert a list of names to a list of their lengths.
38. Convert `[("Alice", 90), ("Bob", 80)]` to `["Alice: 90", "Bob: 80"]`.

## 07 Frequency Map

39. Count the letters of a word and print them sorted by count, then alphabetically.
40. Find the first character that appears only once.
41. Check whether two words are anagrams using frequency maps.
42. Find the most repeated word of a sentence. What happens in a tie? Return all tied words.
43. Count the numbers of a list that appear more than once.
44. Print a histogram with the number next to each bar (`3 ***`).

## 08 Grouping

45. Group words by their length.
46. Group numbers into `"even"` and `"odd"`.
47. Group names by first letter.
48. Group `(name, score)` pairs into `"Pass"` (>= 50) and `"Fail"`.
49. Count the members of each group after grouping.
50. Group the same data again with `defaultdict(list)` (phase 3) and compare the code.

## 09 Two Pointers

51. Check a palindrome that ignores spaces, case and punctuation.
52. Reverse a string with two pointers (convert to a list first).
53. Merge two sorted lists into one sorted list.
54. Remove duplicates from a sorted list **in place** and return the new length.
55. Find a pair that sums to a target in a sorted list. Return both **indexes**, or `None` if there is no pair.
56. Move all zeros of a list to the end with two pointers.
57. Check whether the list is sorted, using neighbouring pairs.

## 10 Sliding Window

58. Find the maximum sum of `k` consecutive numbers. Raise an error when `k` is bigger than the list.
59. Find the minimum average of `k` consecutive numbers.
60. Compute the moving average and return it as a list.
61. Find the longest substring without repeating characters, and return the substring, not only the length.
62. Count the windows of size `k` whose sum is at least a limit.
63. Why is `sum(numbers[i:i + k])` for every window slower than the sliding version? State both complexities.

## 11 Prefix Sum

64. Answer 5 range-sum queries on a list with one prefix array.
65. Find the index where the sum on the left equals the sum on the right.
66. Count the subarrays whose sum equals `k` (use a dictionary of prefix sums).
67. Compute a running maximum.
68. Why does the prefix array start with `0`?

## 12 Hash Map Thinking

69. Two Sum: return the indexes of two numbers that add up to a target, in one pass with a dictionary.
70. Find the first duplicate and **all** duplicates.
71. Store the **first** index of every value in an index map instead of the last.
72. Build a real cache: check a dictionary before every calculation of a slow function.
73. Compare the time of `x in a_list` and `x in a_dict` for 100,000 items.
74. Check whether two lists have any common element in O(n + m).

## 13 Nested Loops

75. Print a right-angled star triangle of height 5.
76. Print the multiplication table of 1 to 9.
77. Find the sum of each row and each column of a matrix.
78. Find the largest value in a matrix and its `(row, column)`.
79. Print all pairs of a list whose sum is even.
80. Transpose a matrix with loops.
81. Check whether a matrix is symmetric.

## 14 State Tracking

82. Count how many times a list of numbers changes direction.
83. Find the longest increasing run in a list.
84. Count the changes of a state list (`["on", "on", "off", "on"]`).
85. Find the first day the temperature drops compared to the day before.
86. Check whether the brackets of a string are balanced using a counter (only one type of bracket).

## 15 Simulation

87. Make the ATM script handle several withdrawals and reject negative amounts.
88. Simulate a bank account where a withdrawal that would make the balance negative is rejected, and print the final balance and the number of rejected transactions.
89. Make the robot move on a 2-D grid (`UP`, `DOWN`, `LEFT`, `RIGHT`) and print its final position.
90. Turn the traffic light into a real state machine (`Red → Green → Yellow → Red`) and print the signal after 10 steps.
91. Simulate a queue at a counter: customers arrive, one is served per step, print the queue length at each step.
92. Simulate a simple game score with bonus points and penalties and a score that never goes below 0.

## Challenge Problems

93. Solve problem 69 (Two Sum) with a nested loop and with a dictionary. Compare the time for 10,000 numbers.
94. Choose the pattern for each: "count words of a text", "longest streak of increases", "sum of 100,000 ranges", "group students by grade", "pair that adds up to a number in sorted data".
95. Take five scripts of this phase and turn them into functions with `assert` checks, including an empty input.
96. For three scripts, write the time and space complexity in a comment.