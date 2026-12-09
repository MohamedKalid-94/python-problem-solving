# Notes - Input → Process → Output

## 1. The IPO Pattern

1. **Input:** get the data (function parameters, `input()`, a file)
2. **Process:** calculate or transform it
3. **Output:** return it or print it

```python
def simple_interest(principal, rate, time):
    interest = (principal * rate * time) / 100     # process
    return interest                                 # output
```

## 2. Return vs Print

- `return` hands the value back so it can be stored, reused and tested.
- `print` only shows it on screen. A function that only prints returns `None`.
- Rule: **functions return, the `__main__` block prints.**

## 3. The `__main__` Guard

```python
if __name__ == "__main__":
    print(area_circle(10))
```

Runs when the file is executed directly, not when another file imports it.

## 4. Real Input

`input()` always returns a **string**. Convert it first.

```python
celsius = float(input("Celsius: "))
print(celsius_to_fahrenheit(celsius))
```

- `"100" + 50` raises `TypeError`. `int("100") + 50` is `150`.
- `int("abc")` and `int("10.5")` raise `ValueError`.

## 5. Formulas Used

| Problem | Formula |
|---|---|
| average | `total / count` |
| percentage | `(obtained / total) * 100` |
| Celsius → Fahrenheit | `(c * 9 / 5) + 32` (37 °C gives `98.6`) |
| simple interest | `(P * R * T) / 100` (10000, 5, 2 gives `1000.0`) |
| BMI | `weight / height ** 2` (70 kg, 1.75 m gives `22.86`) |
| circle area | `math.pi * r ** 2` (r = 10 gives `314.16`) |
| profit / loss | `selling_price - cost_price` (positive = profit) |
| currency | `amount / exchange_rate` |
| gross salary | `basic + hra + allowance` |
| net salary | `gross - tax` |

## 6. Returning Several Results

Use a **dictionary** so each value has a name.

```python
def student_grade(mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    return {"total": total, "average": total / 3}

result = student_grade(85, 90, 95)
result["total"]        # 270
```

A tuple (`return total, average`) also works. A dictionary names every value.

## 7. Comparison Pattern (profit and loss)

```python
if selling_price > cost_price:
    return {"status": "Profit", "amount": selling_price - cost_price}
elif selling_price < cost_price:
    return {"status": "Loss", "amount": cost_price - selling_price}
return {"status": "No Profit No Loss", "amount": 0}
```

All three outcomes are covered. The last `return` runs when both prices are equal.

## 8. Rounding and Formatting

```python
round(22.857, 2)       # 22.86
round(100.0, 2)        # 100.0   (trailing zero is dropped)
f"{22.0:.2f}"          # '22.00' (always two decimals)
```

## 9. Division

- `/` always gives a float: `270 / 3` is `90.0`.
- `//` is floor division, `%` is the remainder.
- Dividing by zero raises `ZeroDivisionError`, so check the divisor first:

```python
if height <= 0:
    raise ValueError("height must be positive")
```

## 10. Money and Floats

Floats cannot represent values like `0.1` exactly. They are fine for learning. For real money use `decimal.Decimal` or whole units (paise) as integers.

## Quick Revision

- Parameters (input) → calculation (process) → `return` (output).
- Functions return, `__main__` prints.
- `input()` gives a string. Convert it.
- A dictionary names several results.
- Guard against division by zero.