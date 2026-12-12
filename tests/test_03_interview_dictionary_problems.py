
"""Unit tests for Phase 15 dictionary problem-solving examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "03_dictionary_problems.py"
)

SPEC = importlib.util.spec_from_file_location("dictionary_problems", MODULE_PATH)
assert SPEC is not None
assert SPEC.loader is not None
dictionary_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(dictionary_problems)


def test_frequency_count():
    assert dictionary_problems.frequency_count("python") == {
        "p": 1, "y": 1, "t": 1, "h": 1, "o": 1, "n": 1
    }
    assert dictionary_problems.frequency_count("hello") == {
        "h": 1, "e": 1, "l": 2, "o": 1
    }


def test_frequency_count_edge_cases():
    assert dictionary_problems.frequency_count("") == {}
    assert dictionary_problems.frequency_count("aaaa") == {"a": 4}
    assert dictionary_problems.frequency_count("a A") == {
        "a": 1, " ": 1, "A": 1
    }


def test_word_count():
    assert dictionary_problems.word_count(["ai", "python", "ai"]) == {
        "ai": 2, "python": 1
    }


def test_word_count_edge_cases():
    assert dictionary_problems.word_count([]) == {}
    assert dictionary_problems.word_count(["python"]) == {"python": 1}
    assert dictionary_problems.word_count(["AI", "ai"]) == {
        "AI": 1, "ai": 1
    }


def test_merge_dicts():
    assert dictionary_problems.merge_dicts(
        {"a": 1}, {"b": 2}
    ) == {"a": 1, "b": 2}


def test_merge_dicts_duplicate_keys():
    assert dictionary_problems.merge_dicts(
        {"a": 1, "b": 2}, {"b": 99, "c": 3}
    ) == {"a": 1, "b": 99, "c": 3}


def test_merge_dicts_empty():
    assert dictionary_problems.merge_dicts({}, {}) == {}
    assert dictionary_problems.merge_dicts({"a": 1}, {}) == {"a": 1}
    assert dictionary_problems.merge_dicts({}, {"b": 2}) == {"b": 2}


def test_find_duplicates():
    assert dictionary_problems.find_duplicates(
        [1, 2, 2, 3, 3, 3]
    ) == {2: 2, 3: 3}


def test_find_duplicates_edge_cases():
    assert dictionary_problems.find_duplicates([]) == {}
    assert dictionary_problems.find_duplicates([1, 2, 3]) == {}
    assert dictionary_problems.find_duplicates([5, 5, 5]) == {5: 3}


def test_main(capsys):
    dictionary_problems.main()
    output = capsys.readouterr().out

    assert "Frequency:" in output
    assert "Words:" in output
    assert "Merge:" in output
    assert "Duplicates:" in output


def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Frequency:" in result.stdout
    assert "Duplicates:" in result.stdout
