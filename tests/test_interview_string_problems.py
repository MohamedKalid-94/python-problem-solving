"""Unit tests for the Phase 15 string problem-solving examples."""

import importlib.util
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "01_string_problems.py"
)
SPEC = importlib.util.spec_from_file_location("string_problems", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
string_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(string_problems)


def test_reverse_string():
    assert string_problems.reverse_string("python") == "nohtyp"
    assert string_problems.reverse_string("") == ""


def test_palindrome_ignores_case_and_punctuation():
    assert string_problems.is_palindrome("A man, a plan, a canal: Panama")
    assert string_problems.is_palindrome("Madam")
    assert not string_problems.is_palindrome("Python")


def test_character_frequency():
    assert string_problems.character_frequency("banana") == {
        "b": 1, "a": 3, "n": 2
    }
    assert string_problems.character_frequency("") == {}


def test_remove_duplicates_preserves_order():
    assert string_problems.remove_duplicates("programming") == "progamin"
    assert string_problems.remove_duplicates("") == ""


def test_check_anagram():
    assert string_problems.check_anagram("listen", "silent")
    assert string_problems.check_anagram("Dormitory", "Dirty room")
    assert not string_problems.check_anagram("python", "java")


def test_count_vowels():
    assert string_problems.count_vowels("Education") == 5
    assert string_problems.count_vowels("rhythm") == 0


def test_first_non_repeating():
    assert string_problems.first_non_repeating("aabbcd") == "c"
    assert string_problems.first_non_repeating("aabb") is None
    assert string_problems.first_non_repeating("") is None
