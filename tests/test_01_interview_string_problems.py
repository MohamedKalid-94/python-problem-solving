
"""Unit tests for Phase 15 string problem-solving examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest


# Load the actual string problems module.
MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "01_string_problems.py"
)

SPEC = importlib.util.spec_from_file_location(
    "string_problems", MODULE_PATH
)

assert SPEC is not None
assert SPEC.loader is not None

string_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(string_problems)


# ---------------------------------------------------------
# 1. Reverse String
# ---------------------------------------------------------

def test_reverse_string():
    assert string_problems.reverse_string("python") == "nohtyp"
    assert string_problems.reverse_string("hello") == "olleh"
    assert string_problems.reverse_string("") == ""
    assert string_problems.reverse_string("a") == "a"


# ---------------------------------------------------------
# 2. Palindrome
# ---------------------------------------------------------

def test_is_palindrome():
    assert string_problems.is_palindrome("madam") is True
    assert string_problems.is_palindrome("racecar") is True
    assert string_problems.is_palindrome("hello") is False


def test_is_palindrome_edge_cases():
    assert (
        string_problems.is_palindrome(
            "A man, a plan, a canal: Panama"
        )
        is True
    )
    assert string_problems.is_palindrome("") is True
    assert string_problems.is_palindrome("12321") is True
    assert string_problems.is_palindrome("Python 123") is False


# ---------------------------------------------------------
# 3. Character Frequency
# ---------------------------------------------------------

def test_character_frequency():
    assert string_problems.character_frequency("hello") == {
        "h": 1,
        "e": 1,
        "l": 2,
        "o": 1,
    }

    assert string_problems.character_frequency("") == {}
    assert string_problems.character_frequency("aaa") == {"a": 3}


def test_character_frequency_case_and_spaces():
    assert string_problems.character_frequency("a A") == {
        "a": 1,
        " ": 1,
        "A": 1,
    }


# ---------------------------------------------------------
# 4. Remove Duplicate Characters
# ---------------------------------------------------------

def test_remove_duplicates():
    assert string_problems.remove_duplicates("programming") == "progamin"
    assert string_problems.remove_duplicates("banana") == "ban"
    assert string_problems.remove_duplicates("") == ""
    assert string_problems.remove_duplicates("aaaa") == "a"


# ---------------------------------------------------------
# 5. Anagram
# ---------------------------------------------------------

def test_check_anagram():
    assert string_problems.check_anagram("listen", "silent") is True
    assert string_problems.check_anagram("earth", "heart") is True
    assert string_problems.check_anagram("hello", "world") is False


def test_check_anagram_case_and_spaces():
    assert string_problems.check_anagram("Dormitory", "Dirty room") is True
    assert string_problems.check_anagram("Listen", "Silent") is True
    assert string_problems.check_anagram("", "") is True


# ---------------------------------------------------------
# 6. Count Vowels
# ---------------------------------------------------------

def test_count_vowels():
    assert string_problems.count_vowels("education") == 5
    assert string_problems.count_vowels("python") == 1
    assert string_problems.count_vowels("AEIOU") == 5
    assert string_problems.count_vowels("") == 0


def test_count_vowels_without_vowels():
    assert string_problems.count_vowels("rhythm") == 0
    assert string_problems.count_vowels("12345") == 0


# ---------------------------------------------------------
# 7. First Non-Repeating Character
# ---------------------------------------------------------

def test_first_non_repeating():
    assert string_problems.first_non_repeating("aabbcd") == "c"
    assert string_problems.first_non_repeating("swiss") == "w"
    assert string_problems.first_non_repeating("programming") == "p"


def test_first_non_repeating_edge_cases():
    assert string_problems.first_non_repeating("aabb") is None
    assert string_problems.first_non_repeating("") is None
    assert string_problems.first_non_repeating("a") == "a"


# ---------------------------------------------------------
# 8. Main Function
# ---------------------------------------------------------

def test_main(capsys):
    string_problems.main()

    captured = capsys.readouterr()

    assert "Reverse:" in captured.out
    assert "Palindrome:" in captured.out
    assert "Palindrome (sentence):" in captured.out
    assert "Frequency:" in captured.out
    assert "Remove Duplicates:" in captured.out
    assert "Anagram:" in captured.out
    assert "Vowels:" in captured.out
    assert "First Non Repeating:" in captured.out


# ---------------------------------------------------------
# 9. Standalone Script Execution
# ---------------------------------------------------------

def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Reverse:" in result.stdout
    assert "Palindrome:" in result.stdout
    assert "Anagram:" in result.stdout
    assert "Vowels:" in result.stdout
