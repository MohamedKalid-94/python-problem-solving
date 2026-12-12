
"""Unit tests for Phase 15 set problem-solving examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "04_set_problems.py"
)

SPEC = importlib.util.spec_from_file_location("set_problems", MODULE_PATH)
assert SPEC is not None
assert SPEC.loader is not None
set_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(set_problems)


def test_remove_duplicates():
    assert set_problems.remove_duplicates([1, 2, 2, 3, 1]) == {1, 2, 3}
    assert set_problems.remove_duplicates([]) == set()
    assert set_problems.remove_duplicates([5, 5, 5]) == {5}


def test_intersection():
    assert set_problems.intersection(
        [1, 2, 3, 4], [3, 4, 5, 6]
    ) == {3, 4}
    assert set_problems.intersection([1, 2], [3, 4]) == set()
    assert set_problems.intersection([], [1, 2]) == set()


def test_union():
    assert set_problems.union(
        [1, 2, 3], [3, 4, 5]
    ) == {1, 2, 3, 4, 5}
    assert set_problems.union([], [1, 2]) == {1, 2}
    assert set_problems.union([], []) == set()


def test_difference():
    assert set_problems.difference(
        [1, 2, 3, 4], [3, 4, 5]
    ) == {1, 2}
    assert set_problems.difference([1, 2], [1, 2]) == set()
    assert set_problems.difference([], [1, 2]) == set()


def test_is_subset():
    assert set_problems.is_subset([1, 2], [1, 2, 3]) is True
    assert set_problems.is_subset([1, 4], [1, 2, 3]) is False
    assert set_problems.is_subset([], [1, 2]) is True
    assert set_problems.is_subset([1, 2], [1, 2]) is True


def test_main(capsys):
    set_problems.main()
    output = capsys.readouterr().out

    assert "Unique:" in output
    assert "Intersection:" in output
    assert "Union:" in output
    assert "Difference:" in output
    assert "Subset:" in output


def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Unique:" in result.stdout
    assert "Subset:" in result.stdout
