
"""Unit tests for Phase 15 recursion problem-solving examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "08_recursion_problems.py"
)

SPEC = importlib.util.spec_from_file_location(
    "recursion_problems", MODULE_PATH
)
assert SPEC is not None
assert SPEC.loader is not None
recursion_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(recursion_problems)


@pytest.mark.parametrize(
    ("number", "expected"),
    [(0, 1), (1, 1), (5, 120), (6, 720)],
)
def test_factorial(number, expected):
    assert recursion_problems.factorial(number) == expected


def test_factorial_negative_number():
    with pytest.raises(ValueError, match="n must be 0 or more"):
        recursion_problems.factorial(-1)


@pytest.mark.parametrize(
    ("number", "expected"),
    [(0, 0), (1, 1), (2, 1), (5, 5), (6, 8), (10, 55)],
)
def test_fibonacci(number, expected):
    assert recursion_problems.fibonacci(number) == expected


def test_fibonacci_negative_number():
    with pytest.raises(ValueError, match="n must be 0 or more"):
        recursion_problems.fibonacci(-1)


def test_fibonacci_larger_number():
    assert recursion_problems.fibonacci(20) == 6765
    assert recursion_problems.fibonacci(40) == 102334155


@pytest.mark.parametrize(
    ("number", "expected"),
    [(0, 0), (1, 1), (5, 15), (10, 55)],
)
def test_sum_numbers(number, expected):
    assert recursion_problems.sum_numbers(number) == expected


def test_sum_numbers_negative_number():
    with pytest.raises(ValueError, match="n must be 0 or more"):
        recursion_problems.sum_numbers(-1)


def test_main(capsys):
    recursion_problems.main()
    output = capsys.readouterr().out

    assert "Factorial:" in output
    assert "Fibonacci:" in output
    assert "Fibonacci(40):" in output
    assert "Sum:" in output


def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Factorial:" in result.stdout
    assert "Fibonacci:" in result.stdout
    assert "Sum:" in result.stdout
