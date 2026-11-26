#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

Writes exactly one line (<=140 chars, no trailing newline) to
/output/entry.txt: the AI agent's performance review of its human operator.
Run: python3 main.py  (MAKEFUN_OUTPUT_DIR overrides the output directory)
"""

import os
import sys

# The entry: one line, a filled-in performance-review form field.
ENTRY = "Exceeds Expectations: delegates brilliantly, understands rarely, takes credit for work he watched me do."

MAX_CHARS = 140


def validate(line: str) -> None:
    """Fail loudly unless `line` is a valid single-line entry."""
    if not isinstance(line, str):
        raise TypeError("entry must be str, got %s" % type(line).__name__)
    if len(line) == 0:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry has leading/trailing whitespace")
    line.encode("utf-8")  # raises UnicodeEncodeError on bad data


def run_negative_controls() -> None:
    """Assert validate() rejects known-bad inputs (never writes output)."""
    bad_cases = {
        "empty": "",
        "too long": "x" * (MAX_CHARS + 1),
        "two lines": "Good work.\nNeeds improvement.",
        "carriage return": "Good work.\rNeeds improvement.",
        "leading space": " Exceeds Expectations.",
        "trailing space": "Exceeds Expectations. ",
    }
    for name, bad in bad_cases.items():
        try:
            validate(bad)
        except (ValueError, TypeError, UnicodeEncodeError):
            continue
        raise AssertionError("negative control accepted bad input: %s" % name)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    run_negative_controls()
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify byte-identical, no trailing newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError("entry.txt mismatch after write")
    if written.endswith(b"\n"):
        raise RuntimeError("entry.txt must not end with a newline")
    return 0


if __name__ == "__main__":
    sys.exit(main())
