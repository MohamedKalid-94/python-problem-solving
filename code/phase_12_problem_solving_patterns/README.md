# Phase 12 - Problem Solving Patterns

## Overview

Most interview and real-world problems are one of about 20 patterns in disguise. This phase teaches each pattern with a short file: a one-line idea, a few small functions that take input and **return** a result, and `assert` checks at the bottom that prove the code works (including edge cases).

## What You Will Learn

- Recognize the pattern behind a problem
- Write the simple version first, then the faster one
- Use a dictionary, set, stack, queue, window or pointer for the job
- Handle edge cases (empty input, one item, `k` too big, no match)
- State the time and space complexity of your solution
- Know when a pattern does **not** work (for example greedy coin change)

## Folder Structure

```
phase_12_problem_solving_patterns/
├── 01_basic_patterns/
│   ├── 01_counter_pattern_complete.py
│   ├── 02_accumulator_pattern_complete.py
│   ├── 03_frequency_map_complete.py
│   ├── 04_filter_pattern_complete.py
│   ├── 05_transform_pattern_complete.py
│   ├── 06_search_pattern_complete.py
│   ├── 07_maximum_minimum_pattern_complete.py
│   └── 08_running_total_pattern_complete.py
├── 02_optimization_patterns/
│   ├── 09_two_pointer_pattern_complete.py
│   ├── 10_sliding_window_complete.py
│   ├── 11_prefix_sum_complete.py
│   └── 12_binary_search_logic_complete.py
├── 03_data_structure_patterns/
│   ├── 13_stack_pattern_complete.py
│   ├── 14_queue_pattern_complete.py
│   └── 15_recursion_pattern_complete.py
├── 04_advance_thinking/
│   ├── 16_divide_and_conquer_complete.py
│   ├── 17_greedy_thinking_complete.py
│   └── 18_dynamic_programming_introduction_complete.py
├── 05_traversal_patterns/
│   ├── 19_graph_traversal_introduction_complete.py
│   ├── 20_tree_traversal_introduction_complete.py
│   └── 21_problem_solving_real_world_problems_complete.py
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## Patterns at a Glance

| # | Pattern | Key Idea | Time | Space |
|---|---|---|---|---|
| 01 | Counter | add 1 when something appears | O(n) | O(k) |
| 02 | Accumulator | one result variable updated per item | O(n) | O(1) |
| 03 | Frequency map | item → count; equal maps mean "same" | O(n) | O(k) |
| 04 | Filter | keep items that pass a condition | O(n) | O(n) |
| 05 | Transform | convert every item | O(n) | O(n) |
| 06 | Search | linear, binary, hash lookup | O(n) / O(log n) / O(1) | O(1) |
| 07 | Max / Min | keep the best so far | O(n) | O(1) |
| 08 | Running total | result so far after each item | O(n) | O(n) |
| 09 | Two pointer | two indexes, no nested loop | O(n) | O(1) |
| 10 | Sliding window | add new item, remove old item | O(n) | O(1) |
| 11 | Prefix sum | O(1) range sums after O(n) setup | O(n) + O(1) per query | O(n) |
| 12 | Binary search | halve the range every step | O(log n) | O(1) |
| 13 | Stack | last in, first out | O(n) | O(n) |
| 14 | Queue | first in, first out (BFS) | O(n) | O(n) |
| 15 | Recursion | function calls itself on a smaller input | varies | O(depth) |
| 16 | Divide and conquer | split, solve, combine | O(n log n) for sorting | O(n) |
| 17 | Greedy | best choice now, never look back | usually O(n log n) | O(1) |
| 18 | Dynamic programming | save sub-answers, reuse them | O(n) to O(n·m) | O(n) |
| 19 | Graph traversal | BFS / DFS with a visited set | O(V + E) | O(V) |
| 20 | Tree traversal | preorder, inorder, postorder, level order | O(n) visits | O(h) |
| 21 | Real-world problems | pick the right pattern for the job | - | - |

## What Is In Each File

Each file has the same structure:

```python
"""One-line pattern idea. Time ..., space ..."""

def solve(data):          # takes input, returns a result (no print inside)
    ...

if __name__ == "__main__":
    assert solve([...]) == expected          # normal cases
    assert solve([]) == ...                  # edge cases
    print("... all checks passed")
```

## How to Run

```
cd code/phase_12_problem_solving_patterns/02_optimization_patterns
python 10_sliding_window_complete.py
```

If everything is correct it prints `Sliding window pattern: all checks passed`. If something is wrong, Python shows the exact `assert` line that failed.

## How to Study Each File

1. Read the one-line idea at the top.
2. Cover the code. For each function, try to write it from its name and the asserts at the bottom.
3. Run the file and fix any failing assert.
4. Add two asserts of your own, one of them an edge case.
5. A week later, rewrite the whole file from memory.

## Things You Should Know About These Files

- The BFS and graph functions mark a node as visited **when it is added to the queue**. This prevents duplicates and infinite loops on cycles.
- `select_activities` sorts by earliest end time and compares `start >= last_end`.
- `merge` uses `<=`, so merge sort keeps equal items in their original order (stable).
- Greedy coin change is wrong for `[4, 3, 1]` with amount `6`. `min_coins` (dynamic programming) fixes it.
- `pair_sum_sorted` returns **indexes**. `find_max([])` and `average([])` return `None`.

## Skills After This Phase

- Name the pattern behind a problem after reading it
- Write brute force first, then the optimized version
- Explain time and space complexity
- Handle edge cases on purpose
- Know the limits of greedy, recursion and sliding window