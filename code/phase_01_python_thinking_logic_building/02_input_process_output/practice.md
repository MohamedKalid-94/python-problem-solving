# Practice - Input → Process → Output

Write each answer as a function that **returns** the result. Put the printing and `input()` in the `__main__` block. Predict the output before you run it.

## Beginner

1. **Student grade.** Write `student_grade(m1, m2, m3)` returning total, average and percentage. Test with `85, 90, 95`.
2. **Temperature.** Convert Celsius to Fahrenheit. Test with `0`, `37` and `100`.
3. **Simple interest.** Calculate `(P * R * T) / 100`. Test with `10000, 5, 2`.
4. **BMI.** Calculate weight / height squared and round to 2 decimals. Test with `70, 1.75`.
5. **Circle area.** Use `math.pi`. Test with radius `10`.
6. **Profit or loss.** Return the status and the amount. Test with `(500, 650)`, `(650, 500)` and `(500, 500)`.
7. **Currency.** Convert INR to USD using an exchange rate. Test with `8500, 85`.
8. **Time.** Convert hours to minutes and seconds. Test with `2`.
9. **Percentage.** Calculate `(obtained / total) * 100`, rounded to 2 decimals. Test with `420, 500`.
10. **Net salary.** Return gross and net salary from basic, HRA, allowance and tax.

## Real Input

11. Rewrite problems 2, 3 and 5 so the `__main__` block reads values with `input()` and converts them with `float()`.
12. Rewrite problem 1 so the user enters three marks, and print the result using an f-string with two decimals.
13. What happens if you do `"100" + 50`? Fix it and explain why.

## Extend the Programs

14. **BMI category.** Extend `calculate_bmi` (or add a second function) to return a category: under 18.5 underweight, under 25 normal, under 30 overweight, otherwise obese.
15. **Time converter.** Add `minutes_to_seconds` and `seconds_to_hms` (for example `3725` seconds → `1h 2m 5s`).
16. **Reverse conversions.** Write `fahrenheit_to_celsius` and `usd_to_inr`. Check that converting forward and back gives the original value.
17. **Compound interest.** Write `compound_interest(principal, rate, time)` using `P * (1 + r/100) ** t - P`. Compare it with simple interest for the same inputs.
18. **Discount.** Write `final_price(price, discount_percent, tax_percent)`.
19. **Perimeter and area.** Write one function for a rectangle that returns both as a dictionary.
20. **Grade letter.** Take the percentage from problem 9 and return A, B, C or F.

## Edge Cases

21. What does `calculate_bmi(70, 0)` do? What about `calculate_percentage(1, 0)` and `inr_to_usd(100, 0)`? Write down the error.
22. Add a guard to each one that raises `ValueError` with a clear message.
23. What does `student_grade(0, 0, 0)` return? What about negative marks?
24. What does `profit_loss(500, 500)` return? Which branch handles it?
25. What does `int("10.5")` do? How do you read `10.5` and still get an integer?

## Challenge Problems

26. Build a small menu program that lets the user pick a conversion (temperature, currency, time) and enter a value.
27. Build a salary slip: input basic, HRA, allowance and tax rate (in percent), print a formatted slip with gross, tax and net.
28. Write a loan EMI calculator using the formula `EMI = P * r * (1+r)**n / ((1+r)**n - 1)` (where `r` is the monthly rate).
29. Write tests for any three functions using plain `assert` statements.
30. Explain in a comment why returning a value is better than printing inside the function.