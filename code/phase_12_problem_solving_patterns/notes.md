# Notes - Problem Solving Patterns

## How to Choose a Pattern

| If the problem says... | Think |
|---|---|
| count / how many / duplicates | counter or frequency map |
| total / product / build a result | accumulator |
| keep only / remove items | filter |
| convert every item | transform |
| find / exists / position | search (binary if sorted) |
| biggest / smallest / best | max / min |
| result after each step | running total |
| sorted array, pair or both ends | two pointer |
| continuous part of fixed or variable size | sliding window |
| many sum queries on ranges | prefix sum |
| sorted data, or "smallest x such that..." | binary search |
| brackets, undo, next bigger item | stack |
| in order, fewest steps | queue / BFS |
| smaller version of the same problem | recursion |
| split in halves, merge answers | divide and conquer |
| take the best choice each step | greedy |
| the same sub-problem repeats | dynamic programming |
| nodes and connections | graph |
| hierarchy with parent and children | tree |

## 1. Counter

```python
for item in items:
    counter[item] = counter.get(item, 0) + 1     # get() returns 0 if not seen yet
```

- Condition counter: `if number % 2 == 0: count += 1`.
- Most frequent: loop the counter and keep the best count.
- `collections.Counter(items)` does the same in one line.

## 2. Accumulator

Pick the correct start value, then update it for each item.

| Goal | Start value | Update |
|---|---|---|
| sum | `0` | `result += x` |
| product | `1` | `result *= x` |
| text | `""` | `result += word` |
| list | `[]` | `result.append(x)` |

Multiple accumulators (total and count) give an average. Guard against an empty list (`count == 0`).

## 3. Frequency Map

- Key = item, value = number of times it appears.
- Two things are the same if their maps are equal: **anagrams** (`build_frequency(a) == build_frequency(b)`), same elements in any order.
- First unique character: count first, then loop the original text again, so the order is kept.

## 4. Filter

```python
result = [x for x in data if condition]
```

Combine conditions with `and` / `or`. The output has the same or fewer items.

## 5. Transform

```python
result = [operation(x) for x in data]
```

The output has the **same number** of items. `map(function, data)` is an alternative. Filter changes how many items, transform changes what they look like.

## 6. Search

| Type | Needs sorted? | Time |
|---|---|---|
| Linear search | no | O(n) |
| Binary search | yes | O(log n) |
| Dictionary / set lookup | no | O(1) average |

- `linear_search` returns the first index, or `-1`.
- `find_by_id` returns the record or `None`.

## 7. Maximum / Minimum

```python
best = numbers[0]
for number in numbers:
    if number > best:
        best = number
```

- Check for an empty list first (`return None`).
- Track the **index** when you need the position.
- `second_max` keeps `first` and `second`. A repeated maximum counts twice.
- For a condition, start with `best = None` and test `best is None or number > best`.

## 8. Running Total

```python
total = 0
for number in numbers:
    total += number
    result.append(total)       # save after every item
```

The same shape gives running average, running maximum, running count and a bank balance (negative numbers are fine).

## 9. Two Pointer

| Variant | Example | Move |
|---|---|---|
| Opposite ends | reverse, palindrome, pair sum | `left += 1`, `right -= 1` |
| Same direction (slow / fast) | remove duplicates, move zeros | `slow` = write place, `fast` = scanner |
| Two lists | intersection of sorted lists | advance the smaller side |
| Fast moves 2, slow moves 1 | middle of a list | when `fast` reaches the end, `slow` is in the middle |

Pair sum on a **sorted** list: if the sum is too small move `left` up, if too big move `right` down. It is O(n) instead of O(n²).

## 10. Sliding Window

Fixed size `k`:

```python
window = sum(numbers[:k])
for i in range(k, len(numbers)):
    window += numbers[i] - numbers[i - k]     # add new, drop old
```

Variable size (grow with `right`, shrink with `left`):

```python
for right in range(len(data)):
    # add data[right]
    while window_is_invalid_or_big_enough:
        # remove data[left]; left += 1
```

- `longest_unique_substring`: shrink while the new character is already in the window.
- `shortest_subarray_with_sum`: shrink while the total is still `>= target`. It works only with **positive** numbers.
- Re-adding `sum(numbers[i:i+k])` for every window is O(n·k). That is not a sliding window.

## 11. Prefix Sum

```
prefix = [0, 10, 30, 60, 100]   for [10, 20, 30, 40]
range_sum(left, right) = prefix[right + 1] - prefix[left]
```

- Build once in O(n), answer each range query in O(1).
- **Subarrays with sum k** (prefix sum + hash map): `count += seen.get(prefix_sum - target, 0)`. It also works with negative numbers.
- **Difference array**: to add `v` to a range `[l, r]`, do `diff[l] += v; diff[r + 1] -= v`, then take a running total at the end. Many range updates cost O(1) each.

## 12. Binary Search

```python
left, right = 0, len(numbers) - 1
while left <= right:
    middle = (left + right) // 2
    if numbers[middle] == target:   return middle
    elif numbers[middle] < target:  left = middle + 1
    else:                           right = middle - 1
return -1
```

- **First occurrence:** when found, save the index and keep searching **left** (`right = middle - 1`).
- **Last occurrence:** when found, save it and keep searching **right** (`left = middle + 1`).
- **Insert position:** if not found, `left` is where it belongs.
- With duplicates, a plain binary search returns *any* matching index. `bisect.bisect_left` returns the first.
- **Search on the answer:** `int_sqrt(n)` searches the numbers `0..n` for the biggest `x` with `x*x <= n`. Use it for "smallest or biggest value that works".
- In Python `(left + right) // 2` cannot overflow.

## 13. Stack

- A list: `append()` pushes, `pop()` pops, `stack[-1]` peeks (all O(1)).
- Reverse: push everything, pop everything.
- Balanced brackets: push openers; on a closer, the stack top must be its partner. At the end the stack must be empty.
- **Monotonic stack** (`next_greater`): keep indexes; while the top is smaller than the new number, pop it and record the new number as its answer. O(n), because each index is pushed and popped once.

## 14. Queue

- `from collections import deque`. `append()` adds, `popleft()` removes, both O(1).
- `list.pop(0)` is O(n), so do not use a list as a big queue.
- **BFS** visits level by level and finds the **fewest steps** in an unweighted graph:

```python
queue = deque([start]); seen = {start}
while queue:
    node = queue.popleft()
    for neighbor in graph[node]:
        if neighbor not in seen:
            seen.add(neighbor)        # mark when ADDED
            queue.append(neighbor)
```

## 15. Recursion

1. **Base case**: when to stop.
2. **Recursive case**: call yourself with a smaller input.

| Function | Notes |
|---|---|
| `factorial(n)` | reject negative `n`, or it never stops |
| `fibonacci(n)` | O(2ⁿ), the same values are recalculated |
| `reverse(text)` | slicing makes it O(n²) |
| `flatten(nested)` | recursion on nested lists |
| `subsets(numbers)` | 2ⁿ results |

- Default recursion limit is about 1000 (`sys.getrecursionlimit()`).
- **Backtracking** = choose, explore, un-choose:

```python
current.append(x)       # choose
explore(next_index)     # explore
current.pop()           # un-choose
```

## 16. Divide and Conquer

Split, solve each part, combine.

| Algorithm | Time | Notes |
|---|---|---|
| Binary search | O(log n) | discard one half |
| Merge sort | O(n log n) | needs O(n) extra space; stable with `<=` |
| Quick sort | O(n log n) average, O(n²) worst | worst case: sorted input with the first item as pivot |
| `find_max` by halves | O(n) | combine with `max(left_result, right_result)` |

Recurrence for merge sort: `T(n) = 2·T(n/2) + O(n)`.

## 17. Greedy

At each step take the best choice **now** and never undo it.

- **Activity selection:** sort by earliest **end** time, take an activity if `start >= last_end`.
- **Max profit (many trades):** add every price rise.
- **Top k:** sort by score, take the first `k`.
- **Coin change:** works for coins like `[25, 10, 5, 1]`, but **fails** for `[4, 3, 1]` with amount 6: greedy gives `[4, 1, 1]` (3 coins), the best is `[3, 3]` (2 coins).
- Greedy is correct only when the best local choice is also part of a best overall answer. If you cannot argue that, use dynamic programming.

## 18. Dynamic Programming

Use it when sub-problems **repeat** and the best answer is built from best answers of smaller problems.

| Style | How | Example |
|---|---|---|
| Memoization (top-down) | recursion + cache | `fib_memo` |
| Tabulation (bottom-up) | fill a table from small to big | `fib_table`, `climb_stairs` |

- `fib_recursive` O(2ⁿ) → `fib_memo` / `fib_table` O(n).
- **Kadane** (`max_subarray`): `current = max(number, current + number)`: extend or start fresh. O(n), O(1).
- **`min_coins`**: `dp[a] = min(dp[a], dp[a - coin] + 1)`. O(amount × coins).
- **0/1 knapsack**: loop the capacity **backwards** so each item is used once (forwards would allow reuse). O(items × capacity).
- Use `cache=None` as the default argument (never `cache={}`, which is shared between calls).

## 19. Graph Traversal

A graph is a dictionary: `node -> list of neighbors`. Time O(V + E).

| Task | Tool |
|---|---|
| visit level by level / shortest path | BFS (queue) |
| go deep first, components, cycles | DFS (recursion) |
| groups of connected nodes | `count_components`: one DFS per unvisited node |
| cycle in an undirected graph | DFS: meeting a visited node that is **not the parent** means a cycle |

Always keep a `visited` set. Without it, a cycle (`A ↔ B`) loops forever. Use a `set`, not a list, so the check is O(1).

## 20. Tree Traversal

```
        A
       / \
      B   C
     / \
    D   E
```

| Order | Rule | Result |
|---|---|---|
| Preorder | node, left, right | A B D E C |
| Inorder | left, node, right | D B E A C |
| Postorder | left, right, node | D E B C A |
| Level order (BFS) | queue, row by row | A B C D E |

- `height(node) = 1 + max(height(left), height(right))`, and `0` for `None`.
- **BST:** left < node < right. The **inorder of a BST is sorted**. Insert and search take O(h): O(log n) for a balanced tree, O(n) for a skewed one.
- The list-concatenating versions (`left + [value] + right`) copy lists, which can be O(n·h). Using one shared `result` list and `append` keeps it O(n).

## 21. Solving a New Problem

1. Read the input and output. Restate the problem in your own words.
2. Work a small example by hand.
3. Say the **brute force** and its complexity.
4. Find the bottleneck and pick a pattern.
5. Write the code.
6. Test the edge cases: empty, one item, duplicates, negatives, very large.
7. State the final time and space complexity.

## Complexity Cheat Sheet

| Operation | Time |
|---|---|
| `list[i]`, `dict[key]`, `x in set` | O(1) average |
| `x in list`, `list.index(x)` | O(n) |
| `list.pop(0)`, `list.insert(0, x)` | O(n) |
| `deque.popleft()`, `deque.append()` | O(1) |
| `sorted(list)` | O(n log n) |
| two nested loops over n | O(n²) |
| halving the range each step | O(log n) |
| all subsets | O(2ⁿ) |

## Quick Revision

- Count → dict. Unique or membership → set.
- Sorted + pair → two pointers. Continuous part → sliding window.
- Range sums → prefix sum. Sorted / "smallest that works" → binary search.
- Brackets / next bigger → stack. Fewest steps → BFS with `deque`.
- Base case first in recursion. Greedy only when you can justify it; otherwise DP.
- Graph: `visited` set. Tree: inorder of a BST is sorted.
- Always state the complexity and check the empty input.