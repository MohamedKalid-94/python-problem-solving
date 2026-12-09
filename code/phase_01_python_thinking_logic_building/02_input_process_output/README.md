# Topic 02 - Input → Process → Output

## Overview

Every program takes **input**, **processes** it and produces **output**. This topic trains that habit with ten small real-world calculations written as functions that **return** their result. Printing happens only in the `if __name__ == "__main__":` block.

## What You Will Learn

- The Input → Process → Output (IPO) pattern
- Writing a function with parameters that returns a result
- Returning one value vs a dictionary of results
- Formula, transformation, comparison and multi-step patterns
- Keeping calculation (function) separate from printing (`__main__`)
- Reading user input with `input()` and converting it

## Folder Structure

```
02_input_process_output/
├── 01_student_grade.py
├── 02_temperature_converter.py
├── 03_simple_interest.py
├── 04_bmi_calculator.py
├── 05_area_circle.py
├── 06_profit_loss.py
├── 07_currency_converter.py
├── 08_time_converter.py
├── 09_percentage_calculator.py
├── 10_salary_calculator.py
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## Programs and Results

| File | Problem | Pattern | Output |
|---|---|---|---|
| 01 student_grade | total, average, percentage of 3 marks | IPO | `{'total': 270, 'average': 90.0, 'percentage': 90.0}` |
| 02 temperature_converter | Celsius → Fahrenheit (37 °C) | Transformation | `98.6` |
| 03 simple_interest | `(P × R × T) / 100` | Formula | `1000.0` |
| 04 bmi_calculator | weight / height² | Formula | `22.86` |
| 05 area_circle | area of a circle, radius 10 | Formula | `314.16` |
| 06 profit_loss | profit or loss | Comparison | `{'status': 'Profit', 'amount': 150}` |
| 07 currency_converter | INR → USD | Transformation | `100.0` |
| 08 time_converter | hours → minutes and seconds | Unit conversion | `{'minutes': 120, 'seconds': 7200}` |
| 09 percentage_calculator | obtained / total × 100 | Ratio | `84.0` |
| 10 salary_calculator | gross and net salary | Multi-step | `{'gross_salary': 65000, 'net_salary': 57000}` |

## The Pattern

```python
def calculate_something(a, b):        # INPUT arrives as parameters
    result = a * b                    # PROCESS
    return result                     # OUTPUT is returned, not printed

if __name__ == "__main__":
    print(calculate_something(2, 3))  # printing only here
```

## How to Run

```
cd code/phase_01_python_thinking_logic_building/02_input_process_output
python 01_student_grade.py
```

## Things to Know About These Files

- **No file calls `input()`.** The folder name says "input", but every script uses fixed values. Add `float(input(...))` in the `__main__` block to read real input.
- **`04_bmi_calculator.py` is labelled "Formula + Decision" but has no decision.** Add a category (under 18.5 underweight, under 25 normal, under 30 overweight, otherwise obese), or change the label.
- **Division by zero is not guarded.** `calculate_bmi(70, 0)`, `calculate_percentage(1, 0)` and `inr_to_usd(100, 0)` raise `ZeroDivisionError`. Add a `ValueError` check once you reach exceptions.
- **`08_time_converter.py` only converts hours** (2 hours gives 120 minutes and 7200 seconds). Add minutes → seconds, or rename it.
- Money and rates use floats. For real money use integers or `Decimal`.
- These functions are the bridge to phase 6 (functions) and phase 15 (functions with `assert` checks).

## Skills After This Topic

- Break a problem into input, process and output
- Write functions that return results instead of printing them
- Choose between returning one value and a dictionary
- Convert user input to numbers