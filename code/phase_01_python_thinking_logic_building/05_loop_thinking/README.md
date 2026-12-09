# Topic 05 - Loop Thinking

## Overview

A loop repeats work. This topic teaches `for` and `while` loops, nested loops, loop control (`break`, `continue`, `pass`), the `for ... else` construct, infinite loops, sentinel loops and the most common loop patterns (counting, searching, filtering, repeating, simulation).

## What You Will Learn

- `for` with `range()` and `while` with a counter
- Nested loops for patterns and grids
- `break` (stop), `continue` (skip) and `pass` (do nothing)
- `for ... else`: the `else` runs when the loop was **not** stopped by `break`
- Infinite loops with `while True` and how to leave them
- Sentinel loops: repeat until the user types a stop value
- Loop patterns: counting, searching with a flag, filtering, repeating, simulation

## Folder Structure

```
05_loop_thinking/
├── 01_for_loop/            (4 scripts)
├── 02_while_loop/          (4)
├── 03_nested_loops/        (4)
├── 04_break_statement/     (4)
├── 05_continue_statement/  (4)
├── 06_pass_statement/      (4)
├── 07_loop_else/           (4)
├── 08_infinite_loops/      (4)
├── 09_sentinel_loops/      (4)
├── 10_loop_patterns/       (5)
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## What Each Subfolder Shows

| Subfolder | Scripts and results |
|---|---|
| 01 for | print `1..10`, even numbers `2, 4, ... 20` (`range(2, 21, 2)`), table of 5, sum of `1..10` → `55` |
| 02 while | print `1..10`, countdown `10..1` then "Blast Off!", sum until 10 → `55`, three guess attempts |
| 03 nested | triangle `1 / 12 / 123 / 1234 / 12345`, star triangle, 3×3 multiplication grid with tabs, coordinate pairs `(1,1) ... (3,3)` |
| 04 break | stop at 5 → `1 2 3 4`, search `18` → "Number Found", password check ("Checking: abc", then "Login Successful"), `break` in a nested loop |
| 05 continue | skip evens → `1 3 5 7 9`, skip negatives → `10 25 40`, skip the letter `a` in "kalid" → `k l i d`, skip invalid marks → `85 90 75` |
| 06 pass | empty `if`, empty loop, placeholder program, "Future logic will be added later." |
| 07 loop else | search `30` found, prime check of `13` → "Prime Number", login `kalid`, student `Kiran` |
| 08 infinite | `while True: print("Running...")` (never ends), `break` at 5, menu loop (type `2` to exit), counter to 10 |
| 09 sentinel | stop on `0`, on `quit`, on a negative number, on `-1` |
| 10 patterns | counting → `10`, searching with a flag, filtering odd numbers → `10 20 30`, repeating 5 times, traffic signals Red / Yellow / Green |

## How to Run

```
cd code/phase_01_python_thinking_logic_building/05_loop_thinking/01_for_loop
python 01_print_numbers.py
```

## Things to Know About These Files

- **`08_infinite_loops/01_basic_infinite_loop.py` never ends.** It prints "Running..." forever. Stop it with `Ctrl + C`. Do not run it from an editor that cannot be interrupted.
- **Sentinel scripts use `int(input())`.** Typing text such as `abc` raises `ValueError` and stops the program. Wrap the conversion in `try / except ValueError`.
- **`04_guess_attempts.py` does not read guesses.** It only counts attempts 1 to 3. A real guessing game compares each guess with a secret number.
- **The `for ... else` scripts only run the `break` path.** The `else` branch ("Number Not Found", "User Not Found") never prints with the sample data. Change the search value to see it.
- **Prime check bug for small numbers:** `for value in range(2, number)` is empty for `0`, `1` and negatives, so the `else` prints "Prime Number" for them. Add a check `number < 2` first. For speed, loop only up to the square root of the number.
- **`break` in a nested loop stops only the inner loop.** The `04_break_nested_loop.py` output is `1 2` on each of the three rows.
- **`pass` scripts print almost nothing.** `pass` is a placeholder so the code is valid while you write the real logic later.
- Some scripts write `total = total + number`. The shorter form is `total += number`.
- The multiplication table is fixed to 5. Change `table` to see another one.

## Skills After This Topic

- Choose between `for` and `while`
- Control loops with `break`, `continue` and `else`
- Print patterns with nested loops
- Write safe input loops with a stop value
- Spot infinite loops and off-by-one mistakes