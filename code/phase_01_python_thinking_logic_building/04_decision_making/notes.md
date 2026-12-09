# Notes - Decision Making

## 1. Simple `if`

```python
number = 10
if number > 0:
    print("Number is positive")
```

- The condition ends with `:`. The body is **indented** (4 spaces).
- If the condition is false, nothing happens.
- Conditions are any expression that is true or false: `number % 2 == 0`, `logged_in`, `temperature > 35`.

## 2. `if / else`

```python
if marks >= 50:
    print("Student Passed")
else:
    print("Student Failed")
```

- Exactly **one** of the two blocks runs.
- Even or odd: `if number % 2 == 0: ... else: ...`.
- Eligibility: `if age >= 18: ... else: ...`.
- One-line form (conditional expression): `status = "Passed" if marks >= 50 else "Failed"`.

## 3. `if / elif / else`

```python
if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "Fail"
```

- Python checks from the top and runs the **first** true block, then skips the rest.
- **Order matters.** Put the highest range first. If `marks >= 50` came first, 90 would give `C`.
- `else` is the "none of the above" case and is optional.
- Use `elif` (not several `if`s) when the cases exclude each other.
- Typical uses: grades, ticket categories (child / adult / senior), salary bonus levels, weather categories.

## 4. Nested `if`

```python
if username == "admin":
    if password == "1234":
        print("Login successful")
    else:
        print("Wrong password")
else:
    print("Unknown user")
```

- A decision inside a decision. Each level adds indentation.
- Use it when the second check only makes sense after the first passes (role after login, balance after account is active).
- If the inner check has no `else`, you can often flatten it: `if username == "admin" and password == "1234":`.
- More than 2 or 3 levels are hard to read. Use guard clauses.

## 5. Multiple Conditions

```python
if age >= 18 and citizen:
    print("Eligible for voting")
if experience >= 2 and (skill == "Python" or skill == "AI"):
    print("Eligible for interview")
```

- `and`: all conditions must be true. `or`: at least one. `not`: reverses.
- Precedence: `not`, then `and`, then `or`. Use parentheses.
- Real rules: voting, job application, credit card approval (income, credit score), exam eligibility (attendance and marks).
- Chained comparison: `18 <= age < 60`.

## 6. Guard Clauses

Reject invalid cases **first**, then continue with the normal case.

```python
def validate_age(age):
    if age < 18:
        return "Access denied: Age must be 18 or above"
    if age > 120:
        return "Invalid age"
    return "Access granted"
```

- No deep nesting. The "good path" is at the left margin.
- A guard uses an early `return` (or `raise`, or `continue` in a loop), so it needs a function or a loop.
- In scripts, the same idea is an `if` / `elif` chain that checks the bad cases first and keeps the success message in `else`.
- Examples: validate age, username (length), payment (completed, enough balance), file (exists, allowed type).
- Use `if not payment_completed:` instead of `if payment_completed == False:`.

## 7. Decision Patterns

| Pattern | Idea | Example |
|---|---|---|
| range checking | `if score >= 90 ... elif score >= 75 ...` | score 78 → `Very Good` |
| category selection | map a value to a category | `gold` → `Gold Customer` |
| validation | check every rule, report the first failure | registration |
| decision tree | a chain of questions that ends in a result | promotion recommended |

- A dictionary can replace a long chain of `elif` for exact matches: `discounts = {"gold": 20, "silver": 10}`.
- `match` / `case` (Python 3.10+) is another option for exact matches.

## 8. Truthiness

These are false: `False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}`. Everything else is true.

```python
if name:                 # not empty
if items:                # list has items
if value is None:        # correct test for None
```

## 9. Testing Decisions

- Every branch needs at least one test input.
- Test the **boundaries**: age 17, 18, 19; marks 49, 50, 51.
- Test invalid and empty input.
- The scripts use fixed data, so change the values to reach each branch.

## Common Mistakes

| Mistake | Result |
|---|---|
| `=` instead of `==` in a condition | syntax error |
| missing `:` or wrong indentation | `SyntaxError` / `IndentationError` |
| wrong `elif` order | a higher category is never reached |
| several separate `if`s instead of `elif` | more than one block runs |
| `flag == True` or `flag == False` | not Pythonic, use `flag` / `not flag` |
| no `else` or default case | nothing happens for unexpected input |
| `>` instead of `>=` | the boundary value is treated wrongly |
| deep nesting | hard to read |

## Quick Revision

- `if` runs a block when true. `else` is the other case. `elif` adds more cases.
- The first true branch in an `elif` chain wins, so order matters.
- Nested `if` for dependent checks, `and` / `or` for combined checks.
- Guard clauses handle bad input first (with `return` in a function).
- Use `if flag:`, `if not flag:` and `is None`.
- Test every branch and every boundary.