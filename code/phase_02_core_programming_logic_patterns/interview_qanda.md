# Interview Questions & Answers - Core Programming Logic Patterns

## Beginner

### 1. What is the counter pattern?
A variable that starts at `0` and increases by 1 each time an item matches a condition. Example: counting the positive numbers in a list.

### 2. What is the accumulator pattern and what are the start values?
A variable that collects a result while looping. Start at `0` for sums, `1` for products, `""` for text, `[]` for lists. The start value must not change the result.

### 3. How do you find the largest number without `max()`?
Start with the first item as `largest`, loop through the list, and replace `largest` whenever you see a bigger number. Check for an empty list first.

### 4. What is the difference between filter and transform?
Filter keeps only some items (fewer in the result). Transform changes every item (the same number in the result).

### 5. What is a frequency map?
A dictionary that maps each item to how many times it appears: `freq[item] = freq.get(item, 0) + 1`.

### 6. How do you group items by a key?
Use a dictionary of lists: `groups.setdefault(key, []).append(item)`, or `defaultdict(list)`.

### 7. What is linear search and what is its time complexity?
Check the items one by one until you find the target. It is O(n) and works on any list.

## Intermediate

### 8. How is the first occurrence different from the last occurrence?
For the first occurrence you stop (`break`) at the first match. For the last occurrence you keep looping and overwrite the position every time you find a match.

### 9. Why does `max(frequency, key=frequency.get)` return only one item in a tie?
`max` returns the first item with the largest value. To get all tied items, find the maximum count first and then collect every key with that count.

### 10. How do you remove duplicates and keep the order?
Keep a `seen` set and a result list: add an item to both only if it is not in `seen`. This is O(n). Using `not in result_list` works but is O(n²).

### 11. What is the two-pointer technique?
Two indexes move through the data, often from both ends, so one pass is enough. Examples: palindrome check, reversing a list, merging two sorted lists, finding a pair with a given sum in a sorted list.

### 12. How does the two-pointer pair-sum work and when does it fail?
If the sum of `left` and `right` is too small, move `left` up. If it is too big, move `right` down. It only works on **sorted** data. On unsorted data the answer is wrong.

### 13. What is the sliding window pattern?
A window of fixed size moves over the data. Instead of adding all `k` items again, you add the new item and subtract the one that left: `window_sum += numbers[i] - numbers[i - k]`. That is O(n) instead of O(n × k).

### 14. How does the longest substring without repeating characters work?
Keep a set of the characters in the window. For each new character, remove characters from the left while the new one is already in the set, then add it and update the maximum length.

### 15. What is a prefix sum and why does the array start with 0?
`prefix[i]` is the sum of the first `i` items. The leading 0 makes the formula `prefix[right + 1] - prefix[left]` work for ranges that start at index 0.

### 16. When is a prefix sum better than a loop?
When you answer many range-sum queries. Building the prefix array costs O(n) once and each query is O(1). A loop costs O(n) per query.

### 17. Why are dictionaries and sets fast for lookups?
They use hashing: `key in dictionary` takes O(1) on average, while `item in list` scans the list in O(n).

## Advanced

### 18. What happens when you call the sliding window code with `k` larger than the list?
`sum(numbers[:k])` sums the whole list and the loop `range(k, len(numbers))` does not run, so you get a wrong answer without an error. Validate `0 < k <= len(numbers)`.

### 19. What edge cases should every pattern handle?
Empty input (`numbers[0]` raises `IndexError`, an average raises `ZeroDivisionError`), a value that is not found, a single item, duplicates and ties, negative numbers, unsorted data, and invalid parameters like a wrong `k`.

### 20. Why is index mapping risky with duplicate values?
`index_map[value] = index` overwrites earlier entries, so only the **last** index is kept. Store a list of indexes, or check `if value not in index_map` to keep the first.

### 21. How would you detect the first duplicate in one pass?
Keep a `seen` set. For each item, if it is already in `seen` it is the first duplicate. Otherwise add it. O(n) time, O(n) space.

### 22. How would you solve Two Sum on unsorted data?
Loop once and keep a dictionary of value → index. For each number, check whether `target - number` is already in the dictionary. This is O(n). A nested loop is O(n²).

### 23. What is the time complexity of comparing every pair of elements?
O(n²) (about n × (n - 1) / 2 pairs). `for j in range(i + 1, n)` avoids repeating pairs and comparing an item with itself.

### 24. How do you count changes in a sequence (state tracking)?
Remember the previous value, compare each current value with it, increase a counter when they differ, then update the previous value. `[Red, Red, Green, Green, Yellow, Red]` has 3 changes.

### 25. Why is the "cache example" in the script not really a cache?
It calculates and stores one value. A real cache is checked **before every calculation** (`if key in cache: return cache[key]`), and large caches also need a size limit (an LRU policy).

### 26. How do you model a simulation such as a bank account or a robot?
Keep the state in variables (`balance`, `position`), loop through the events, and update the state with clear rules. Add rules for invalid events, for example reject a withdrawal that would make the balance negative.

### 27. Which pattern would you use for each of these?
Count words: counter or frequency map. Longest streak of increases: state tracking. Many range sums: prefix sum. Group students by grade: grouping. Pair with a given sum in sorted data: two pointers. Maximum sum of 3 consecutive days: sliding window. Duplicates: hash set.

### 28. Why is `number not in unique_list` slow for big lists?
`in` on a list scans from the start every time, so the whole loop is O(n²). A set makes each check O(1) on average.

### 29. Why should money calculations like `amount * 83.50` use care?
Floats cannot represent every decimal exactly, so small errors appear (`0.1 + 0.2` is `0.30000000000000004`). For money use integers (paise or cents) or `decimal.Decimal`.

### 30. How do you move from these scripts to professional code?
Put each pattern in a **function** that takes input and returns a result, validate the input, handle the empty and not-found cases, add `assert` checks or tests, and state the time and space complexity. Phase 12 does this for the same patterns.

## Practical Tasks

1. Write a function that counts positive numbers and handles an empty list.
2. Remove duplicates from a list in O(n) and keep the order.
3. Find a pair with a target sum in sorted data with two pointers.
4. Find the maximum sum of `k` consecutive numbers in O(n).
5. Answer 5 range-sum queries with a prefix array.
6. Solve Two Sum with a dictionary.
7. Group names by their first letter.
8. Count how many times a list of states changes.