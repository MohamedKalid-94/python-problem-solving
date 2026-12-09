# Practice - Input → Process → Output

Write each answer as a function that **returns** the result. Put printing and `input()` in the `__main__` block. Predict the output first.

## Beginner

1. `student_grade(m1, m2, m3)`: return total, average and percentage. Test with `85, 90, 95`.
2. Celsius to Fahrenheit. Test with `0`, `37` and `100`.
3. Simple interest `(P * R * T) / 100`. Test with `10000, 5, 2`.
4. BMI from weight and height, rounded to 2 decimals. Test with `70, 1.75`.
5. Area of a circle with `math.pi`. Test with radius `10`.
6. Profit or loss: return the status and the amount. Test `(500, 650)`, `(650, 500)` and `(500, 500)`.
7. INR to USD with an exchange rate. Test with `8500, 85`.
8. Hours to minutes and seconds. Test with `2`.
9. Percentage `(obtained / total) * 100`, rounded to 2 decimals. Test with `420, 500`.
10. Net salary from basic, HRA, allowance and tax.

## Real Input

11. Rewrite problems 2, 3 and 5 so the `__main__` block reads values with `input()` and `float()`.
12. Rewrite problem 1 so the user enters three marks, and print the result with an f-string and two decimals.
13. What happens with `"100" + 50`? Fix it and explain why.

## Extend the Programs

14. Add a BMI category (underweight, normal, overweight, obese).
15. Add `minutes_to_seconds` and `seconds_to_hms` (`3725` seconds → `1h 2m 5s`).
16. Write `fahrenheit_to_celsius` and `usd_to_inr`. Check that converting forward and back gives the original value.
17. Write `compound_interest(principal, rate, time)` using `P * (1 + r / 100) ** t - P` and compare it with simple interest.
18. Write `final_price(price, discount_percent, tax_percent)`.
19. Write one function that returns the area and the perimeter of a rectangle as a dictionary.
20. Turn the percentage into a grade letter (A, B, C, F).

## Edge Cases

21. What do `calculate_bmi(70, 0)`, `calculate_percentage(1, 0)` and `inr_to_usd(100, 0)` do? Write the errors.
22. Add a guard to each that raises `ValueError` with a clear message.
23. What does `student_grade(0, 0, 0)` return? What about negative marks?
24. Which branch of `profit_loss(500, 500)` runs?
25. What does `int("10.5")` do? How do you read `10.5` and still get an integer?

## Challenge

26. Build a menu program that lets the user choose temperature, currency or time conversion.
27. Build a salary slip: input basic, HRA, allowance and tax rate, print gross, tax and net.
28. Write three `assert` checks for any three functions.
29. Explain in a comment why returning a value is better than printing inside the function.