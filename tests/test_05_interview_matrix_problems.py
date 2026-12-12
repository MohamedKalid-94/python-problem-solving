
"""Unit tests for Phase 15 matrix problem-solving examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "05_matrix_problems.py"
)

SPEC = importlib.util.spec_from_file_location("matrix_problems", MODULE_PATH)
assert SPEC is not None
assert SPEC.loader is not None
matrix_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(matrix_problems)


def test_matrix_add():
    assert matrix_problems.matrix_add(
        [[1, 2], [3, 4]], [[5, 6], [7, 8]]
    ) == [[6, 8], [10, 12]]


def test_matrix_add_edge_cases():
    assert matrix_problems.matrix_add([], []) == []
    assert matrix_problems.matrix_add([[1, 2, 3]], [[4, 5, 6]]) == [
        [5, 7, 9]
    ]


def test_matrix_add_different_shapes():
    with pytest.raises(ValueError, match="matrices must have the same shape"):
        matrix_problems.matrix_add([[1, 2]], [[1], [2]])


def test_matrix_add_different_row_lengths():
    with pytest.raises(ValueError, match="matrices must have the same shape"):
        matrix_problems.matrix_add([[1, 2], [3]], [[1, 2], [3, 4]])


def test_transpose():
    assert matrix_problems.transpose(
        [[1, 2], [3, 4]]
    ) == [[1, 3], [2, 4]]


def test_transpose_rectangular_matrix():
    assert matrix_problems.transpose(
        [[1, 2, 3], [4, 5, 6]]
    ) == [[1, 4], [2, 5], [3, 6]]


def test_transpose_edge_cases():
    assert matrix_problems.transpose([]) == []


def test_diagonal_sum():
    assert matrix_problems.diagonal_sum(
        [[1, 2], [3, 4]]
    ) == 5
    assert matrix_problems.diagonal_sum(
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    ) == 15


def test_diagonal_sum_single_element():
    assert matrix_problems.diagonal_sum([[10]]) == 10


def test_diagonal_sum_empty_matrix():
    assert matrix_problems.diagonal_sum([]) == 0


def test_search_matrix():
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    assert matrix_problems.search_matrix(matrix, 5) is True
    assert matrix_problems.search_matrix(matrix, 9) is True
    assert matrix_problems.search_matrix(matrix, 10) is False


def test_search_matrix_edge_cases():
    assert matrix_problems.search_matrix([], 1) is False
    assert matrix_problems.search_matrix([[1, 2]], 2) is True
    assert matrix_problems.search_matrix([[1, 2]], 3) is False


def test_main(capsys):
    matrix_problems.main()
    output = capsys.readouterr().out

    assert "Add:" in output
    assert "Transpose:" in output
    assert "Diagonal:" in output
    assert "Search:" in output


def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Add:" in result.stdout
    assert "Search:" in result.stdout
