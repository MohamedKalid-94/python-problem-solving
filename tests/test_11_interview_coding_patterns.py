
"""
=========================================================
Phase 15 - Interview-Level Python
Test Module: 11 Coding Patterns

Test Coverage:

1. Accumulator Pattern
2. Counter Pattern
3. Frequency Pattern
4. Two Pointer Pattern
5. Sliding Window Pattern
6. Main Function
7. Standalone Script Execution

=========================================================
"""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest


# ---------------------------------------------------------
# Module Import
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

MODULE_PATH = (
    PROJECT_ROOT
    / "code"
    / "phase_15_interview_level_python"
    / "11_coding_patterns.py"
)

SPEC = importlib.util.spec_from_file_location(
    "coding_patterns",
    MODULE_PATH,
)

if SPEC is None or SPEC.loader is None:
    raise ImportError(
        f"Unable to load module from {MODULE_PATH}"
    )

coding_patterns = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(coding_patterns)


# ---------------------------------------------------------
# 1. Accumulator Pattern
# ---------------------------------------------------------

def test_accumulator_pattern():
    assert coding_patterns.accumulator_pattern([1, 2, 3, 4]) == 10


def test_accumulator_pattern_edge_cases():
    assert coding_patterns.accumulator_pattern([]) == 0
    assert coding_patterns.accumulator_pattern([5]) == 5
    assert coding_patterns.accumulator_pattern([-1, -2, -3]) == -6
    assert coding_patterns.accumulator_pattern([10, -5, 5]) == 10


# ---------------------------------------------------------
# 2. Counter Pattern
# ---------------------------------------------------------

def test_counter_pattern():
    assert coding_patterns.counter_pattern([1, -2, 3, 0, 5]) == 3


def test_counter_pattern_edge_cases():
    assert coding_patterns.counter_pattern([]) == 0
    assert coding_patterns.counter_pattern([1, 2, 3]) == 3
    assert coding_patterns.counter_pattern([-1, -2, 0]) == 0
    assert coding_patterns.counter_pattern([0, 0, 0]) == 0


# ---------------------------------------------------------
# 3. Frequency Pattern
# ---------------------------------------------------------

def test_frequency_pattern():
    assert coding_patterns.frequency_pattern(
        [1, 1, 2, 3, 3, 3]
    ) == {
        1: 2,
        2: 1,
        3: 3,
    }


def test_frequency_pattern_edge_cases():
    assert coding_patterns.frequency_pattern([]) == {}

    assert coding_patterns.frequency_pattern([5]) == {
        5: 1,
    }

    assert coding_patterns.frequency_pattern(
        [-1, -1, 0]
    ) == {
        -1: 2,
        0: 1,
    }


# ---------------------------------------------------------
# 4. Two Pointer Pattern
# ---------------------------------------------------------

def test_two_pointer():
    assert coding_patterns.two_pointer(
        [1, 2, 3, 4, 6], 6
    ) == [1, 3]


def test_two_pointer_not_found():
    assert coding_patterns.two_pointer(
        [1, 2, 3, 4], 20
    ) == []


def test_two_pointer_edge_cases():
    assert coding_patterns.two_pointer([], 5) == []

    assert coding_patterns.two_pointer([5], 10) == []

    assert coding_patterns.two_pointer(
        [1, 2], 3
    ) == [0, 1]

    assert coding_patterns.two_pointer(
        [-3, -1, 0, 4], 3
    ) == [1, 3]


# ---------------------------------------------------------
# 5. Sliding Window Pattern
# ---------------------------------------------------------

def test_sliding_window():
    assert coding_patterns.sliding_window(
        [1, 2, 3, 4, 5], 3
    ) == 12


def test_sliding_window_edge_cases():
    assert coding_patterns.sliding_window([5], 1) == 5

    assert coding_patterns.sliding_window(
        [1, 2, 3], 3
    ) == 6

    assert coding_patterns.sliding_window(
        [-1, -2, -3], 2
    ) == -3

    assert coding_patterns.sliding_window(
        [2, 2, 2, 2], 2
    ) == 4


@pytest.mark.parametrize("k", [0, -1, 4])
def test_sliding_window_invalid_k(k):
    with pytest.raises(
        ValueError,
        match="k must be between 1 and the list length",
    ):
        coding_patterns.sliding_window([1, 2, 3], k)


def test_sliding_window_empty_list():
    with pytest.raises(ValueError):
        coding_patterns.sliding_window([], 1)


# ---------------------------------------------------------
# 6. Main Function
# ---------------------------------------------------------

def test_main(capsys):
    coding_patterns.main()

    output = capsys.readouterr().out

    assert "Accumulator: 6" in output
    assert "Counter: 2" in output
    assert "Frequency:" in output
    assert "Two Pointer: [0, 3]" in output
    assert "Sliding Window: 12" in output


# ---------------------------------------------------------
# 7. Standalone Script Execution
# ---------------------------------------------------------

def test_script_execution():
    script_path = (
        PROJECT_ROOT
        / "code"
        / "phase_15_interview_level_python"
        / "11_coding_patterns.py"
    )

    result = subprocess.run(
        [sys.executable, str(script_path)],
        capture_output=True,
        text=True,
        check=True,
        cwd=PROJECT_ROOT,
    )

    assert "Accumulator: 6" in result.stdout
    assert "Counter: 2" in result.stdout
    assert "Frequency:" in result.stdout
    assert "Two Pointer: [0, 3]" in result.stdout
    assert "Sliding Window: 12" in result.stdout
