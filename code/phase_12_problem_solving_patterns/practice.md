# Practice - Problem Solving Patterns

For every problem: write the **brute force** first and its complexity, then the better version. Write a function that **returns** the result, and add `assert` checks including an edge case. Problems marked (hard) need more than one idea.

## 01 Counter

1. Write `count_positive(numbers)`.
2. Count vowels in a string.
3. Count words longer than 3 letters in a sentence.
4. Find the **least** frequent item (return the first one if tied).
5. Given log levels, return the level that appears most often.

## 02 Accumulator

6. Sum of the digits of a number (`1234` → `10`).
7. Join words with commas and no trailing comma.
8. Total price of an order with a 18% tax.
9. Build a string with every second character of a text.
10. Balance after `n` years of 5% yearly interest.

## 03 Frequency Map

11. Group a list of words into anagram groups.
12. Can a ransom note be built from the letters of a magazine?
13. Return the 2 most common words in a text.
14. Find the first repeated character in a string.
15. Check whether two lists have the same items in any order and count.

## 04 Filter

16. Keep words that start with a vowel.
17. Keep users whose age is between 18 and 60.
18. Remove all `None` values from a list.
19. Keep numbers that are even **and** greater than 10, in one comprehension.
20. Keep documents with a score of at least 0.8.

## 05 Transform

21. Convert a list of Celsius values to Fahrenheit.
22. Turn a list of user dictionaries into a list of names.
23. Add 18% tax to every price in a list of products.
24. Capitalize the first letter of every word.
25. Convert `{"Kalid": 28, "Asha": 25}` into `["Kalid (28)", "Asha (25)"]`.

## 06 Search

26. Return the **last** index of a target (or `-1`).
27. Find a student by name in a list of dictionaries.
28. Count how many documents contain a keyword (ignore case).
29. Write binary search for a list sorted in **descending** order.
30. Time `x in my_list` against `x in my_set` for 100,000 items and explain the difference.

## 07 Maximum / Minimum

31. Return the range (`max - min`) of a list in one pass.
32. Find the third largest number.
33. Find the shortest word in a list.
34. Return the index of the minimum.
35. Return the maximum of each row of a matrix.
36. Find the minimum and the maximum in a single loop.

## 08 Running Total

37. Write `running_min`.
38. Given deposits and withdrawals, return `True` if the balance never goes negative.
39. Return the first index where the running total passes 100.
40. Write `running_product`.
41. Write `running_average` rounded to 2 decimals.

## 09 Two Pointer

42. Sorted squares: given a sorted list with negatives, return the squares in sorted order.
43. Palindrome that ignores spaces, case and punctuation.
44. Container with the most water (hard).
45. Merge two sorted lists into one sorted list.
46. Remove all occurrences of a value in place and return the new length.
47. In a sorted list, find a pair whose **difference** equals `k`.
48. Three sum: find all triplets that add up to 0 (hard).

## 10 Sliding Window

49. Count windows of size `k` whose sum is at least `t`.
50. Longest substring with at most 2 distinct characters.
51. Longest run of 1s if you may flip at most `k` zeros (hard).
52. Does the list contain duplicates within distance `k` of each other?
53. Smallest window that has sum `>= target` (use `shortest_subarray_with_sum`). Why does it fail with negative numbers?

## 11 Prefix Sum

54. Pivot index: where the left sum equals the right sum.
55. Product of the array except self, without division (hard).
56. Answer 100,000 range-sum queries on a list efficiently.
57. Count subarrays with sum equal to `k` when the list has negative numbers.
58. Flight bookings: `n` seats and bookings `(first, last, seats)`; return the seats booked on each flight with a difference array.

## 12 Binary Search

59. Find the first bad version (the first `True` in `[False, False, True, True]`).
60. Find a peak element.
61. Search in a rotated sorted list (hard).
62. Count how many times a number appears in a sorted list using `first_occurrence` and `last_occurrence`.
63. Smallest speed that finishes a task within `h` hours (search on the answer, hard).
64. Rewrite `insert_position` with `bisect.bisect_left`. What changes when there are duplicates?
65. Square root of a number rounded down, without `**0.5`.

## 13 Stack

66. Valid brackets that also handles letters and numbers.
67. Min stack: push, pop and `get_min` all in O(1) (hard).
68. Evaluate a reverse Polish expression (`["2", "3", "+", "4", "*"]` → `20`).
69. Daily temperatures: how many days until a warmer day.
70. Remove adjacent duplicates (`"abbaca"` → `"ca"`).
71. Reverse the words of a sentence using a stack.

## 14 Queue

72. Implement a queue using two stacks (hard).
73. Count the requests in the last 3000 ms.
74. Round-robin scheduling: each task gets 2 time units per turn.
75. Shortest path in a grid with walls using BFS.
76. Rewrite `bfs_order` using `list.pop(0)` and time it against `deque` on 100,000 nodes.

## 15 Recursion

77. `power(x, n)` recursively. Then make it O(log n).
78. Palindrome check using recursion.
79. Sum of digits using recursion.
80. All permutations of a list (backtracking).
81. Generate all valid combinations of `n` pairs of brackets (hard).
82. Total size of a nested dictionary of folders and files.
83. What happens with `recursive_sum(5000)`? Fix it.
84. Convert `fibonacci` into a version that stops being exponential.

## 16 Divide and Conquer

85. Count inversions with merge sort (hard).
86. Fast exponentiation: `x ** n` in O(log n).
87. Sort `[(1, "b"), (1, "a")]` by the first value only and show merge sort keeps `"b"` first.
88. Kth smallest element with the quick sort partition idea (hard).
89. Why does `quick_sort([1, 2, 3, 4, 5])` with the first item as pivot take O(n²)? Fix it with a random pivot.

## 17 Greedy

90. Assign cookies: each child wants a size, each cookie has a size.
91. Jump game: can you reach the last index?
92. Minimum number of meeting rooms or platforms.
93. Merge overlapping intervals.
94. Fractional knapsack.
95. Find another problem where greedy fails, and show a better answer.

## 18 Dynamic Programming

96. House robber: the best total without taking two neighbors.
97. Longest increasing subsequence (hard).
98. Unique paths in a grid (only right or down).
99. Number of **ways** to make an amount with coins (not the minimum).
100. Partition equal subset sum (hard).
101. Longest common subsequence of two strings (hard).
102. Change `knapsack` so that items can be used many times. What changes in the loop?

## 19 Graph

103. Is there a path between two nodes?
104. Number of islands in a grid of 0 and 1.
105. Detect a cycle in a **directed** graph (hard).
106. Topological order of tasks with dependencies (hard).
107. Shortest path in an unweighted graph, returning the path and not only the length.
108. Rewrite `dfs` without recursion using a stack.

## 20 Tree

109. Maximum depth of a binary tree without recursion.
110. Sum of all node values.
111. Invert (mirror) a binary tree.
112. Is a tree symmetric?
113. Validate whether a tree is a BST (hard).
114. Lowest common ancestor in a BST.
115. Does a root-to-leaf path with a given sum exist?
116. Rewrite `inorder` to use one shared result list and append, and explain the complexity difference.

## 21 Mixed and Timed

117. Take any 5 problems from this list and write brute force, better version and complexity for each.
118. Timed set: 3 mixed problems in 45 minutes with no notes. Name the pattern **before** you code.
119. Write your own cheat sheet: the 20 patterns, one example each.
120. For each of your answers, list 3 edge cases and check them with `assert`.