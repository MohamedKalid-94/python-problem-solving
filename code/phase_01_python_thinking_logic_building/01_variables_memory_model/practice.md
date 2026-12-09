# Practice - Variables & Memory Model

Predict the output **before** you run each snippet. Then write the script.

## Variables

1. Store your name, age, course and college in variables and print them aligned.
2. Store basic salary, HRA and allowance and print the gross salary.
3. Calculate the area and perimeter of a rectangle.
4. Calculate the area and circumference of a circle with `math.pi`. Round to 2 decimals.
5. Print the same circle area with `round()` and with `f"{area:.2f}"`. When do they differ?

## Object References

6. Predict the output: `a = [1, 2, 3]; b = a; b.append(4); print(a)`.
7. Make a shopping cart list, give it to two customers, add an item through one, print both.
8. Do the same with a dictionary (a bank account) and change the balance.
9. Do `b = a` and then `b = [9, 9]`. Does `a` change? Explain mutation vs rebinding.
10. Print `a is b` for both cases.

## Assignment

11. Swap two variables in one line. Why does it work without a temporary variable?
12. Assign `name`, `age` and `city` in one statement. Then use `x = y = z = 0`.
13. Unpack `("Kalid", 28, "Python")` into three names.
14. Use `first, *rest = [1, 2, 3, 4]`. What are `first` and `rest`?
15. Update a salary three times and print each value.

## Dynamic Typing

16. Start with `value = 100`, rebind it to a string, a float and a bool. Print `type(value)` each time.
17. Print the type of `10`, `10.5`, `"Python"`, `True`, `None`, `[1]`, `(1,)`, `{}`.
18. Convert `"100"` to `int`, `25` to `str`, `10.7` to `int`. What do you get?
19. What do `int("abc")` and `int("10.5")` do? Write the error.
20. Use real `input()` to read an age, convert it, and print the age in 5 years.
21. What is `isinstance(True, int)`? Why?

## Mutable vs Immutable

22. Add, remove and update items of a list. Print `id(numbers)` before and after.
23. Run `name = "Python"; name[0] = "J"`. Write the error. Then rebind `name` and print the `id` before and after.
24. Make the tuple script safe: wrap `coordinates[0] = 50` in `try / except TypeError`.
25. Update a dictionary value and check that its `id` did not change.
26. Create `t = ([1, 2], 3)` and append to the inner list. Why is it allowed?
27. Compare `nums += [3]` on a list and `tup += (3,)` on a tuple. Use `id()` to see which creates a new object.

## Copy vs Reference

28. Create a reference and a `.copy()` of `[1, 2, 3]`, change both, and print all three lists.
29. Copy `[[1, 2], [3, 4]]` with `.copy()`, change an inner item, and explain the result.
30. Repeat with `copy.deepcopy`. What changes?

## Memory and Identity

31. Make two names for a list, change one, print both.
32. Do `a = 100; b = a; b = 200` and print `id` of both at each step.
33. Print `id()` of an int, a string and a list. Run twice. What changes?
34. Compare `[1, 2, 3] == [1, 2, 3]` and `[1, 2, 3] is [1, 2, 3]`.
35. Test `a = 256; b = 256; a is b` and `a = 257; b = 257; a is b`. Why must you never rely on it?
36. Write `if value is None:` and explain why `is` is correct here.

## Garbage Collection

37. Use `sys.getrefcount()` with two extra names and print the count after each `del`. Why does it start higher than you expect?
38. After `del student`, print the name inside `try / except NameError`.
39. Print `gc.isenabled()`, `gc.get_threshold()` and `gc.get_count()`.
40. Create a reference cycle, delete both names, and print what `gc.collect()` returns.

## Challenge

41. Build a student record with dictionaries and show what happens when two names share one record.
42. Write a function that appends to a list parameter, and one that rebinds the parameter. Show the difference for the caller.
43. Explain in a comment how Python memory management works.