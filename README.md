# Python Problem Solving 🚀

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

A structured Python repository that takes you from **programming fundamentals to interview-level problem solving**. Every phase has runnable examples, notes, practice problems and interview questions.

The goal is to learn Python by **writing code, solving problems and building confidence**, on the way to becoming a Python Developer / AI Engineer.

---

## Learning Roadmap

| Phase | Folder | What you learn |
|---|---|---|
| 1 | `phase_01_python_thinking_logic_building` | variables and memory model, input → process → output, operators, decisions, loops, functions, strings, collections |
| 2 | `phase_02_core_programming_logic_patterns` | 15 basic patterns: counter, accumulator, max / min, search, filter, transform, frequency map, grouping, two pointers, sliding window, prefix sum, hash map, nested loops, state tracking, simulation |
| 3 | `phase_03_data_structures_python_builtins` | lists, tuples, dictionaries, sets, `collections` (`Counter`, `defaultdict`, `deque`, `namedtuple`) |
| 4 | `phase_04_comprehensions` | list, dictionary, set, nested and conditional comprehensions |
| 5 | `phase_05_file_handling` | text files, append, CSV, JSON, context managers, `pathlib` |
| 6 | `phase_06_exception_handling` | `try / except / else / finally`, `raise`, custom exceptions, logging |
| 7 | `phase_07_modules_packages` | imports, custom modules, packages, `__main__`, pip, venv, `requirements.txt` |
| 8 | `phase_08_object_oriented_programming` | classes, inheritance, polymorphism, encapsulation, abstraction, magic methods, dataclasses |
| 9 | `phase_09_iterators_generators` | iterator protocol, `yield`, generator expressions, lazy evaluation |
| 10 | `phase_10_functional_programming` | `map`, `filter`, `reduce`, `zip`, `enumerate`, `any`, `all`, `sorted`, higher-order functions |
| 11 | `phase_11_python_internals` | memory model, references, copy, mutability, hashing, identity, namespaces |
| 12 | `phase_12_problem_solving_patterns` | 21 problem-solving patterns as functions with checks (two pointers, sliding window, binary search, stack, recursion, greedy, dynamic programming, graphs, trees) |
| 13 | `phase_13_writing_clean_python` | naming, PEP 8, docstrings, type hints, logging, assertions, refactoring |
| 14 | `phase_14_real_world_python` | 10 console projects (calculator, expense tracker, student system, banking, inventory, library, file organizer, password manager, employee system, contact book) |
| 15 | `phase_15_interview_level_python` | strings, lists, dictionaries, sets, matrices, searching, sorting, recursion, files, OOP, coding patterns |

---

## Repository Structure

```
python-problem-solving/
├── code/
│   ├── phase_01_python_thinking_logic_building/
│   ├── phase_02_core_programming_logic_patterns/
│   ├── ...
│   └── phase_15_interview_level_python/
├── scripts/
│   └── run_examples.py
├── .github/workflows/ci.yml
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── LICENSE
└── .gitignore
```

Each phase folder contains the example scripts and four study files:

| File | Purpose |
|---|---|
| `README.md` | overview, folder structure, expected results, things to know |
| `notes.md` | concise explanations with code |
| `practice.md` | exercises to solve yourself |
| `interview_qanda.md` | interview questions with answers |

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

```bash
git clone https://github.com/MohamedKalid-94/python-problem-solving.git
cd python-problem-solving
python -m venv venv
```

Activate the environment:

```bash
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux / Mac
```

Run one example (from its own folder, because some use local imports):

```bash
cd code/phase_12_problem_solving_patterns/02_optimization_patterns
python 10_sliding_window_complete.py
```

Run **all** examples (the same check that CI uses):

```bash
pip install -r requirements-dev.txt
python scripts/run_examples.py
```

The examples use only the Python standard library (Python 3.10 or newer). Scripts that wait for keyboard input are skipped by the runner.

---

## Continuous Integration

On every push and pull request, GitHub Actions:

1. checks the syntax of all Python files,
2. runs every example script (skipping interactive ones),
3. runs `pytest` when tests exist.

---

## Tools

| Tool | Purpose |
|---|---|
| Python 3.12 | language |
| VS Code | editor |
| Git and GitHub | version control and hosting |
| GitHub Actions | CI |
| pytest | testing |
| ruff | linting and formatting |

---

## Learning Philosophy

> "Consistency beats motivation. Small improvements every day create long-term expertise."

---

## Author

**Mohamed Kalid**

Python Developer | Embedded Systems Engineer | Aspiring AI Engineer

---

## License

This project is licensed under the MIT License. See the `LICENSE` file.

---

## Automated Tests

The repository includes a pytest suite for selected interview-level functions.

Run the tests locally:

```bash
pip install -r requirements-dev.txt
pytest -q
```

Run syntax validation and the runnable learning examples:

```bash
python -m compileall -q code scripts tests
python scripts/run_examples.py
```

GitHub Actions runs syntax validation, the example runner and pytest on pushes and pull requests targeting `main`. The test suite is intentionally expanded phase by phase; a green test run validates the tests that currently exist, not every possible behavior in every example.

## Contributing and Improving

- Keep examples focused on one concept or problem.
- Prefer functions that return values so they can be tested.
- Include normal cases, boundary cases and invalid-input cases where relevant.
- Document time and space complexity for algorithmic solutions.
- Avoid committing generated files, credentials, virtual environments or personal data.

