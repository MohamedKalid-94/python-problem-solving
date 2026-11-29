# Practice - Variables & Memory Model

Write every answer as a runnable script. Predict the output **before** you run it.

## Step 1 - Variables

1. **Student information.** Store name, age, course and college name. Print them aligned.
2. **Employee details.** Store name, ID, department and salary. Print a formatted report.
3. **Rectangle.** Given length and width, calculate area (`length * width`) and perimeter (`2 * (length + width)`).
4. **Circle.** Given a radius, calculate area (`pi * r**2`) and circumference (`2 * pi * r`). Round to 2 decimals.

## Step 2 - Object References

5. **Predict the output** and explain why:

```python
numbers = [1, 2, 3]
other = numbers
other.append(4)
print(numbers)
```

6. **Shopping cart.** Create a cart list, assign it to two customers, add an item through one, print both.
7. **Team members.** Create `team = ["John", "David"]`, make a second name for it, add a member, print both.
8. **Bank account.** Create a dict with account holder and balance, create another name for it, change the balance, print both.
9. **Mutation vs rebinding.** Do `b = a` then `b = [9, 9]`. Does `a` change? Explain the difference from `b.append(9)`.

## Step 3 - Assignment

10. **Swap.** Swap `a = 100` and `b = 200` in one statement.
11. **Multiple assignment.** Assign `name`, `age`, `city` in one statement. Then use chained assignment `x = y = z = 0`.
12. **Tuple unpacking.** Unpack `student = ("Kalid", 28, "Python")` into three variables. Then use `first, *rest = [1, 2, 3, 4]`.
13. **Reassignment.** Start with `salary = 50000` and update it three times, printing each value.

## Step 4 - Dynamic Typing

14. **Change type.** Start with `value = 100`, rebind it to a string, a float and a bool. Print `type(value)` each time.
15. **Type checking.** Print the type of `10`, `10.5`, `"Python"`, `True`, `None`, `[1]`, `(1,)`, `{}`. Also check `isinstance(True, int)` and explain the result.
16. **Type conversion.** Convert str → int, int → str, float → int. Try `int("abc")` and `int("10.5")`, and write down the error.
17. **User input.** Use real `input()` to read an age, convert it to `int`, and print the age in 5 years.

## Step 5 - Mutable vs Immutable

18. **List.** Add, remove and update items. Check `id(numbers)` before and after.
19. **String.** Run `name = "Python"; name[0] = "J"` and explain the `TypeError`. Then run `name = name + " Programming"`, print `id(name)` before and after, and explain why it works.
20. **Tuple.** Run `numbers = (1, 2, 3); numbers[0] = 10` and explain the error. Then create `t = ([1, 2], 3)`, append to the inner list, and explain why that is allowed.
21. **Dictionary.** Create an employee dict and update the salary. Check that `id` did not change.
22. **Copy vs reference.** Create a reference and a copy of `[1, 2, 3]`, modify both, and compare all three lists.
23. **`+=`.** Compare `nums += [3]` on a list with `tup += (3,)` on a tuple. Use `id()` to show which one creates a new object.

## Step 6 - Memory Concepts

24. **Same reference.** Make two names for one list, modify through one, observe.
25. **Copy.** Make a copy of a list, modify the copy, check the original.
26. **Shallow vs deep.** Using `nested = [[1, 2], [3, 4]]`, make a `.copy()` and a `copy.deepcopy()`, append to `nested[0]`, compare.
27. **Integer memory.** Do `a = 100; b = a; b = 200`. Print `id` of both at each step.
28. **String memory.** Do `x = "Python"; y = x; y = "Java"`. Observe and explain. (Note: strings cannot be modified in place.)

## Step 7 - Object Identity

29. **`id()`.** Print the `id` of an int, a string and a list. Run twice and note that the values change.
30. **`==` vs `is`.** For `list1 = [1, 2, 3]` and `list2 = [1, 2, 3]`, print `list1 == list2` and `list1 is list2`. Then set `list3 = list1` and print `list1 is list3`.
31. **Same vs different objects.** Compare `id` of two names that refer to one list, and of a list and its copy.
32. **Small integer cache.** Test `a = 256; b = 256; a is b` and `a = 257; b = 257; a is b`. Explain why you must never rely on this.
33. **`is None`.** Write `if value is None:` and explain why `is` is correct here.

## Step 8 - Garbage Collection

34. **Reference count.** Create a list with three names. Use `sys.getrefcount()` and delete the names one by one, printing the count. Explain why the count starts one higher than expected.
35. **`del`.** Delete a variable and prove it is gone by catching `NameError`.
36. **`gc` module.** Print `gc.isenabled()`, `gc.get_threshold()` and `gc.get_count()`.
37. **Reference cycle.** Create `a = []; b = [a]; a.append(b)`, delete both names, then call `gc.collect()` and print the result. Why is it non-zero?

## Challenge Problems

38. Build a student record using dicts and show what happens when two names share one record.
39. Build a bank account example that demonstrates both reference sharing and safe copying.
40. Write a script that demonstrates mutable and immutable behavior side by side using `id()`.
41. Write a function that takes a list, and show the difference between mutating it inside the function and rebinding the parameter.
42. Explain in your own words (in a comment) how Python memory management works.