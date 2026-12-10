# Interview Questions & Answers - Decision Making

## Beginner

### 1. What is a decision-making statement?
A statement that runs a block of code only when a condition is true: `if`, `if / else` and `if / elif / else`.

### 2. How does Python know which lines belong to an `if`?
By **indentation** (usually 4 spaces) after the line that ends with a colon.

### 3. What is the difference between `if` and `if / else`?
`if` runs a block only when the condition is true. `if / else` also runs another block when it is false, so exactly one of them runs.

### 4. What does `elif` do?
It adds another condition that is checked only when the earlier ones were false. Python runs the first true block and skips the rest.

### 5. Is `else` required?
No. It is the default case when none of the conditions were true.

### 6. What is a nested `if`?
An `if` inside another `if`. The inner check runs only when the outer one is true.

### 7. What values are false in a condition?
`False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}` and `set()`. Other values are true.

## Intermediate

### 8. Why does the order of `elif` blocks matter?
The first true condition wins. If `marks >= 50` comes before `marks >= 90`, a mark of 95 gets the lower grade, so check the highest or most specific range first.

### 9. What is the difference between several `if`s and an `if / elif` chain?
Separate `if`s are all checked, so several blocks can run. In an `if / elif` chain only the first true block runs.

### 10. When would you use `and` instead of a nested `if`?
When both conditions only decide the same outcome and there is no `else` for the inner one: `if username == "admin" and password == "1234":`. It is shorter and flatter.

### 11. What is a guard clause?
A check at the start of a function that rejects invalid input right away with `return` (or `raise`), so the main logic is not nested inside several `if`s.

### 12. Why are guard clauses better than deep nesting?
The "normal" path stays at the left margin, each rule is separate and easy to read, and adding a rule does not add another indentation level.

### 13. Why are the "guard clause" scripts in this folder `if / elif / else` chains?
Scripts have no function to `return` from, so they check the invalid cases first and put the success message in `else`. Wrapped in a function, each check can use an early `return`.

### 14. What is the conditional expression?
`status = "Passed" if marks >= 50 else "Failed"`. It chooses between two values in one line.

### 15. Why is `if flag == False:` discouraged?
It is redundant. Write `if not flag:`. Comparing to `True` / `False` also fails for other truthy or falsy values.

### 16. What is the difference between `>` and `>=` in a rule like "age 18 or above"?
`age >= 18` includes 18. `age > 18` excludes it. Boundary values are where most decision bugs hide, so test 17, 18 and 19.

## Advanced

### 17. How do you test an `if / elif / else` function?
Give at least one input for every branch, test every boundary value (49, 50, 51), and test invalid and empty input.

### 18. How can you replace a long `elif` chain?
For exact matches use a dictionary (`{"gold": 20, "silver": 10}` with `.get(key, 0)`) or `match` / `case` (Python 3.10+). For ranges keep `if / elif` or use `bisect` on a sorted list of limits.

### 19. How do you avoid deeply nested conditions?
Use guard clauses with early `return`, combine conditions with `and` / `or`, or move each check into a small function with a clear name.

### 20. What happens with `if a or b == 5`?
It means `a or (b == 5)`, not `(a or b) == 5`. Use parentheses or write each comparison fully: `if a == 5 or b == 5`.

### 21. How would you validate a username properly?
Strip it, then check it is not empty, has no spaces and has the required length. A whitespace-only string such as `"   "` is truthy, so check `username.strip()`.

### 22. How do you report all validation errors instead of the first one?
Collect messages in a list (`errors.append("Invalid email")`) while checking each rule with separate `if`s, then return or print the list.

### 23. Why are plain text passwords in login examples a bad idea in real code?
Anyone who reads the code or the database sees them. Real programs store a salted hash and compare hashes.

### 24. What is a decision tree in code?
A series of nested or chained questions where each answer leads to another question or to a final result, such as promotion rules based on experience, rating and attendance. You can often flatten it with guard clauses.

## Practical Tasks

1. Write a grade function with `if / elif / else` and test the boundaries.
2. Rewrite a nested login check with `and` and with guard clauses.
3. Write `validate_age(age)` with early returns.
4. Replace `if ok == True:` with the Pythonic form.
5. Replace a long `elif` chain of exact values with a dictionary.
6. Write a list of test inputs that reach every branch of a function.