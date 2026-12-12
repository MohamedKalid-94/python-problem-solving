# Python Problem Solving 🚀

![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-success?logo=githubactions)
![Tests](https://img.shields.io/badge/Tests-134%20Passed-brightgreen)
![Coverage](https://img.shields.io/badge/Coverage-97%25-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

A structured Python learning repository that takes you from **programming fundamentals to interview-level problem solving**.

Every phase contains runnable examples, notes, practice problems and interview questions.

The goal is to learn Python by **writing code, solving problems and building confidence**, on the journey toward becoming a Python Developer / AI Engineer.

---

## Table of Contents

- [Learning Roadmap](#learning-roadmap)
- [Repository Structure](#repository-structure)
- [How to Study](#how-to-study)
- [How to Run](#how-to-run)
- [Automated Tests](#automated-tests)
- [Continuous Integration](#continuous-integration)
- [Tools](#tools)
- [Learning Philosophy](#learning-philosophy)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

---

## Learning Roadmap

| Phase | Folder | What You Learn |
|---|---|---|
| 1 | `phase_01_python_thinking_logic_building` | Variables and memory model, input → process → output, operators, decisions, loops, functions, strings, collections |
| 2 | `phase_02_core_programming_logic_patterns` | 15 basic patterns: counter, accumulator, max/min, search, filter, transform, frequency map, grouping, two pointers, sliding window, prefix sum, hash map, nested loops, state tracking, simulation |
| 3 | `phase_03_data_structures_python_builtins` | Lists, tuples, dictionaries, sets, `collections` (`Counter`, `defaultdict`, `deque`, `namedtuple`) |
| 4 | `phase_04_comprehensions` | List, dictionary, set, nested and conditional comprehensions |
| 5 | `phase_05_file_handling` | Text files, append, CSV, JSON, context managers, `pathlib` |
| 6 | `phase_06_exception_handling` | `try / except / else / finally`, `raise`, custom exceptions, logging |
| 7 | `phase_07_modules_packages` | Imports, custom modules, packages, `__main__`, pip, venv, `requirements.txt` |
| 8 | `phase_08_object_oriented_programming` | Classes, inheritance, polymorphism, encapsulation, abstraction, magic methods, dataclasses |
| 9 | `phase_09_iterators_generators` | Iterator protocol, `yield`, generator expressions, lazy evaluation |
| 10 | `phase_10_functional_programming` | `map`, `filter`, `reduce`, `zip`, `enumerate`, `any`, `all`, `sorted`, higher-order functions |
| 11 | `phase_11_python_internals` | Memory model, references, copy, mutability, hashing, identity, namespaces |
| 12 | `phase_12_problem_solving_patterns` | 21 problem-solving patterns: two pointers, sliding window, binary search, stack, recursion, greedy, dynamic programming, graphs, trees |
| 13 | `phase_13_writing_clean_python` | Naming, PEP 8, docstrings, type hints, logging, assertions, refactoring |
| 14 | `phase_14_real_world_python` | 10 console projects: calculator, expense tracker, student system, banking, inventory, library, file organizer, password manager, employee system, contact book |
| 15 | `phase_15_interview_level_python` | Strings, lists, dictionaries, sets, matrices, searching, sorting, recursion, files, OOP, coding patterns |

---

## Repository Structure

```text
python-problem-solving/
│
├── code/
│   ├── phase_01_python_thinking_logic_building/
│   ├── phase_02_core_programming_logic_patterns/
│   ├── ...
│   └── phase_15_interview_level_python/
│
├── scripts/
│   └── run_examples.py
│
├── tests/
│   ├── test_01_interview_string_problems.py
│   ├── ...
│   └── test_11_interview_coding_patterns.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── LICENSE
└── .gitignore
```

Each phase folder contains learning resources:

| File | Purpose |
|---|---|
| `README.md` | Overview, folder structure, expected results and things to know |
| `notes.md` | Concise explanations with code |
| `practice.md` | Exercises to solve yourself |
| `interview_qanda.md` | Interview questions with answers |

---

## How to Study

1. Read the phase `README.md`.
2. Run the example scripts and **predict the output first**.
3. Read `notes.md`.
4. Solve `practice.md` without looking at the solutions.
5. Answer the interview questions out loud.
6. Move to the next phase.

---

## How to Run

Clone the repository:

```bash
git clone https://github.com/MohamedKalid-94/python-problem-solving.git

cd python-problem-solving
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate
```

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run one example:

```bash
python code/phase_15_interview_level_python/01_string_problems.py
```

Run all runnable examples:

```bash
python scripts/run_examples.py
```

The examples use the Python standard library. Scripts that require keyboard input are skipped by the example runner.

---

## Automated Tests

The repository includes automated tests using `pytest` for selected interview-level Python functions.

### Latest verified results

| Metric | Result |
|---|---:|
| Total tests | 134 |
| Passed | 134 |
| Failed | 0 |
| Code coverage | 97% |

### Run tests locally

```bash
pytest -v tests/
```

### Run tests with coverage

```bash
pytest -v --cov=code --cov-report=term-missing
```

### Run syntax validation

```bash
python -m compileall -q code scripts tests
```

The test suite covers normal scenarios, edge cases, invalid inputs, function outputs and standalone script execution.

Testing is expanded phase by phase. A passing test run validates the tests currently available, not every possible behavior in every example.

---

## Continuous Integration

GitHub Actions automatically validates the repository on pushes and pull requests targeting `main`.

The workflow:

1. Checks Python syntax.
2. Runs the runnable learning examples.
3. Runs the automated pytest suite.

This helps maintain code quality and detect regressions as the repository grows.

---

## Tools

| Tool | Purpose |
|---|---|
| Python 3.12 | Programming language |
| VS Code | Code editor |
| Git and GitHub | Version control and hosting |
| GitHub Actions | Continuous integration |
| pytest | Automated testing |
| pytest-cov | Test coverage |
| Ruff | Python linting and formatting |

---

## Learning Philosophy

> Consistency beats motivation. Small improvements every day create long-term expertise.

Learn by doing. Understand the logic behind every solution. Practise consistently and build the confidence to solve unfamiliar problems independently.

---

## Contributing

Contributions and suggestions are welcome.

- Keep examples focused on one concept or problem.
- Prefer functions that return values so they can be tested.
- Include normal cases, boundary cases and invalid-input cases where relevant.
- Document time and space complexity for algorithmic solutions.
- Follow readable Python coding practices.
- Avoid committing generated files, credentials, virtual environments or personal data.
- Run the relevant tests before submitting changes.

---

## Author

**Mohamed Kalid**

Python Developer | Embedded Systems Engineer | Aspiring AI Engineer

GitHub: [MohamedKalid-94](https://github.com/MohamedKalid-94)

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
