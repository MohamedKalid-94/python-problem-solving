"""
Run every example script under code/ and report the ones that fail.

- Works on a temporary COPY of the folder, so the files the examples create
  (logs, CSV, JSON, ...) never end up in your repository.
- Skips scripts that wait for keyboard input or that run forever on purpose.
- Prints the end of the traceback for every failure.
- On GitHub Actions it also writes "::error" annotations, so each failing file
  shows up on the run summary page.
- Exit code 1 if any script fails, so CI turns red.

Usage:  python scripts/run_examples.py [folder]
"""

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TIMEOUT_SECONDS = 20
RUNS_FOREVER = {"01_basic_infinite_loop.py"}           # infinite on purpose


def skip_reason(path):
    if path.name in RUNS_FOREVER:
        return "runs forever on purpose"
    if "input(" in path.read_text(encoding="utf-8", errors="ignore"):
        return "needs keyboard input"
    return None


def run_script(script):
    """Return None if the script passes, otherwise a short error text."""
    try:
        result = subprocess.run(
            [sys.executable, script.name],
            cwd=script.parent,
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        return f"timeout after {TIMEOUT_SECONDS} seconds"
    if result.returncode == 0:
        return None
    lines = result.stderr.strip().splitlines()
    return "\n".join(lines[-6:]) if lines else "non-zero exit code"


def main():
    repo_root = Path(__file__).resolve().parent.parent
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else repo_root / "code"
    if not root.is_dir():
        print("Folder not found:", root)
        return 2

    on_github = os.environ.get("GITHUB_ACTIONS") == "true"
    passed, skipped, failed = 0, 0, []

    with tempfile.TemporaryDirectory() as temp:
        copy = Path(temp) / root.name
        shutil.copytree(root, copy, ignore=shutil.ignore_patterns("__pycache__"))

        for script in sorted(copy.rglob("*.py")):
            relative = script.relative_to(copy).as_posix()
            if skip_reason(script):
                skipped += 1
                continue
            error = run_script(script)
            if error is None:
                passed += 1
            else:
                failed.append((relative, error))

    print(f"passed: {passed}   skipped: {skipped}   failed: {len(failed)}")
    for relative, error in failed:
        print(f"\nFAIL {relative}")
        print("    " + error.replace("\n", "\n    "))
        if on_github:
            location = f"{root.relative_to(repo_root).as_posix()}/{relative}"
            last_line = error.splitlines()[-1]
            print(f"::error file={location}::{last_line}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())