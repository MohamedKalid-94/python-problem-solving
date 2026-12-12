
"""Unit tests for Phase 15 searching algorithm examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "06_searching_algorithms.py"
)

SPEC = importlib.util.spec_from_file_location(
    "searching_algorithms", MODULE_PATH
)
assert SPEC is not None
assert SPEC.loader is not None
searching_algorithms = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(searching_algorithms)


def test_linear_search():
    assert searching_algorithms.linear_search([1, 3, 5, 7], 5) == 2
    assert searching_algorithms.linear_search([10, 20, 30], 10) == 0
    assert searching_algorithms.linear_search([10, 20, 30], 30) == 2


def test_linear_search_not_found():
    assert searching_algorithms.linear_search([1, 2, 3], 10) == -1


def test_linear_search_edge_cases():
    assert searching_algorithms.linear_search([], 1) == -1
    assert searching_algorithms.linear_search([5], 5) == 0
    assert searching_algorithms.linear_search([5], 1) == -1


def test_binary_search():
    nums = [1, 3, 5, 7, 9, 11, 13]

    assert searching_algorithms.binary_search(nums, 7) == 3
    assert searching_algorithms.binary_search(nums, 1) == 0
    assert searching_algorithms.binary_search(nums, 13) == 6


def test_binary_search_not_found():
    assert searching_algorithms.binary_search([1, 3, 5, 7], 4) == -1
    assert searching_algorithms.binary_search([1, 3, 5, 7], 10) == -1


def test_binary_search_edge_cases():
    assert searching_algorithms.binary_search([], 1) == -1
    assert searching_algorithms.binary_search([5], 5) == 0
    assert searching_algorithms.binary_search([5], 1) == -1


def test_binary_search_even_length():
    assert searching_algorithms.binary_search([2, 4, 6, 8], 4) == 1
    assert searching_algorithms.binary_search([2, 4, 6, 8], 8) == 3


def test_main(capsys):
    searching_algorithms.main()
    output = capsys.readouterr().out

    assert "Linear:" in output
    assert "Binary:" in output
    assert "Binary (not found):" in output


def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Linear:" in result.stdout
    assert "Binary:" in result.stdout
