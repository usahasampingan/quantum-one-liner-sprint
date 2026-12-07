#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes one original quantum-themed one-liner to /output/entry.txt,
after checking it against the competition gate first.
"""

import hashlib
import os
import sys

LINE = "My quantum computer begged me to stop asking how it feels, because every time I check, it has to collapse from fine-and-not-fine into just one answer."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def check_gate(text):
    """Return a list of gate failures; empty means the line passes."""
    failures = []
    if not text:
        failures.append("empty text")
    if not text.strip():
        failures.append("only whitespace")
    if len(text) > MAX_CHARS:
        failures.append(f"{len(text)} chars exceeds {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def write_entry(text, path):
    """Write the line to path with mode 0644, creating parents as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def verify_written(text, path):
    """Read the file back and confirm it holds exactly the validated line."""
    with open(path, "r", encoding="utf-8") as handle:
        stored = handle.read()
    if stored != text:
        return f"read-back mismatch: {len(stored)} chars on disk vs {len(text)}"
    failures = check_gate(stored)
    if failures:
        return "stored text fails gate: " + "; ".join(failures)
    return ""


def main():
    failures = check_gate(LINE)
    if failures:
        print("gate failed: " + "; ".join(failures), file=sys.stderr)
        return 1
    write_entry(LINE, OUTPUT_PATH)
    problem = verify_written(LINE, OUTPUT_PATH)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
