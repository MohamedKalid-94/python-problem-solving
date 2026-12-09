# Practice - Functions

Write functions that **return** results where possible, and test them with at least three inputs.

## Basics

1. Write `greet()` and call it three times.
2. Write `welcome()` and `goodbye()` and call them in order.
3. Write `greet(name)` that prints "Hello <name>".
4. What happens if you call a function before you define it?
5. What happens if you forget the `()` when calling?

## Parameters and Arguments

6. Write `student(name, age)` and call it with positional arguments.
7. Write `add(a, b)` that prints the sum, then change it to **return** the sum.
8. Call a function with too few arguments. Write the error.
9. In `def greet(name)`, which one is the parameter and which is the argument in `greet("Kalid")`?

## Return Values

10. Write `square(n)` that returns the square.
11. Write `get_student()` that returns a name and an age, and unpack it.
12. Write `min_max(numbers)` that returns the smallest and the largest.
13. What does a function return when it has no `return`? Print it.
14. Write `is_even(n)` that returns `True` or `False` in one line.
15. Write `total_marks(m1, m2, m3)` and `average_marks(m1, m2, m3)`.

## Default and Keyword Arguments

16. Write `greet(name="Guest")` and call it with and without an argument.
17. Call `student(name, age, city)` with keyword arguments in a different order.
18. Mix positional and keyword arguments. Why is `student(age=25, "Kalid")` an error?
19. Write `power(base, exponent=2)`.
20. Write `def add_item(item, items=[])` and show the problem. Fix it with `None`.

## *args and **kwargs

21. Write `total(*numbers)` that returns the sum. Test with no arguments.
22. Write `average(*numbers)` and handle no arguments.
23. Write `profile(**details)` that prints every key and value.
24. Make `profile` safe when `"name"` is missing.
25. Call `total(*[1, 2, 3])` and `profile(**{"name": "A"})`. What do the stars do?

## Scope

26. Write a function that creates a local variable. Try to print it outside. What happens?
27. Read a global variable inside a function.
28. Change a global variable with `global`. Then rewrite it with a parameter and `return`.
29. Create a local `name` with the same name as a global. Which is printed inside and outside?
30. Write `outer()` and `inner()` and change the outer variable with `nonlocal`.
31. Write `make_counter()` that returns a function that adds 1 each time it is called.

## Lambda

32. Write `square` and `add` as lambdas, then as normal functions. Which is clearer?
33. Sort a list of `(name, age)` tuples by age with `key=lambda`.
34. Sort a list of words by length with a lambda.
35. Use `map` with a lambda to double every number.
36. Use `filter` with a lambda to keep the even numbers.

## Recursion

37. Print the numbers from 1 to 5 recursively.
38. Write `factorial(n)` recursively. What happens with `factorial(0)` and `factorial(-1)`? Fix it.
39. Write `countdown(n)` recursively.
40. Write `sum_digits(n)` recursively.
41. Write `power(base, exponent)` recursively.
42. Write `fibonacci(n)` recursively. Why is it slow for `n = 35`?
43. What error do you get for `countdown(5000)`? Why?

## Function Patterns

44. Write `is_valid_age(age)` that returns `age >= 18`.
45. Write `search(numbers, target)` that returns the index or `-1`.
46. Write `fahrenheit_to_celsius(f)`.
47. Write `show_menu()` and a second function `get_choice()` that returns the user's choice.
48. Write `is_palindrome(text)`.

## Challenge

49. Write a calculator with one function per operation and a menu loop.
50. Add `assert` checks for three of your functions.
51. Explain in a comment the difference between `print` and `return`, and between `global` and `nonlocal`.