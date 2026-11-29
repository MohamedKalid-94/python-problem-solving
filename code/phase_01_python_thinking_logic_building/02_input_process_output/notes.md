# Notes - Input → Process → Output

## 1. The IPO Pattern

Every program does three things:

1. **Input:** get the data (function parameters, `input()`, a file)
2. **Process:** calculate or transform it
3. **Output:** return it or print it

```python
def simple_interest(principal, rate, time):
    interest = (principal * rate * time) / 100    # process
    return interest                                # output
```

## 2. Return vs Print

- `return` gives the value back to the caller, so it can be reused or tested.
- `print` only shows it on screen and gives back `None`.

```python
def add(a, b):
    return a + b          # reusable

result = add(2, 3)        # result is 5
```

Rule: functions return, the `__main__` block prints.

## 3. The `__main__` Guard

```python
if __name__ == "__main__":
    print(area_circle(10))
```

The code under this guard runs when you execute the file directly, but not when another file imports it. This lets you reuse `area_circle` elsewhere without side effects.

## 4. Real Input with `input()`

`input()` always returns a **string**. Convert it before doing math.

```python
celsius = float(input("Celsius: "))
print(celsius_to_fahrenheit(celsius))
```

```python
"100" + 50          # TypeError
int("100") + 50     # 150
```

Use `int()` for whole numbers and `float()` for decimals. `int("10.5")` and `int("abc")` raise `ValueError`.

## 5. Formulas Used

| Problem | Formula |
|---|---|
| Average | `total / count` |
| Percentage | `(obtained / total) * 100` |
| Celsius to Fahrenheit | `(c * 9 / 5) + 32` |
| Simple interest | `(P * R * T) / 100` |
| BMI | `weight / height ** 2` |
| Circle area | `math.pi * r ** 2` |
| Profit / Loss | `selling_price - cost_price` (sign decides) |
| Currency | `amount / exchange_rate` |
| Gross salary | `basic + hra + allowance` |
| Net salary | `gross - tax` |

## 6. Returning Multiple Results

Return a **dictionary** when a function produces several named results.

```python
def student_grade(mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    return {"total": total, "average": total / 3}

result = student_grade(85, 90, 95)
print(result["total"])      # 270
```

A tuple also works (`return total, average`), but a dictionary labels each value.

## 7. Comparison Pattern (profit_loss)

```python
if selling_price > cost_price:
    return {"status": "Profit", "amount": selling_price - cost_price}
elif selling_price < cost_price:
    return {"status": "Loss", "amount": cost_price - selling_price}
return {"status": "No Profit No Loss", "amount": 0}
```

All three outcomes are covered. The last `return` runs only when both prices are equal.

## 8. Rounding and Formatting

```python
round(22.857, 2)        # 22.86
f"{22.0:.2f}"           # '22.00' (always two decimals)
round(100.0, 2)         # 100.0   (drops the trailing zero)
```

`round()` is fine for returning a number. Use an f-string when you need a fixed display.

## 9. Division

- `/` always returns a float: `270 / 3` is `90.0`
- `//` is floor division: `7 // 2` is `3`
- Dividing by zero raises `ZeroDivisionError`, so check the divisor first.

```python
if total_marks == 0:
    raise ValueError("total_marks must be greater than 0")
```

## 10. Money and Floats

Floats are fine for learning. For real money, use `decimal.Decimal` or store whole units (paise) as integers, because floats cannot represent values like `0.1` exactly.

## Quick Revision

Parameters (input) → calculation (process) → `return` (output)

- Functions return, `__main__` prints.
- `input()` gives a string, so convert it.
- Return a dictionary for several named results.
- Guard against division by zero.