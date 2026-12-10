# Interview Questions & Answers - Loop Thinking

## Beginner

### 1. What is the difference between a `for` loop and a `while` loop?
A `for` loop goes through a sequence or a known number of steps. A `while` loop repeats as long as a condition is true, so it suits "until" situations.

### 2. What does `range(1, 11)` produce?
The numbers 1 to 10. The stop value is not included.

### 3. What do `break`, `continue` and `pass` do?
`break` stops the loop. `continue` skips the rest of the current round and goes to the next. `pass` does nothing and is a placeholder.

### 4. What is an infinite loop?
A loop that never ends, for example `while True:` without a `break`, or a `while` whose condition never becomes false.

### 5. How do you stop a program stuck in an infinite loop?
Press `Ctrl + C` in the terminal (it raises `KeyboardInterrupt`).

### 6. What is a nested loop?
A loop inside another loop. The inner loop runs completely for each step of the outer loop. It is used for patterns, grids and pairs.

### 7. How do you print on the same line?
`print(value, end="")`. A `print()` afterwards starts a new line.

## Intermediate

### 8. What does the `else` of a `for` loop do?
It runs when the loop finishes **without** hitting `break`. It is useful for "not found" cases in a search.

### 9. How does `break` behave in a nested loop?
It stops only the innermost loop that contains it. The outer loop continues.

### 10. What is a sentinel value?
A special value that tells a loop to stop, such as `0`, `-1` or `"quit"`. The loop reads the value, checks for the sentinel, and processes it only if it is not the sentinel.

### 11. What happens if the user types `abc` in `int(input())`?
`ValueError`. Handle it with `try / except ValueError` and ask again.

### 12. How do you write a menu that repeats until "Exit"?
Use `while True:`, print the options, read the choice, run the action, and `break` when the user picks Exit.

### 13. What is the common bug with `continue` in a `while` loop?
If the counter is updated after the `continue`, it never changes, and the loop gets stuck. Update the counter before `continue`.

### 14. What is an off-by-one error?
A loop that runs one time too many or too few, for example `range(1, 10)` when you want 1 to 10.

### 15. What are the typical loop patterns?
Counting, accumulating (sum), searching with a flag, filtering, finding a maximum, repeating and simulation.

## Advanced

### 16. What is wrong with the prime-number loop `for value in range(2, number)` with `else`?
For `0`, `1` and negative numbers the range is empty, so the `else` runs and prints "Prime Number". Add `if number < 2: not prime` first.

### 17. How can the prime check be made faster?
Loop only up to the square root of the number (`range(2, int(number ** 0.5) + 1)`), because a larger divisor always has a smaller partner.

### 18. What is the time complexity of nested loops?
O(n × m) for two loops over n and m items, and O(n²) when both go over the same list.

### 19. When would you use `while True` with `break`?
For menus, input validation and retry loops, where the number of rounds is not known in advance and you leave the loop when a condition inside is met.

### 20. Why use `for` instead of `while` when possible?
The loop variable and the end are handled for you, so there is no forgotten counter update and fewer infinite-loop bugs.

### 21. How do you limit login attempts?
Use a counter: `for attempt in range(3):` read the password, `break` on success, and use `else` (or a flag) to print "Account locked" after three failures.

### 22. How would you loop over a list with the index?
`for index, value in enumerate(items):` instead of `range(len(items))`.

## Practical Tasks

1. Print a star triangle with nested loops.
2. Search a list with `for ... else` and print "Not Found" when needed.
3. Write a sentinel loop that sums numbers and handles invalid input.
4. Check for a prime number correctly for 0, 1, 2 and 13.
5. Write a menu loop with Exit.
6. Explain the difference between `break` and `continue` with an example.