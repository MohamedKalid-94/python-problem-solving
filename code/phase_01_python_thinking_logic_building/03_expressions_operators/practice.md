# Practice - Expressions & Operators

Predict the result **before** you run each snippet. Then write the script.

## Arithmetic

1. Calculate `+`, `-`, `*`, `/`, `//`, `%` and `**` for `20` and `5`. What type is each result?
2. Calculate `7 / 2`, `7 // 2`, `-7 // 2` and `7 % 2`.
3. Predict `2 + 3 * 4 ** 2`, then check it. Add parentheses to change the order.
4. Calculate a gross salary from basic, HRA and bonus.
5. Calculate the discount amount and the final price for a price of 2000 and 10%, 25% and 50%.
6. Calculate the average of three marks and print it with one decimal.
7. Check if a number is even using `%`.
8. Show that `0.1 + 0.2 == 0.3` is `False`. How would you compare floats safely?

## Comparison

9. Compare two numbers with all six operators and print the results.
10. Check if an age is 18 or above. Test with 17, 18 and 19.
11. Compare a stored and an entered password. Test with a different case.
12. Compare the marks of two students and print who scored higher.
13. Use a chained comparison: is a score between 40 and 100?
14. What does `"apple" < "banana"` return? What about `"Zebra" < "apple"`?

## Logical

15. Make `login_success` from `username_correct and password_correct` and test all four combinations.
16. Check eligibility: attendance at least 75 **and** marks at least 40. Test the boundaries.
17. Allow access if the user is an admin **or** a manager.
18. Use `not` to check that an account is not blocked.
19. Predict: `True or False and False`. Then check with parentheses.
20. What does `"" or "Guest"` return? What does `"Kalid" and "Admin"` return?
21. Show short-circuit evaluation with a function that prints when it is called.
22. Rewrite `if account_active == True:` in the Pythonic way.

## Membership

23. Check whether an item is in a shopping list and not in it.
24. Check if a letter is in a word.
25. Check if a username is already taken in a list of usernames.
26. What does `"th" in "Python"` return? What does `3 in {1: "a", 3: "b"}` check?
27. Check membership in a list and in a set. Which is faster for 100,000 items?
28. Search a product name in a list of products, ignoring case.

## Identity

29. Create two equal lists and print `==` and `is`. Explain.
30. Make a third name for the first list and print `is`.
31. Use `is not` on two different objects.
32. Test `a = 256; b = 256; a is b` and `a = 257; b = 257; a is b`. Why is this unreliable?
33. Write `if value is None:` and explain why `is` is correct here.

## Assignment

34. Use `+=` to add 5000 to a salary.
35. Write a counter that starts at 0 and increases three times.
36. Use `-=`, `*=`, `/=`, `//=`, `%=` and `**=` on a number and print each step.
37. Assign `name`, `age` and `city` in one statement.
38. What is the difference between `a += [3]` for a list and `a += 3` for an int when another name refers to the same object?

## Challenge

39. Write a login check with three rules (username, password, account active) and print which rule failed.
40. Write a shopping discount: 10% if the total is over 1000 **and** the customer is a member, 5% if only one of them is true, otherwise 0.
41. Explain in a comment the precedence of `not`, `and`, `or`.