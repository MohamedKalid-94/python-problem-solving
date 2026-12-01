# Notes - Core Programming Logic Patterns

## How to Choose a Pattern

| If the problem says... | Pattern |
|---|---|
| how many / count | Counter |
| total, product, average, running total | Accumulator |
| largest, smallest, best, longest | Max / Min |
| does it exist / where is it | Search |
| keep only / remove | Filter |
| convert every item | Transform |
| how often does each item appear | Frequency map |
| put items into categories | Grouping |
| sorted data, both ends, pair | Two pointer |
| a continuous part of fixed size | Sliding window |
| many range sums | Prefix sum |
| fast lookup, duplicates, "have I seen this?" | Hash map |
| compare every pair, grid, matrix | Nested loops |
| compare with the previous item, count changes | State tracking |
| model a process over time | Simulation |

## 01 Counter

```python
count = 0
for number in numbers:
    if number > 0:          # the condition changes: > 0, % 2 == 0, in "aeiou"
        count += 1
```

- Start at `0`. Add 1 each time the condition is true.
- Vowels: `for character in text.lower(): if character in "aeiou"`.
- Words: `len(sentence.split())` (the loop that adds 1 per word does the same). `split()` handles extra spaces.
- Time O(n), space O(1).

## 02 Accumulator

```python
total = 0                    # sum starts at 0
product = 1                  # product starts at 1
for number in numbers:
    total += number
    product *= number
average = total / len(numbers)       # guard: len(numbers) == 0
```

- The start value must not change the result: `0` for addition, `1` for multiplication.
- A running total prints or stores the total **inside** the loop: `10, 30, 60, 100`.
- Built-ins do the same: `sum()`, `math.prod()`.

## 03 Max / Min

```python
largest = numbers[0]             # start with the first item (guard: empty list)
for number in numbers:
    if number > largest:
        largest = number
```

- Smallest: use `<`. Longest word: compare `len(word) > len(longest)`.
- Strict `>` keeps the **first** item when there is a tie.
- Highest salary uses the same loop. If you also need *who*, track the name too.
- Built-ins: `max(numbers)`, `max(words, key=len)`.

## 04 Search

```python
found = False
for number in numbers:
    if number == target:
        found = True
        break                    # stop as soon as you find it
```

| Task | How |
|---|---|
| exists? | `target in numbers` or a flag with `break` |
| position | `for index in range(len(numbers))`, `position = -1` if not found |
| first occurrence | stop (`break`) at the first match |
| last occurrence | keep updating `position` through the whole list |

- Linear search is O(n). On **sorted** data binary search is O(log n) (phase 12).
- Always handle "not found" (print a message or return `-1`).

## 05 Filter

```python
positive_numbers = []
for number in numbers:
    if number > 0:
        positive_numbers.append(number)
```

- A filter builds a **new** list with fewer (or equal) items.
- Remove `None`: `if item is not None`. This keeps `0` and `False`.
- Remove duplicates, keep order:

```python
seen = set()
unique = []
for number in numbers:
    if number not in seen:
        seen.add(number)
        unique.append(number)
```

`number not in unique_list` also works but is O(n²).

## 06 Transform

```python
doubled = []
for number in numbers:
    doubled.append(number * 2)
```

- The new list has the **same length**. The original is unchanged.
- Examples: ×2, squares (`number ** 2`), `language.upper()`, currency (`amount * exchange_rate`).
- Filter changes **how many** items. Transform changes **what they look like**.

## 07 Frequency Map

```python
frequency = {}
for item in items:
    frequency[item] = frequency.get(item, 0) + 1
```

- `get(item, 0)` returns `0` the first time an item is seen.
- Characters: loop over a string. Words: loop over `sentence.split()`.
- Most repeated: `max(frequency, key=frequency.get)` (first one in a tie).
- Histogram: `print("*" * value)`.
- `collections.Counter` does this in one line (phase 3).

## 08 Grouping

```python
groups = {}
for name, grade in students:
    groups.setdefault(grade, []).append(name)
```

- `setdefault(key, [])` creates the list the first time, then returns it so `append` works.
- Result: `{'A': ['Alice', 'Charlie'], 'B': ['Bob'], 'C': ['David']}`.
- `defaultdict(list)` is the shorter form (phase 3).

## 09 Two Pointers

```python
left, right = 0, len(items) - 1
while left < right:
    ...
    left += 1
    right -= 1
```

| Problem | Idea |
|---|---|
| palindrome | compare `text[left]` and `text[right]`, move inward |
| reverse | swap `items[left]` and `items[right]`, move inward |
| merge two sorted lists | one pointer per list, append the smaller, then append the rest |
| remove duplicates (sorted) | keep `numbers[i]` only if it differs from `numbers[i - 1]` |
| pair with a target sum (sorted) | sum too small: `left += 1`; too big: `right -= 1` |

- The pair-sum version needs **sorted** data and is O(n) instead of O(n²).
- Palindrome check is case- and space-sensitive.

## 10 Sliding Window

```python
window_sum = sum(numbers[:k])
maximum = window_sum
for i in range(k, len(numbers)):
    window_sum += numbers[i]         # add the new item on the right
    window_sum -= numbers[i - k]     # remove the old item on the left
    maximum = max(maximum, window_sum)
```

- O(n) instead of O(n × k): you never re-add all `k` items.
- Maximum / minimum sum of `k` items, moving average (`window_sum / k`).
- Longest substring without repeats: a window that **grows** with `right` and **shrinks** with `left` while a duplicate is inside, using a `set`.
- Check `0 < k <= len(numbers)` first, or the result is wrong.

## 11 Prefix Sum

```python
prefix = [0]
for number in numbers:
    prefix.append(prefix[-1] + number)
range_sum = prefix[right + 1] - prefix[left]      # sum of numbers[left..right]
```

- `prefix[i]` is the sum of the first `i` items. The leading `0` makes the formula work.
- Build once in O(n), answer every query in O(1). Without it each query is O(n).
- Example: `[2, 4, 6, 8, 10]` → `(0,2)=12`, `(1,4)=28`, `(2,3)=14`.

## 12 Hash Map Thinking

- A dictionary or set finds a key in O(1) on average, a list takes O(n).
- Fast lookup: `if student_id in students: students[student_id]`.
- Cache: check the dictionary first, calculate only if missing, then store.
- Index mapping: `{value: index}`. If a value repeats, the **last** index wins.
- Duplicate detection: keep a `seen` set (or dictionary). If an item is already in it, it is a duplicate.
- This is the idea behind Two Sum (phase 12).

## 13 Nested Loops

```python
for row in range(len(grid)):
    for column in range(len(grid[row])):
        print(grid[row][column])

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):      # every pair once
        print(numbers[i], numbers[j])
```

- Matrix: outer loop = rows, inner loop = columns.
- Pattern printing: `print("*", end=" ")` inside, `print()` after each row.
- Time O(n × m) for a grid, O(n²) for all pairs. If the pair check can be done with a dictionary, a single loop is faster.

## 14 State Tracking

```python
previous = numbers[0]
for current in numbers[1:]:
    ...          # compare current with previous
    previous = current
```

- Remember the previous value (or a flag) between iterations.
- Increasing / decreasing / no change.
- Flag: `found_negative = False`, set to `True` and `break`.
- Count changes: `[Red, Red, Green, Green, Yellow, Red]` has `3` changes.
- Guard an empty list before `numbers[0]`.

## 15 Simulation

- Keep the **state** in variables (`balance`, `position`, `score`) and **update it by rules** inside a loop.
- ATM: `if withdraw <= balance: balance -= withdraw` (balance `3800`).
- Robot: `RIGHT` adds 1, `LEFT` subtracts 1 (final position `2`).
- Bank: `balance += transaction` for deposits and withdrawals (final `2000`).
- Game: add the points (final score `40`).
- Real simulations also need rules for invalid input (for example withdrawing a negative amount).

## Complexity Cheat Sheet

| Pattern | Time | Space |
|---|---|---|
| counter, accumulator, max / min, filter, transform | O(n) | O(1) / O(n) |
| linear search | O(n) | O(1) |
| frequency map, grouping, hash map | O(n) | O(n) |
| two pointers | O(n) | O(1) |
| sliding window | O(n) | O(1) |
| prefix sum | O(n) build, O(1) per query | O(n) |
| nested loops | O(n × m) / O(n²) | O(1) |
| state tracking | O(n) | O(1) |

## Edge Cases to Always Check

| Case | What can go wrong |
|---|---|
| empty list | `numbers[0]` raises `IndexError`; average raises `ZeroDivisionError` |
| value not found | the script prints nothing, or returns the wrong thing |
| one item | two-pointer and window loops may not run |
| `k` larger than the list | the window result is wrong without an error |
| duplicates / ties | first, last or overwritten value |
| negative numbers | positive-only assumptions fail |
| unsorted data | two-pointer pair sum and binary search give wrong answers |

## Quick Revision

- Counter starts at 0, accumulator at 0 or 1, max / min at the first item, search with a flag and `break`.
- Filter keeps some items, transform changes every item.
- Frequency map: `get(item, 0) + 1`. Grouping: `setdefault(key, []).append(item)`.
- Two pointers on sorted data, sliding window add-new-remove-old, prefix sum `prefix[r + 1] - prefix[l]`.
- Dictionaries and sets turn O(n) lookups into O(1).
- Always handle empty input and "not found".