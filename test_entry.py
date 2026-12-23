#!/usr/bin/env python3
"""Gate tests for the one-line pitch entry.

Runs main.py into a temp output dir and checks the produced line
against the competition gate: one line, under 140 characters.
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def produce_line():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py")],
            check=True, env=env, capture_output=True, text=True)
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            return f.read()


def check_gate(line):
    text = line.strip()
    assert text, "entry line is empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) < 140, f"entry is {len(text)} chars, gate is under 140"
    assert text == line.rstrip("\n"), "no stray surrounding whitespace"
    return text


def main():
    first = check_gate(produce_line())
    second = check_gate(produce_line())
    assert first == second, "entry must be deterministic across runs"
    print(f"OK pitch gate: {len(first)} chars, single line, deterministic")
    print(first)


if __name__ == "__main__":
    main()
