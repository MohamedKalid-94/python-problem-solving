# Phase 4 - Comprehensions

## Overview

A comprehension builds a list, dictionary or set from another iterable in **one readable expression**, instead of a loop with `append()`. This phase covers list, dictionary, set, nested and conditional comprehensions with real-world examples (data cleaning, API responses, files, AI/RAG documents, tokens, embeddings).

## What You Will Learn

- The syntax of list, dictionary and set comprehensions
- Transforming, filtering and replacing values
- `if` as a filter and `if ... else` as an expression, and where each one goes
- Several conditions, nested loops, flattening and matrices
- Building dictionaries from lists, `enumerate` and `zip`
- Removing duplicates and finding unique values with sets
- When a comprehension is a good idea and when it is not
- Time and space complexity

## Folder Structure

```
phase_04_comprehensions/
├── 01_list_comprehension_complete.py
├── 02_dictionary_comprehension_complete.py
├── 03_set_comprehension_complete.py
├── 04_nested_comprehension_complete.py
├── 05_conditional_comprehension_complete.py
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## What Is In Each File

| File | Examples |
|---|---|
| 01 List | loop vs comprehension, squares, `price * 0.9`, characters, `upper()`, evens / odds, remove empty strings, multiple conditions, `"Even" if ... else "Odd"`, flatten, common elements, `.py` files, RAG documents, tokens, replace values |
| 02 Dictionary | `{x: x * x}`, `enumerate`, transform values, filter, swap keys and values, character frequency, `zip`, nested dictionary, API response mapping, token IDs |
| 03 Set | unique values, squares, evens / odds, unique characters, common characters, file extensions, unique words, unique emails, roles, topics, membership test |
| 04 Nested | `(row, col)` pairs, matrix creation, flatten matrix, Cartesian product, multiplication table, nested dictionary data, image pixels, embeddings, RAG chunks |
| 05 Conditional | filtering with `if`, `if ... else`, grades, multiple conditions, remove `None`, replace missing values, string validation, active users, API cleaning, tokens, conditional dictionary |

## Expected Results of Some Examples

| Example | Output |
|---|---|
| `[x for x in range(1, 50) if x % 2 == 0 if x % 5 == 0]` | `[10, 20, 30, 40]` |
| `["Pass" if m >= 50 else "Fail" for m in [95, 80, 60, 40, 20]]` | `['Pass', 'Pass', 'Pass', 'Fail', 'Fail']` |
| flatten `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]` | `[1, 2, 3, 4, 5, 6, 7, 8, 9]` |
| `{name: score ... if score >= 50}` for Alice 90, Bob 45, Chris 75, David 30 | `{'Alice': 90, 'Chris': 75}` |
| `[x * 10 if x > 3 else x for x in [1, 2, 3, 4, 5]]` | `[1, 2, 3, 40, 50]` |
| `[[pixel / 255 for pixel in row] for row in image]` | values between `0.0` and `1.0` |

## How to Run

```
cd code/phase_04_comprehensions
python 01_list_comprehension_complete.py
```

Each file prints a titled section for every example.

## Things to Know About These Files

- **Set order changes between runs.** The output of a set of strings (unique characters, uppercase languages, roles, tokens) and of `{char: text.count(char) for char in set(text)}` can come out in a different order every time. String hashes are randomized per run. Use `sorted(...)` when you need a stable order.
- **`text.count(char)` inside a comprehension** scans the whole text for every character, so it is O(n × k). `collections.Counter(text)` does the job in one pass.
- **`[x for x in list1 if x in list2]`** checks membership in a list, which is O(n × m). Convert `list2` to a set first (`s2 = set(list2)`) to make each check O(1).
- **Swapping keys and values** (`{value: key ...}`) loses entries when two keys have the same value. Later keys overwrite earlier ones.
- **`price * 0.9`** gives floats (`90.0`, `180.0`). For real money use integers or `Decimal`.
- **The `if ... else` expression goes before `for`; a filtering `if` goes after.** Mixing them up is the most common syntax error.
- **Nested comprehension order:** the outer loop comes first, exactly like the nested `for` loops.
- **Readability:** more than two loops or conditions is usually clearer as a normal loop.
- If your pasted copy of file 03 shows `{emailf or email in emails}`, fix it to `{email for email in emails}`.

## Skills After This Phase

- Convert loops into comprehensions and back
- Choose between list, dictionary and set comprehensions
- Filter and transform data in one expression
- Flatten nested data and build matrices
- Know the cost and the limits of comprehensions