# Topic 02 - Input → Process → Output

## Overview

Every program follows one basic shape: take **input**, **process** it, produce **output**. This topic trains that habit with small real-world calculations written as functions.

## What You Will Learn

- The Input → Process → Output (IPO) pattern
- Writing a function that takes values and returns a result
- Returning one value vs returning a dictionary of results
- Formula, transformation, comparison and multi-step calculation patterns
- Keeping calculation (function) separate from printing (`__main__` block)
- Reading real user input with `input()` and converting it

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

## Programs

| File | Problem | Pattern | Sample Output |
|---|---|---|---|
| 01_student_grade.py | Total, average, percentage of 3 marks | Input → Process → Output | `{'total': 270, 'average': 90.0, 'percentage': 90.0}` |
| 02_temperature_converter.py | Celsius to Fahrenheit | Transformation | `98.6` |
| 03_simple_interest.py | Simple interest | Formula | `1000.0` |
| 04_bmi_calculator.py | BMI from weight and height | Formula | `22.86` |
| 05_area_circle.py | Area of a circle | Formula | `314.16` |
| 06_profit_loss.py | Profit or loss | Comparison | `{'status': 'Profit', 'amount': 150}` |
| 07_currency_converter.py | INR to USD | Transformation | `100.0` |
| 08_time_converter.py | Hours to minutes and seconds | Unit conversion | `{'minutes': 120, 'seconds': 7200}` |
| 09_percentage_calculator.py | Percentage from marks | Ratio | `84.0` |
| 10_salary_calculator.py | Gross and net salary | Multi-step calculation | `{'gross_salary': 65000, 'net_salary': 57000}` |

## The Pattern

```
INPUT (arguments)  →  PROCESS (calculation)  →  OUTPUT (return value)
```

Each file has the same structure:

```python
def calculate_something(a, b):      # INPUT arrives as parameters
    result = a * b                  # PROCESS
    return result                   # OUTPUT is returned, not printed


if __name__ == "__main__":
    print(calculate_something(2, 3))   # printing happens only here
```

## How to Run

```
python code/phase_01_python_thinking_logic_building/02_input_process_output/01_student_grade.py
```

## Important Notes

- Functions only calculate and return. The `__main__` block prints.
- Division by zero is not handled yet (for example `height = 0`, `total_marks = 0`, `exchange_rate = 0`). Validation comes in the exception handling phase.
- `input()` always returns a string, so convert it with `int()` or `float()`.

## Skills After This Topic

- Break any simple problem into input, process and output
- Write functions that return results instead of printing them
- Choose between returning a single value and a dictionary
- Convert user input to numbers safely