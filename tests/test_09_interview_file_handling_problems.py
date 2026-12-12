
"""Unit tests for Phase 15 file handling problem-solving examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "09_file_handling_problems.py"
)

SPEC = importlib.util.spec_from_file_location(
    "file_handling_problems", MODULE_PATH
)
assert SPEC is not None
assert SPEC.loader is not None
file_handling_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(file_handling_problems)


def test_write_file(tmp_path):
    file_path = tmp_path / "sample.txt"

    file_handling_problems.write_file(file_path)

    assert file_path.exists()
    assert file_path.read_text(encoding="utf-8") == "Python Interview"


def test_read_file(tmp_path):
    file_path = tmp_path / "input.txt"
    file_path.write_text("Hello Python", encoding="utf-8")

    assert file_handling_problems.read_file(file_path) == "Hello Python"


def test_count_words(tmp_path):
    file_path = tmp_path / "words.txt"
    file_path.write_text("Python is easy to learn", encoding="utf-8")

    assert file_handling_problems.count_words(file_path) == 5


def test_count_words_multiple_spaces(tmp_path):
    file_path = tmp_path / "spaces.txt"
    file_path.write_text("Python   is\n easy", encoding="utf-8")

    assert file_handling_problems.count_words(file_path) == 3


def test_count_words_empty_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    assert file_handling_problems.count_words(file_path) == 0


def test_write_file_overwrites_existing_content(tmp_path):
    file_path = tmp_path / "existing.txt"
    file_path.write_text("Old content", encoding="utf-8")

    file_handling_problems.write_file(file_path)

    assert file_path.read_text(encoding="utf-8") == "Python Interview"


def test_main(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    file_handling_problems.main()

    output = capsys.readouterr().out

    assert "Content:" in output
    assert "Python Interview" in output
    assert "Words:" in output
    assert (tmp_path / "sample.txt").exists()


def test_script_execution(tmp_path):
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Content:" in result.stdout
    assert "Python Interview" in result.stdout
    assert "Words:" in result.stdout
    assert (tmp_path / "sample.txt").exists()
