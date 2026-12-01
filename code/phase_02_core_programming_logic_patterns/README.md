# Phase 2 - Core Programming Logic Patterns

## Overview

Most programming problems are a small number of **patterns** in disguise. This phase teaches 15 basic patterns with tiny, runnable scripts: counting, accumulating, finding the largest, searching, filtering, transforming, frequency maps, grouping, two pointers, sliding window, prefix sums, hash maps, nested loops, state tracking and simulation. Each script solves one small problem with plain loops, so you see the logic before you use shortcuts.

## What You Will Learn

- Recognize which pattern a problem needs
- Write the loop for each pattern from memory
- Pick the right start value (`0`, `1`, `first item`, `False`, `{}`, `[]`)
- Use dictionaries and sets to make code faster
- Replace nested loops with two pointers, a sliding window or prefix sums
- Track state while looping (previous value, flags, counters)
- Estimate the time and space cost of a solution
- Know the edge cases of each pattern (empty input, no match, wrong `k`)

## Folder Structure

```
phase_02_core_programming_logic_patterns/
├── 01_counter_pattern/            (4 scripts)
├── 02_accumulator_pattern/        (4)
├── 03_max_min_pattern/            (4)
├── 04_search_pattern/             (5)
├── 05_filter_pattern/             (4)
├── 06_transform_pattern/          (4)
├── 07_frequency_map_pattern/      (5)
├── 08_grouping_pattern/           (4)
├── 09_two_pointer_pattern/        (5)
├── 10_sliding_window_pattern/     (4)
├── 11_prefix_sum_pattern/         (3)
├── 12_hash_map_thinking/          (4)
├── 13_nested_loop_thinking/       (4)
├── 14_state_tracking_pattern/     (4)
├── 15_simulation_pattern/         (5)
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## The 15 Patterns

| # | Pattern | Scripts and results |
|---|---|---|
| 01 | Counter | positive numbers in `[-5, 10, 0, 8, -2, 15, -7, 4]` → `4`; vowels in "Python Programming" → `4`; words in "Python is easy to learn" → `5`; evens in `[12, 5, 8, 9, 14, 21, 18]` → `4` |
| 02 | Accumulator | sum of `[10, 20, 30, 40, 50]` → `150`; product of `[2, 3, 4, 5]` → `120`; average of `[80, 90, 75, 85, 70]` → `80.0`; running total of `[10, 20, 30, 40]` → `10, 30, 60, 100` |
| 03 | Max / Min | largest `99`, smallest `8`, highest salary `73000`, longest word `Programming` |
| 04 | Search | element found, `Banana` exists, linear search index `3`, first occurrence `1`, last occurrence `5` |
| 05 | Filter | remove `None` → `[10, 25, 40, 55]`; unique in order → `[10, 20, 30, 40, 50]`; positives `[5, 8, 12, 20]`; evens `[8, 20, 22, 40]` |
| 06 | Transform | ×2 → `[20, 40, 60, 80, 100]`; squares `[4, 16, 36, 64]`; uppercase; USD → INR at 83.50 → `[835.0, 2087.5, 4175.0, 8350.0]` |
| 07 | Frequency map | `{1: 1, 2: 2, 3: 3, 4: 1}`; characters of "programming"; words; most repeated `5` (count `4`); text histogram |
| 08 | Grouping | students by grade, employees by department, products by category, books by category |
| 09 | Two pointer | palindrome "madam", reverse → `[50, 40, 30, 20, 10]`, merge two sorted lists, remove duplicates from sorted list, pair with sum 10 → `2 8` |
| 10 | Sliding window | max sum of 3 → `9`; longest substring without repeats in "abcabcbb" → `3`; moving average → `20.0, 30.0, 40.0`; minimum sum of 3 → `7` |
| 11 | Prefix sum | range sum (1..3) of `[10, 20, 30, 40, 50]` → `90`; cumulative totals; queries `(0,2)=12`, `(1,4)=28`, `(2,3)=14` |
| 12 | Hash map thinking | fast lookup `Bob`, cache `{5: 25}`, index map `{10: 0, 20: 1, 30: 2, 40: 3}`, first duplicate `2` |
| 13 | Nested loops | print a matrix, traverse a grid with `(row, column)`, 5×5 star square, all pairs `(2,4) (2,6) (4,6)` |
| 14 | State tracking | previous / current, increasing / decreasing (`Increasing, Decreasing, Increasing`), negative flag `True`, traffic signal changes `3` |
| 15 | Simulation | ATM withdrawal (balance `3800`), traffic light, game score `40`, robot position `2`, bank balance `2000` |

## How to Run

Every file is a plain script with the data written at the top:

```
cd code/phase_02_core_programming_logic_patterns/01_counter_pattern
python 01_count_positive_numbers.py
```

## Things to Know About These Files

- **The scripts have no functions and use fixed data.** They are easy to read but cannot be reused or tested. Phase 12 turns the same patterns into functions with checks.
- **Empty input crashes some patterns.** `numbers[0]` on an empty list raises `IndexError` (largest, smallest, longest word, remove duplicates from a sorted list). Averages divide by `len(numbers)` and raise `ZeroDivisionError` on an empty list.
- **Some scripts stay silent when nothing is found.** The first-occurrence script and the sorted pair-sum script print nothing if the value or pair does not exist.
- **The sliding-window scripts do not check `k`.** If `k` is bigger than the list, `sum(numbers[:k])` just sums the whole list and the answer is wrong, without an error.
- **Remove duplicates (filter pattern)** uses `number not in unique_numbers`, which scans the list each time: O(n²). A `seen` set keeps the order and makes it O(n).
- **Ties:** with `>` the first largest item or first longest word wins. `max(frequency, key=frequency.get)` also returns the first one in a tie.
- **Index mapping** keeps only the **last** index of a repeated value (`[10, 20, 10]` gives `{10: 2, 20: 1}`).
- **The "Cache Example" is a single calculation**, not a reusable cache. A real cache is checked before every calculation.
- **"Traffic Light", "Game Simulation" and "Robot Movement"** are simple loops. A real traffic light would be a state machine that switches between states in order.
- **Money and rates** (`amount * 83.50`) use floats. For real money use integers or `Decimal`.
- The running-total script (02) and the cumulative-total script (11) use the same loop. The prefix-sum idea is that you **store** the totals and reuse them for range queries.

## Skills After This Phase

- Solve small problems with loops and the right pattern
- Use dictionaries, sets and prefix sums to avoid slow nested loops
- Handle empty input and "not found" cases
- Move on to phase 3 (data structures) and phase 12 (patterns as functions)