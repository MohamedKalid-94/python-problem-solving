
"""Unit tests for Phase 15 list problem-solving examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "02_list_problems.py"
)

SPEC = importlib.util.spec_from_file_location(
    "list_problems", MODULE_PATH
)
assert SPEC is not None
assert SPEC.loader is not None

list_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(list_problems)


def test_find_max():
    assert list_problems.find_max([10, 20, 5, 30]) == 30
    assert list_problems.find_max([-10, -5, -20]) == -5
    assert list_problems.find_max([7]) == 7


def test_find_max_empty_list():
    import pytest

    with pytest.raises(ValueError, match="list is empty"):
        list_problems.find_max([])


def test_find_min():
    assert list_problems.find_min([10, 20, 5, 30]) == 5
    assert list_problems.find_min([-10, -5, -20]) == -20
    assert list_problems.find_min([7]) == 7


def test_find_min_empty_list():
    import pytest

    with pytest.raises(ValueError, match="list is empty"):
        list_problems.find_min([])


def test_remove_duplicates():
    assert list_problems.remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert list_problems.remove_duplicates([]) == []
    assert list_problems.remove_duplicates([5, 5, 5]) == [5]


def test_reverse_list():
    assert list_problems.reverse_list([1, 2, 3]) == [3, 2, 1]
    assert list_problems.reverse_list([]) == []
    assert list_problems.reverse_list([10]) == [10]


def test_rotate_list():
    assert list_problems.rotate_list([1, 2, 3, 4], 1) == [4, 1, 2, 3]
    assert list_problems.rotate_list([1, 2, 3, 4], 2) == [3, 4, 1, 2]
    assert list_problems.rotate_list([1, 2, 3], 3) == [1, 2, 3]


def test_rotate_list_edge_cases():
    assert list_problems.rotate_list([], 2) == []
    assert list_problems.rotate_list([1, 2, 3], 0) == [1, 2, 3]
    assert list_problems.rotate_list([1, 2, 3], 5) == [2, 3, 1]


def test_move_zeros():
    assert list_problems.move_zeros([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert list_problems.move_zeros([1, 2, 3]) == [1, 2, 3]
    assert list_problems.move_zeros([0, 0, 0]) == [0, 0, 0]
    assert list_problems.move_zeros([]) == []


def test_two_sum():
    assert list_problems.two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert list_problems.two_sum([3, 2, 4], 6) == [1, 2]
    assert list_problems.two_sum([3, 3], 6) == [0, 1]


def test_two_sum_not_found():
    assert list_problems.two_sum([1, 2, 3], 10) == []


def test_main(capsys):
    list_problems.main()
    captured = capsys.readouterr()

    assert "Max:" in captured.out
    assert "Min:" in captured.out
    assert "Remove Duplicates:" in captured.out
    assert "Reverse:" in captured.out
    assert "Rotate:" in captured.out
    assert "Move Zeros:" in captured.out
    assert "Two Sum:" in captured.out


def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Max:" in result.stdout
    assert "Two Sum:" in result.stdout
