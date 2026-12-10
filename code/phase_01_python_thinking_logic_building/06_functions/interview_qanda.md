# Interview Questions & Answers - Functions

## Beginner

### 1. What is a function and why use it?
A named block of code that you can call many times. It avoids repeated code and makes programs easier to read and test.

### 2. What is the difference between a parameter and an argument?
A parameter is the variable in the function definition (`def greet(name)`). An argument is the value you pass when calling it (`greet("Kalid")`).

### 3. What is the difference between `print` and `return`?
`print` shows a value on the screen and the function gives back `None`. `return` hands the value back so you can store or reuse it.

### 4. What does a function without a `return` give back?
`None`.

### 5. How do you return more than one value?
`return name, age`. Python packs them into a tuple, and you can unpack it: `student_name, student_age = student()`.

### 6. What is a default argument?
A parameter with a default value (`def greet(name="Guest")`) that is used when the caller gives no value.

### 7. What is a keyword argument?
An argument passed by name (`student(age=25, name="Kalid")`), so the order does not matter.

## Intermediate

### 8. What is the rule for mixing positional and keyword arguments?
Positional arguments come first, then keyword arguments. `student("Kalid", city="Chennai", age=25)` is valid. `student(age=25, "Kalid")` is a syntax error.

### 9. What are `*args` and `**kwargs`?
`*args` collects extra positional arguments into a tuple. `**kwargs` collects extra keyword arguments into a dictionary.

### 10. What is variable scope?
Where a name can be used. A local variable exists only inside its function. A global variable is defined at the top of the file and can be read everywhere.

### 11. When do you need the `global` keyword?
When a function must **assign** to a global variable. Reading a global does not need it. Without `global`, an assignment creates a new local variable.

### 12. What does `nonlocal` do?
It lets an inner function change a variable of the enclosing (outer) function.

### 13. What is a lambda function?
A small anonymous function with a single expression, such as `lambda x: x * x`. It is often used as `key=` in `sort`, `map` or `filter`.

### 14. Should you assign a lambda to a name?
PEP 8 recommends a normal `def` for named functions. Use `lambda` inline where a short throwaway function is needed.

### 15. What is recursion?
A function that calls itself with a smaller input until it reaches a base case.

### 16. What are the base case and the recursive case?
The base case stops the recursion (`if number == 1: return 1`). The recursive case calls the function again on a smaller input (`number * factorial(number - 1)`).

### 17. What happens when a recursive function has no reachable base case?
It keeps calling itself until Python raises `RecursionError` (the limit is about 1000 calls).

## Advanced

### 18. Why does `factorial(0)` fail in the example?
The base case is `number == 1`. For 0 the function calls `factorial(-1)`, `factorial(-2)`, and so on, and never stops. Use `if number <= 1: return 1` and reject negatives with an error.

### 19. Why is a mutable default argument dangerous?
`def add(item, items=[])` creates the list once, so every call that uses the default shares it. Use `items=None` and create a new list inside.

### 20. What is the difference between `*args` unpacking in a call and in a definition?
In a definition (`def f(*args)`) it collects values into a tuple. In a call (`f(*numbers)`) it spreads a list or tuple into separate arguments.

### 21. Why is `details["name"]` risky with `**kwargs`?
If the caller did not pass `name`, it raises `KeyError`. Use `details.get("name", default)`.

### 22. Why avoid the `global` keyword?
It hides data flow: any function can change shared state, which makes bugs hard to find and functions hard to test. Pass values as parameters and return results.

### 23. When is recursion better than a loop?
For naturally recursive data such as trees, nested folders and divide-and-conquer algorithms. For simple counting a loop is faster and uses less memory.

### 24. What is a closure?
An inner function that remembers variables of its outer function after the outer function has finished. `nonlocal` lets it change them.

### 25. How do you test a function?
Call it with normal, boundary and invalid inputs and compare the returned value with the expected one (`assert is_valid_age(18) is True`). This works only if the function returns its result.

### 26. How would you shorten `if age >= 18: return True; return False`?
`return age >= 18`.

## Practical Tasks

1. Write a function with a default argument and call it three ways.
2. Write `total(*numbers)` and handle the empty call.
3. Fix `factorial` so that `0` works and negatives raise an error.
4. Change a global variable with `global`, then rewrite it with `return`.
5. Sort a list of tuples with a lambda.
6. Write a counter using `nonlocal`.
7. Explain the difference between `print` and `return` with an example.