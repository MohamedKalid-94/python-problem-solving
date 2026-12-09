# Notes - Loop Thinking

## 1. for Loop

```python
for number in range(1, 11):       # 1, 2, ... 10
    print(number)
```

| `range` | Gives |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 11)` | 1 to 10 (the stop value is **not** included) |
| `range(2, 21, 2)` | 2, 4, 6, ... 20 (step 2) |
| `range(10, 0, -1)` | 10 down to 1 |

- Use `for` when you know **how many times** or you have a collection to walk through.
- Loop over a list or string directly: `for character in "kalid":`.
- Sum with a variable: `total = 0` then `total += number` (sum of 1..10 is `55`).
- Multiplication table: `print(table, "x", number, "=", table * number)`.

## 2. while Loop

```python
number = 1
while number <= 10:
    print(number)
    number = number + 1           # without this the loop never ends
```

- Use `while` when you repeat **until a condition changes** (attempts, input, a limit).
- Three parts: a start value, a condition, and a **change** inside the loop.
- Countdown: `while count >= 1: ... count = count - 1`, then print "Blast Off!" after the loop.
- Forgetting to change the variable gives an infinite loop.

## 3. Nested Loops

```python
for row in range(1, 6):
    for column in range(1, row + 1):
        print("*", end="")
    print()
```

- The inner loop runs completely for each step of the outer loop.
- `print(..., end="")` stays on the same line. `print()` starts a new line.
- Triangle: the inner range depends on the row (`range(1, row + 1)`).
- Grid: `row * column` with `end="\t"` gives a tab-separated multiplication table.
- Coordinates: `for x ...: for y ...:` gives all 9 pairs. Time is O(n × m).

## 4. break

```python
for number in range(1, 11):
    if number == 5:
        break                      # leave the loop now
    print(number)                  # prints 1 2 3 4
```

- `break` stops the **nearest** loop immediately.
- Use it when you found what you need (search, password match).
- In a nested loop it only leaves the inner loop.

## 5. continue

```python
for number in range(1, 11):
    if number % 2 == 0:
        continue                   # skip the rest of this round
    print(number)                  # 1 3 5 7 9
```

- `continue` jumps to the next round of the loop.
- Use it to skip unwanted items: negative numbers, a character, marks outside 0-100 (`mark < 0 or mark > 100`).
- In a `while` loop update the counter **before** `continue`, or the loop can get stuck.

## 6. pass

```python
if age >= 18:
    pass                           # logic will be added later
```

- `pass` does nothing. It is a placeholder, because an empty block is a syntax error.

## 7. for ... else

```python
for number in numbers:
    if number == search:
        print("Found")
        break
else:
    print("Not Found")            # runs only if the loop ended WITHOUT break
```

- The `else` belongs to the **loop**, not to the `if`.
- Prime check:

```python
for value in range(2, number):
    if number % value == 0:
        print("Not a Prime Number")
        break
else:
    print("Prime Number")
```

Check `number < 2` first, because `range(2, 1)` is empty and the `else` would print "Prime Number" for 0 and 1.

## 8. Infinite Loops

```python
count = 1
while True:
    print("Count:", count)
    if count == 5:
        break
    count = count + 1
```

- `while True` repeats until a `break` (or `return`).
- An accidental infinite loop is a bug (the condition never becomes false). Stop it with `Ctrl + C`.
- Menus use this pattern: show the menu, read a choice, `break` on "Exit".

## 9. Sentinel Loops

```python
while True:
    number = int(input("Enter a number (0 to stop): "))
    if number == 0:
        break
    print("You entered:", number)
```

- A **sentinel** is a special value that means "stop" (`0`, `-1`, `"quit"`, a negative number).
- Read first, test the sentinel, then process.
- `int(input())` crashes on text. Use:

```python
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Please type a number")
    continue
```

## 10. Loop Patterns

| Pattern | Idea |
|---|---|
| counting | `count = 0`, then `count += 1` in the loop |
| searching | `found = False`, set `True` and `break` when found |
| filtering | `if condition: continue` (skip) or collect matching items |
| repeating | `for count in range(5): print("Welcome to Python")` |
| simulation | loop through states (`Red`, `Yellow`, `Green`) |

These patterns return in phase 2 (core logic patterns).

## Common Mistakes

| Mistake | Result |
|---|---|
| no change of the loop variable in `while` | infinite loop |
| `range(1, 10)` when you want 1 to 10 | the 10 is missing (off by one) |
| `break` expected to leave both loops | only the inner loop stops |
| `continue` before updating the counter | stuck loop |
| `int(input())` with text | `ValueError` |
| `else` of `for` confused with the `if` | wrong message |

## Quick Revision

- `for` for known counts or collections. `while` for "until".
- `range(start, stop, step)` never includes `stop`.
- `break` leaves the loop, `continue` skips a round, `pass` does nothing.
- `for ... else`: the `else` runs when there was no `break`.
- A sentinel value ends an input loop. Validate the input.
- Nested loops multiply the work: O(n × m).