# Topic 07 - Strings

## Overview

A string is a sequence of characters. This topic covers creating strings, indexing and slicing, looping over strings, searching and replacing, formatting, splitting and joining, the common string methods, and small string algorithms (palindrome, anagram, character frequency, reverse words, validators, compression).

## What You Will Learn

- Creating strings with single, double and triple quotes, and escape characters
- Positive and negative indexing
- Slicing `[start:stop:step]` and reversing with `[::-1]`
- Looping over a string with `for`, `while` and `enumerate`
- `find`, `index`, `replace`, `count`
- Formatting with f-strings, `.format()`, `%` and alignment
- `split`, `splitlines`, `join`
- Case, check and strip methods
- String algorithms and input validation

## Folder Structure

```
07_strings/
├── 01_string_basics/         (4 scripts)
├── 02_indexing/              (4)
├── 03_slicing/               (4)
├── 04_string_iteration/      (4)
├── 05_searching_replacing/   (4)
├── 06_string_formatting/     (4)
├── 07_splitting_joining/     (4)
├── 08_string_methods/        (4)
├── 09_string_algorithms/     (4)
├── 10_string_patterns/       (5)
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## What Each Subfolder Shows

| Subfolder | Scripts and results |
|---|---|
| 01 Basics | `"Hello, Python!"`, single vs double quotes, multiline string with `"""`, escapes (`\n`, `\t`, `\"`, `\'`, `\\`) |
| 02 Indexing | `"Python"[0]` → `P`, `[-1]` → `n`, `"Programming"` first `P` / middle `a` / last `g`, `"Developer"` → `D v l r` |
| 03 Slicing | `"Python Programming"[0:6]` → `Python`, `[7:18]` → `Programming`, `"PythonProgramming"[::2]` → `PtoPormig`, `[1::2]` → `yhnrgamn`, `"Python"[::-1]` → `nohtyP` |
| 04 Iteration | `for`, `while` with an index, `enumerate` (`0 P`, `1 y`, ...), "Developer" letter by letter |
| 05 Search / replace | `find("Program")` → `7`, `find("Java")` → `-1`, `index("Python")` → `0`, `"I like Java".replace("Java", "Python")`, `"Programming".count("m")` → `2` |
| 06 Formatting | f-string, `"{} from {}".format(...)`, `%s` and `%d`, alignment `<15`, `^15`, `>15` |
| 07 Split / join | `split()` → `['Python', 'is', 'easy', 'to', 'learn']`, `splitlines()`, `", ".join(...)`, CSV line split on `,` |
| 08 Methods | `upper`, `lower`, `title`, `capitalize`, `swapcase`, `isalpha`, `isdigit`, `isalnum`, `islower`, `isupper`, `strip`, `lstrip`, `rstrip` |
| 09 Algorithms | palindrome (`input`), anagram (`input`), character frequency (`input`), reverse words → `learn to easy is Python` |
| 10 Patterns | vowel counter, word counter, password length check (8+), email check (`@` and `.`), string compression (`aaabbc` style, e.g. `m1a1d1a1m1` for "madam") |

## How to Run

```
cd code/phase_01_python_thinking_logic_building/07_strings/03_slicing
python 03_reverse_string.py
```

Scripts in folders 09 and 10 ask for input, so they wait for you to type.

## Things to Know About These Files

- **Strings are immutable.** Methods such as `upper()`, `strip()` and `replace()` return a **new** string. The original does not change, so `text.strip()` alone changes nothing unless you store the result.
- **Slicing never raises `IndexError`.** `text[7:100]` just stops at the end, but `text[100]` raises `IndexError`.
- **`find` returns `-1` and `index` raises `ValueError`** when the text is missing. The scripts only show the found case for `index`.
- **The multiline string** starts with a newline (the first line after `"""`), so `print` shows an empty line first.
- **Palindrome check is case- and space-sensitive.** "Madam" is not a palindrome here. Use `text.lower()` and remove spaces first.
- **Character frequency** counts with `text.count(character)` for each distinct character, which is O(n × k). It also counts spaces and is case-sensitive. `collections.Counter` (phase 3) is the one-pass version.
- **Email validation** only checks `"@" in email and "." in email`, so `@.` passes. Real validation is stricter (a regular expression or a library).
- **Password validation** only checks the length (8 or more).
- **Vowel counter** counts only `aeiou` after `lower()`.
- **`%` formatting** (`"Name: %s" % name`) is old style. Prefer f-strings.
- **CSV split** with `split(",")` breaks on commas inside quotes. Use the `csv` module for real files.
- Test string compression with an empty string and one-character strings.

## Skills After This Topic

- Index, slice, loop and format strings
- Use the main string methods correctly
- Solve basic string problems (palindrome, anagram, frequency)
- Validate text input and know the limits of simple checks