#!/usr/bin/env python3
"""Hash Type Detector & MD5 Generator."""
import argparse
import hashlib
import re
import sys

PATTERNS = [
    (r"\$2[aby]\$\d{2}\$[./A-Za-z0-9]{53}", ["bcrypt"]),
    (r"[a-fA-F0-9]{32}", ["MD5", "NTLM"]),
    (r"[a-fA-F0-9]{40}", ["SHA-1"]),
    (r"[a-fA-F0-9]{64}", ["SHA-256"]),
    (r"[a-fA-F0-9]{128}", ["SHA-512"]),
]


def detect(value: str) -> list[str]:
    value = value.strip()
    if not value:
        raise ValueError("Empty input")
    for pattern, names in PATTERNS:
        if re.fullmatch(pattern, value):
            return names
    return []


def md5(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Hash detector & MD5 generator")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--detect", metavar="HASH", help="detect hash type")
    group.add_argument("--md5", metavar="TEXT", help="generate MD5 of text")
    args = parser.parse_args()

    try:
        if args.detect is not None:
            result = detect(args.detect)
            print("Possible types:", ", ".join(result) if result else "Unknown")
        else:
            print(md5(args.md5))
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
