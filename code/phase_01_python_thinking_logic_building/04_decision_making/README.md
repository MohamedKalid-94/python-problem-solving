# Topic 04 - Decision Making

## Overview

Decision making lets a program choose what to do. This topic covers `if`, `if / else`, `if / elif / else`, nested `if`, combined conditions, guard clauses and common decision patterns (range checking, category selection, validation, a decision tree). Each script is a small real-world case such as login, voting, grades, tickets, bank withdrawal, admission and promotion.

## What You Will Learn

- Simple `if` statements and indentation
- `if / else` for two outcomes
- `if / elif / else` for several outcomes (and why the order matters)
- Nested `if` and when to combine conditions with `and` / `or` instead
- Multiple conditions for eligibility and approval rules
- Guard clauses: reject invalid input first
- Patterns: range checking, category selection, validation, decision tree

## Folder Structure

```
04_decision_making/
├── 01_simple_if/               (4 scripts)
├── 02_if_else/                 (4)
├── 03_if_elif_else/            (4)
├── 04_nested_if/               (4)
├── 05_multiple_conditions/     (4)
├── 06_guard_clauses/           (4)
├── 07_decision_patterns/       (4)
├── README.md
├── notes.md
├── practice.md
└── interview_questions.md
```

## What Each Subfolder Shows

| Subfolder | Scripts and results |
|---|---|
| 01 Simple if | positive number (`Number is positive`), even number, login status (`Welcome User`), temperature (`High temperature warning`) |
| 02 If / else | even or odd (`Number is odd`), pass or fail (`Student Failed`), age eligibility (`Not eligible for voting`), discount (`Discount available`) |
| 03 If / elif / else | grade calculation (`Grade B`), ticket category (`Adult Ticket`), salary bonus (`Medium Bonus`), weather (`Cold Weather`) |
| 04 Nested if | login with role (`Login successful - Manager Access`), bank withdrawal (`Withdrawal Successful`), student admission (`Admission Approved`), promotion (`Promotion Approved`) |
| 05 Multiple conditions | voting (`Eligible for voting`), job application (`Eligible for interview`), credit card (`Credit Card Approved`), exam (`Allowed for Exam`) |
| 06 Guard clauses | validate age (`Access denied: Age must be 18 or above`), username (`Username accepted`), payment (`Payment successful`), file (`File uploaded successfully`) |
| 07 Decision patterns | range checking (`Very Good`), category selection (`Gold Customer`), validation (`Registration successful`), decision tree (`Promotion Recommended`) |

## How to Run

```
cd code/phase_01_python_thinking_logic_building/04_decision_making/03_if_elif_else
python 01_grade_calculation.py
```

## Things to Know About These Files

- **Every value is hardcoded, so each file runs exactly one branch.** To see the other branches, change the values (age, marks, balance) and run again.
- **The "guard clause" files are `if / elif / else` chains.** True guard clauses use an early `return` inside a **function**. As scripts, they check the invalid cases first and put the success message in the final `else`. Wrap them in a function to practice the real pattern.
- **Some conditions compare a boolean with `False`** (`payment_completed == False`). Write `if not payment_completed:`.
- **Order matters in `elif` chains.** The first true condition wins, so check the most specific or highest range first.
- **Boundaries** (`>`, `>=`) decide edge cases such as age exactly 18 or marks exactly 50. Test the boundary values.
- **Nested `if` can often be flattened** with `and` or with guard clauses to avoid deep indentation.
- **Plain text passwords in code** (login examples) are for learning only. Real programs compare hashes.
- Check whether blank and whitespace-only usernames are rejected in the username validation.

## Skills After This Topic

- Write clear `if / elif / else` logic
- Choose between nested conditions, combined conditions and guard clauses
- Test the boundaries and every branch
- Turn a business rule into code