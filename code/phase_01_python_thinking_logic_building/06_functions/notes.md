# Notes - Functions

## 1. Defining and Calling

```python
def greet():
    print("Welcome to Python!")

greet()          # call
greet()          # call again: reuse
```

- `def name(parameters):` followed by an indented body.
- A function runs only when you **call** it. Defining it does nothing yet.
- Define a function before you call it.
- Functions avoid repeating code: write once, call many times.

## 2. Parameters and Arguments

```python
def greet(name):          # name is a PARAMETER
    print("Hello", name)

greet("Kalid")            # "Kalid" is an ARGUMENT
```

- **Parameter:** the variable in the definition. **Argument:** the value you pass in the call.
- The number of arguments must match, unless there are defaults (`TypeError` otherwise).
- Arguments are matched by position: `student("Kalid", 25)`.

## 3. return

```python
def add(number1, number2):
    return number1 + number2

result = add(15, 25)      # 40
```

| | `print` | `return` |
|---|---|---|
| purpose | show on screen | hand the value back |
| result of the call | `None` | the value |
| reusable | no | yes |

- `return` ends the function immediately.
- A function without `return` gives back `None`.
- Return several values: `return name, age` gives a **tuple**. Unpack it: `student_name, student_age = student()`.
- Validation function: `def is_valid_age(age): return age >= 18`.

## 4. Default, Keyword and Positional Arguments

```python
def greet(name="Guest"):       # default value
    print("Hello", name)

greet()                        # Hello Guest
greet("Kalid")                 # Hello Kalid
```

| Kind | Example |
|---|---|
| positional | `student("Kalid", 25)` (order matters) |
| keyword | `student(age=25, name="Kalid")` (order does not matter) |
| mixed | `student("Kalid", city="Chennai", age=25)` |

- Positional arguments come **first**, then keyword arguments.
- Parameters with defaults come **after** those without.
- **Never** use a mutable default such as `def f(items=[])`. Use `None` (phase 11).

## 5. *args and **kwargs

```python
def add_numbers(*numbers):       # numbers is a tuple
    total = 0
    for number in numbers:
        total += number
    print("Sum:", total)

add_numbers(10, 20, 30, 40)      # Sum: 100
```

```python
def student(**details):          # details is a dictionary
    print(details["name"], details["age"])

student(name="Kalid", age=25)
```

- `*args` collects extra positional arguments into a **tuple**.
- `**kwargs` collects extra keyword arguments into a **dictionary**.
- Together: `def display(*numbers, **details)`.
- `details["name"]` raises `KeyError` when the key is missing. Use `details.get("name", "Unknown")`.
- Unpack when calling: `add_numbers(*[1, 2, 3])`, `student(**{"name": "A", "age": 1})`.

## 6. Scope

| Scope | Where | Visible |
|---|---|---|
| local | inside a function | only in that function |
| global | at the top of the file | everywhere (to read) |
| built-in | `len`, `print` | everywhere |

```python
count = 10
def update():
    global count          # needed to CHANGE a global
    count = count + 5

update()
print(count)              # 15
```

- Reading a global needs nothing. **Assigning** inside a function creates a **local** variable unless you declare `global`.
- `name = "Local"` inside a function does not change the global `name`.
- Prefer parameters and `return` over `global`.
- Lookup order is LEGB: Local, Enclosing, Global, Built-in (phase 11).

## 7. Nested Functions and nonlocal

```python
def outer():
    count = 10
    def inner():
        nonlocal count     # change the variable of the outer function
        count = count + 5
    inner()
    print(count)           # 15
```

- An inner function can read variables of the outer function.
- To **change** them use `nonlocal` (use `global` only for module-level names).
- This is the base of closures and decorators.

## 8. Lambda Functions

```python
square = lambda number: number * number
square(5)                  # 25
students.sort(key=lambda student: student[1])
```

- A lambda is a small anonymous function with **one expression** and an implicit `return`.
- Best as an inline argument: `sort(key=...)`, `map`, `filter`.
- For a function with a name, write a normal `def` (PEP 8).

## 9. Recursion

```python
def factorial(number):
    if number == 1:               # base case
        return 1
    return number * factorial(number - 1)    # recursive case
```

- A recursive function calls itself on a smaller problem and needs a **base case**.
- `factorial(5)` is `120`. `factorial(0)` or a negative number never reaches the base case and ends with `RecursionError`. Better base case: `if number <= 1`.
- Countdown: print, then call with `number - 1`, stop at 0.
- Every call uses memory. Python allows about 1000 nested calls.
- A loop is often faster and simpler (see the recursion vs loop script).

## 10. Function Patterns

| Pattern | Example |
|---|---|
| validation | `is_valid_age(age)` returns `True` or `False` |
| calculation | `total_marks(m1, m2, m3)` returns `255` for `80, 90, 85` |
| search | `search(numbers, target)` returns `True` or `False` |
| conversion | `celsius_to_fahrenheit(25)` returns `77.0` |
| menu | `show_menu()` prints the options |

Good function habits:
- One function, one job. Use clear names (verbs).
- Take input as parameters and **return** the result.
- Keep `input()` and `print()` outside of calculation functions.

## Common Mistakes

| Mistake | Result |
|---|---|
| calling before defining | `NameError` |
| forgetting `()` when calling | the function is not run |
| wrong number of arguments | `TypeError` |
| keyword before positional | `SyntaxError` |
| printing instead of returning | the result cannot be reused (`None`) |
| assigning a global without `global` | creates a local variable |
| missing or wrong base case | `RecursionError` |
| mutable default argument | shared between calls |

## Quick Revision

- `def`, call, parameters (definition), arguments (call).
- `return` gives a value back (a tuple for several values). `print` does not.
- Defaults after non-defaults, positional before keyword.
- `*args` is a tuple, `**kwargs` is a dictionary.
- Assigning a global needs `global`. An outer variable needs `nonlocal`.
- A recursive function needs a base case.