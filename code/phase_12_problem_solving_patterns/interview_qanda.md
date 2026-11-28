# Interview Questions & Answers - Problem Solving Patterns

## Beginner

### 1. What is the counter pattern?
Add 1 to a variable (or dictionary entry) each time an item appears or a condition is true. `counter[item] = counter.get(item, 0) + 1`.

### 2. What is the difference between filter and transform?
Filter keeps only some items (fewer items out). Transform changes every item (the same number of items out).

### 3. What is a frequency map and how does it find anagrams?
A dictionary that maps each item to its count. Two words are anagrams if their frequency maps are equal.

### 4. What is the difference between linear search and binary search?
Linear search checks every item (O(n)) and works on any list. Binary search halves the range each step (O(log n)) but needs a **sorted** list.

### 5. Why does the accumulator pattern need a correct start value?
The start value must not change the answer: `0` for a sum, `1` for a product, `""` for text, `[]` for a list. A product that starts at `0` is always `0`.

### 6. What is a stack and what is a queue?
A stack is last in, first out (`append` and `pop` on a list). A queue is first in, first out (`deque` with `append` and `popleft`).

### 7. What are the two parts of every recursive function?
A **base case** that stops the recursion and a **recursive case** that calls the function with a smaller input. Without a reachable base case you get `RecursionError`.

## Intermediate

### 8. How does the two-pointer pattern avoid a nested loop?
Two indexes move through the data, so each item is visited about once. For a pair-sum on a sorted list, a sum that is too small moves `left` up and a sum that is too big moves `right` down. That is O(n) instead of O(n²).

### 9. What is the sliding window pattern?
A window of items moves over the data. Instead of re-adding all `k` items for every position, add the new item and remove the old one (`window += numbers[i] - numbers[i - k]`). That is O(n) instead of O(n·k).

### 10. Fixed window vs variable window?
Fixed: the size `k` is given (maximum sum of `k` items). Variable: the window grows with `right` and shrinks with `left` until a rule holds (longest substring without repeats).

### 11. Why does `shortest_subarray_with_sum` need positive numbers?
Shrinking the window only reduces the total if every number is positive. With negative numbers, shrinking can increase the total, so the logic breaks. Use a prefix sum with a hash map instead.

### 12. How do you answer many range-sum queries quickly?
Build a prefix array once in O(n). Then any range sum is `prefix[right + 1] - prefix[left]` in O(1).

### 13. How do you count subarrays whose sum equals `k`?
Keep a running prefix sum and a dictionary of how many times each prefix sum has appeared. For each new prefix sum, add `seen.get(prefix_sum - k, 0)` to the answer. O(n), and it works with negative numbers.

### 14. What is a difference array?
A trick for adding a value to a whole range in O(1): `diff[l] += v; diff[r + 1] -= v`. A final running total gives the real array.

### 15. How do you find the first and last position of a value in a sorted list?
Use binary search, but when you find the target, save the index and keep searching **left** (first) or **right** (last).

### 16. What is binary search on the answer?
Instead of searching a list, you search the range of possible answers for the smallest or biggest value that works. `int_sqrt` looks for the biggest `x` with `x * x <= n`.

### 17. How does a monotonic stack find the next greater element?
The stack keeps indexes whose answer is not known yet. When a new number is bigger than the number at the top, pop the index and record the new number as its answer. Each index is pushed and popped once, so it is O(n).

### 18. Why use `deque` and not a list for a queue?
`deque.popleft()` is O(1). `list.pop(0)` is O(n) because every other item shifts.

### 19. How do you check balanced brackets?
Push every opener. For a closer, the top of the stack must be its matching opener, otherwise return `False`. At the end the stack must be empty.

## Advanced

### 20. Why must BFS mark a node as visited when it is added to the queue?
If you mark it only when it is taken out, two paths can add the same node before it is processed. On a diamond graph `A→B,C` and `B,C→D`, `D` is processed twice. On a cycle the loop never ends.

### 21. Why is plain recursive Fibonacci slow, and how do you fix it?
It recalculates the same values, so the calls grow as O(2ⁿ). Memoization (a cache) or tabulation (a table) calculates each value once: O(n).

### 22. What is the difference between memoization and tabulation?
Memoization is top-down: recursion plus a cache. Tabulation is bottom-up: fill a table from the smallest sub-problem to the answer. Tabulation avoids recursion depth limits.

### 23. When does greedy work, and when does it fail?
It works when the best local choice is also part of a best overall answer, for example activity selection by earliest end time, or coin change with `[25, 10, 5, 1]`. It fails for coins `[4, 3, 1]` and amount 6: greedy gives 3 coins (`4, 1, 1`), the best is 2 (`3, 3`). Dynamic programming gets this right.

### 24. How do you solve activity selection?
Sort by earliest **end** time. Take an activity if its start is at or after the end of the last chosen one (`start >= last_end`). Comparing the end instead of the start would pick overlapping activities.

### 25. How do you know a problem needs dynamic programming?
The same sub-problems repeat, and the best answer is built from best answers of smaller problems. Typical signs: minimum or maximum over choices, number of ways, and a plain recursive solution that is exponential.

### 26. Why does the knapsack loop go through the capacity backwards?
In a 1D table, going backwards means an item can only be used once (0/1 knapsack). Going forwards would let the same item be reused, which is the unbounded version.

### 27. How does Kadane's algorithm work?
For each number, `current = max(number, current + number)`: extend the running subarray or start fresh at this number. Keep the best `current`. It is O(n) time and O(1) space.

### 28. Why is merge sort stable here, and why does `<=` matter?
In `merge`, when two items are equal the one from the **left** half must be taken first. With `<` the right one comes out first and the order of equal keys changes.

### 29. What is the worst case of quick sort?
O(n²). It happens with a bad pivot, for example the first item of an already sorted list. A random or median pivot makes it O(n log n) on average.

### 30. BFS or DFS?
BFS (queue) for the fewest steps in an unweighted graph and level order. DFS (recursion or stack) for components, cycles, paths and backtracking. Both are O(V + E).

### 31. How do you detect a cycle in an undirected graph?
Run a DFS and pass the parent. If you meet a visited node that is **not the parent**, there is a cycle.

### 32. What is the inorder traversal of a BST?
The values in sorted order. In a BST every left value is smaller and every right value is bigger.

### 33. What is the time complexity of searching a BST?
O(h), where h is the height: O(log n) for a balanced tree and O(n) for a skewed tree (values inserted in sorted order).

### 34. Why is `reverse(text[1:]) + text[0]` slow for big strings, and how deep can recursion go?
Slicing copies the text on every call, so it is O(n²) overall. Python's default recursion limit is about 1000, so deep recursion raises `RecursionError`. Use a loop or slicing like `text[::-1]`.

### 35. Which pattern would you use for each problem? (pairs sum, longest substring without repeats, brackets, shortest path, minimum coins)
Pair sum: hash map (unsorted) or two pointers (sorted). Longest substring: sliding window. Brackets: stack. Shortest path: BFS. Minimum coins: dynamic programming.

### 36. How do you approach a problem you have never seen?
Restate it, work a small example, say the brute force and its complexity, find the bottleneck, choose a pattern, code it, test edge cases (empty, one item, duplicates, negatives), then state the final complexity.

## Practical Tasks

1. Two Sum in O(n) with a dictionary, and explain why it is fast.
2. Longest substring without repeating characters with a sliding window.
3. Range sum queries with a prefix array.
4. Binary search for the first occurrence in a sorted list with duplicates.
5. Valid brackets with a stack.
6. BFS shortest path with a visited set.
7. Show a case where greedy coin change fails and fix it with DP.
8. Print the preorder, inorder, postorder and level order of a small tree.