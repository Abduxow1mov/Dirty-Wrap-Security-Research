#!/usr/bin/env python3
"""
Dirty Wrap source-review helper
--------------------------------
A NON-EXECUTING static inspection aid for reviewing a text copy of a
Dirty Wrap proof-of-concept.

This file is not the exploit. It does not create sockets, call libc, use
splice/vmsplice, modify files, execute a target, or attempt privilege
escalation. It only reads a source file as text and reports noteworthy
indicators for a human reviewer.

Usage:
    python3 dirtywrap.py /path/to/research-source.py

Use only on source files you are authorized to inspect.
"""

from pathlib import Path
import argparse
import re
import sys

# Patterns are indicators for manual review, not proof of exploitation.
INDICATORS = {
    "Kernel TLS configuration": [
        r"TCP_ULP",
        r"SOL_TLS",
        r"TLS_TX",
        r"setsockopt",
    ],
    "Page and pipe data movement": [
        r"splice\s*\(",
        r"vmsplice\s*\(",
        r"os\.pipe\s*\(",
        r"page.?cache",
    ],
    "Native interface / concurrency": [
        r"ctypes",
        r"CDLL",
        r"threading\.Thread",
        r"setswitchinterval",
    ],
    "Privilege or shell execution indicators": [
        r"/bin/su",
        r"/bin/sh",
        r"execve",
        r"setuid",
        r"os\.execl",
        r"PAYLOAD",
        r"shellcode",
    ],
}

def inspect_source(source: str) -> int:
    """Print matching source indicators. Never evaluates the supplied text."""
    total = 0

    for category, patterns in INDICATORS.items():
        matches = []
        for pattern in patterns:
            for match in re.finditer(pattern, source, flags=re.IGNORECASE):
                line_number = source.count("\n", 0, match.start()) + 1
                matches.append((line_number, pattern))

        if matches:
            print(f"\n[!] {category}")
            for line_number, pattern in sorted(set(matches)):
                print(f"    line {line_number}: matched {pattern}")
                total += 1

    print("\n" + "=" * 58)
    print(f"Review indicators found: {total}")
    print("This is static text matching, not a vulnerability verdict.")
    print("No source code was imported or executed.")
    return total


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Safely inspect a Python source file as plain text."
    )
    parser.add_argument("source", help="Path to the source file to inspect")
    args = parser.parse_args()

    path = Path(args.source)
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    try:
        source = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        print(f"Error: cannot read file: {exc}", file=sys.stderr)
        return 2

    print(f"Static review target: {path}")
    print("Mode: read-only text inspection; no execution")
    inspect_source(source)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
