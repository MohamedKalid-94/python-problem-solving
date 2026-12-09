# Practice - Decision Making

Run each script, then change the values to reach every branch. Write answers as functions that **return** the result.

## Simple if

1. Check if a number is positive.
2. Check if a number is even.
3. Print a welcome message only if a user is logged in.
4. Print a warning if the temperature is above 40.
5. Check if a year is a leap year (divisible by 4, but not by 100 unless by 400).

## if / else

6. Even or odd for a given number.
7. Pass or fail (pass mark 50). Test 49, 50 and 51.
8. Voting eligibility (age 18). Test 17, 18 and 19.
9. Give a discount if the purchase is 1000 or more.
10. Rewrite two of these with the one-line conditional expression.

## if / elif / else

11. Convert marks to a grade (A 90+, B 75+, C 50+, Fail).
12. Move the `marks >= 50` check to the top. What goes wrong? Why?
13. Ticket category by age (child 12 or less, teen, adult, senior 60+).
14. Salary bonus by years of experience (low, medium, high).
15. Weather category by temperature (cold, warm, hot).
16. Return `"Invalid"` for negative marks or marks above 100.

## Nested if

17. Login: check the username first, then the password, then the role (Admin or Manager).
18. Bank withdrawal: account active, then enough balance, then within the daily limit.
19. Student admission: marks above the cutoff, then seats available.
20. Employee promotion: experience, then performance rating.
21. Flatten the login from problem 17 using `and`.

## Multiple Conditions

22. Voting eligibility: age at least 18 and a citizen.
23. Job application: experience of at least 2 years and (Python or AI skill).
24. Credit card approval: income at least X and credit score at least Y and no default.
25. Exam eligibility: attendance at least 75 or a medical certificate.
26. Predict `True or False and False`, then add parentheses to change the result.

## Guard Clauses

27. Write `validate_age(age)` as a function with early `return`s for age below 18 and above 120.
28. Validate a username: not empty, no spaces, at least 5 characters. Does `"   "` pass?
29. Validate a payment: payment completed, amount greater than zero, enough balance.
30. Validate an uploaded file: it exists, has an allowed extension, and is not too large.
31. Rewrite one nested `if` from the earlier section with guard clauses and compare the readability.
32. Replace `payment_completed == False` with the Pythonic form.

## Decision Patterns

33. Range checking: score 90+ `Excellent`, 75+ `Very Good`, 50+ `Good`, else `Needs Improvement`.
34. Category selection with a dictionary: `gold` 20%, `silver` 10%, `bronze` 5%, anything else 0%.
35. Registration validation: collect **all** errors in a list and print them.
36. Decision tree: promotion based on experience, rating and attendance.
37. Rewrite the category selection with `match` / `case` (Python 3.10+).

## Testing

38. For one script, write the list of inputs that reach every branch.
39. Test the boundary values of problem 11 (49, 50, 74, 75, 89, 90).
40. Add `assert` checks for a grade function (including invalid input).

## Challenge

41. Build a small ATM menu with login, balance check, deposit and withdrawal, using guard clauses.
42. Build a traffic fine calculator based on speed and vehicle type.
43. Explain in a comment when you would choose nested `if`, combined conditions or guard clauses.