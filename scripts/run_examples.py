"""
Run every example script under code/ and report the ones that fail.

- Works on a temporary COPY of the folder, so the files the examples create
  (logs, CSV, JSON, ...) never end up in your repository.
- Skips scripts that wait for keyboard input or that run forever on purpose.
- Exit code 1 if any script fails, so CI turns red.

Usage:  python scripts/run_examples.py [folder]
"""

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


def main():
    default_root = Path(__file__).resolve().parent.parent / "code"
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else default_root
    if not root.is_dir():
        print("Folder not found:", root)
        return 2

    with tempfile.TemporaryDirectory() as temp:
        copy = Path(temp) / root.name
        shutil.copytree(root, copy, ignore=shutil.ignore_patterns("__pycache__"))

        passed, skipped, failed = 0, 0, []
        for script in sorted(copy.rglob("*.py")):
            relative = script.relative_to(copy).as_posix()
            reason = skip_reason(script)
            if reason:
                skipped += 1
                continue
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
                failed.append((relative, f"timeout after {TIMEOUT_SECONDS}s"))
                continue
            if result.returncode == 0:
                passed += 1
            else:
                lines = result.stderr.strip().splitlines()
                failed.append((relative, lines[-1] if lines else "non-zero exit code"))

    print(f"passed: {passed}   skipped: {skipped}   failed: {len(failed)}")
    for relative, message in failed:
        print(f"  FAIL {relative}\n       {message}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())