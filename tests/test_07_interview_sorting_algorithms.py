
"""Unit tests for Phase 15 sorting algorithm examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "07_sorting_algorithms.py"
)

SPEC = importlib.util.spec_from_file_location(
    "sorting_algorithms", MODULE_PATH
)
assert SPEC is not None
assert SPEC.loader is not None
sorting_algorithms = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sorting_algorithms)


def test_bubble_sort():
    assert sorting_algorithms.bubble_sort([5, 2, 8, 1]) == [1, 2, 5, 8]
    assert sorting_algorithms.bubble_sort([3, 2, 1]) == [1, 2, 3]


def test_bubble_sort_edge_cases():
    assert sorting_algorithms.bubble_sort([]) == []
    assert sorting_algorithms.bubble_sort([5]) == [5]
    assert sorting_algorithms.bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert sorting_algorithms.bubble_sort([3, 3, 1, 1]) == [1, 1, 3, 3]


def test_bubble_sort_negative_numbers():
    assert sorting_algorithms.bubble_sort([0, -5, 3, -1]) == [-5, -1, 0, 3]


def test_selection_sort():
    assert sorting_algorithms.selection_sort([5, 2, 8, 1]) == [1, 2, 5, 8]
    assert sorting_algorithms.selection_sort([3, 2, 1]) == [1, 2, 3]


def test_selection_sort_edge_cases():
    assert sorting_algorithms.selection_sort([]) == []
    assert sorting_algorithms.selection_sort([5]) == [5]
    assert sorting_algorithms.selection_sort([1, 2, 3]) == [1, 2, 3]
    assert sorting_algorithms.selection_sort([3, 3, 1, 1]) == [1, 1, 3, 3]


def test_selection_sort_negative_numbers():
    assert sorting_algorithms.selection_sort([0, -5, 3, -1]) == [-5, -1, 0, 3]


def test_sort_functions_modify_original_list():
    bubble_values = [3, 1, 2]
    selection_values = [3, 1, 2]

    bubble_result = sorting_algorithms.bubble_sort(bubble_values)
    selection_result = sorting_algorithms.selection_sort(selection_values)

    assert bubble_values == [1, 2, 3]
    assert selection_values == [1, 2, 3]
    assert bubble_result is bubble_values
    assert selection_result is selection_values


def test_main(capsys):
    sorting_algorithms.main()
    output = capsys.readouterr().out

    assert "Bubble:" in output
    assert "Selection:" in output


def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Bubble:" in result.stdout
    assert "Selection:" in result.stdout
