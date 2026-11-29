# Interview Questions & Answers - Input → Process → Output

## Beginner

### 1. What is the Input → Process → Output pattern?
Every program takes input, processes it and produces output. In these files, the parameters are the input, the calculation is the process, and the returned value is the output.

### 2. What is the difference between `print` and `return`?
`return` hands a value back to the caller so it can be stored, reused or tested. `print` only shows text on the screen, and the function returns `None`.

### 3. What does `input()` return?
Always a string. Convert it with `int()` or `float()` before arithmetic.

### 4. What is the difference between `int()` and `float()` for input?
`int()` is for whole numbers. `float()` also accepts decimals. `int("10.5")` raises `ValueError`, while `float("10")` works.

### 5. What does `if __name__ == "__main__":` do?
It runs the code below it only when the file is executed directly, not when it is imported by another file.

### 6. Why is `/` different from `//`?
`/` returns a float (`7 / 2` is `3.5`). `//` is floor division (`7 // 2` is `3`).

### 7. Why does `student_grade` return a dictionary?
It produces several related results (total, average, percentage). A dictionary labels each value, so the caller reads `result["total"]` instead of remembering positions.

## Intermediate

### 8. Why should functions return values instead of printing?
Returned values can be reused, tested and combined. A function that prints is harder to test and cannot be used as part of another calculation.

### 9. What happens in `calculate_bmi(70, 0)`?
`ZeroDivisionError`. Validate first: `if height <= 0: raise ValueError("height must be positive")`.

### 10. Why does `round(100.0, 2)` print `100.0` and not `100.00`?
`round` returns a float, and Python prints floats without trailing zeros. Use `f"{value:.2f}"` to always show two decimals.

### 11. How do you cover all three outcomes in `profit_loss`?
Check `>` for profit, `<` for loss, and let the final `return` handle equal prices.

### 12. When should you return a tuple vs a dictionary?
A tuple is fine for two or three obvious values (`return total, average`). A dictionary is better when there are many values or the names matter.

### 13. What is wrong with `"100" + 50`?
A string cannot be added to an int, so it raises `TypeError`. Convert first: `int("100") + 50`.

### 14. Why separate the calculation from the printing?
The calculation can be imported and tested, while the printing stays in `__main__`. This is the start of clean code.

### 15. How would you test `celsius_to_fahrenheit`?
```python
assert celsius_to_fahrenheit(0) == 32
assert celsius_to_fahrenheit(100) == 212
```
Later you will do this with `pytest`.

## Advanced

### 16. Why can floats cause problems in money calculations?
Floats cannot represent values like `0.1` exactly (`0.1 + 0.2` is `0.30000000000000004`). For real money use `decimal.Decimal` or integer units like paise.

### 17. Why is `round(x, 2)` not the same as formatting?
`round` returns a new float that can still print oddly. Formatting (`f"{x:.2f}"`) returns a string for display and is what you want when showing output.

### 18. How would you make `inr_to_usd` safe?
```python
def inr_to_usd(amount_inr, exchange_rate):
    if exchange_rate <= 0:
        raise ValueError("exchange_rate must be positive")
    return round(amount_inr / exchange_rate, 2)
```

### 19. What is a pure function, and are these functions pure?
A pure function depends only on its inputs and has no side effects (no printing, no global changes). All functions in this topic are pure, which is why they are easy to test.

### 20. How would you handle bad user input like `"abc"`?
Wrap the conversion in `try/except ValueError` and ask again.
```python
while True:
    try:
        height = float(input("Height (m): "))
        break
    except ValueError:
        print("Please enter a number.")
```

## Practical Tasks

1. Write a function that takes three marks and returns total, average and percentage.
2. Convert a temperature and format the result to one decimal.
3. Handle division by zero in a percentage function.
4. Rewrite a function that prints so that it returns instead.
5. Read a number from the user, validate it, and pass it to a calculation function.