#!/usr/bin/env python3
"""Minimal zero-dependency CLI to redact common PII patterns from text."""

import argparse
import re
import sys


PII_RULES: list[tuple[str, re.Pattern[str]]] = [
    (
        "[EMAIL]",
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    ),
    (
        "[IBAN]",
        re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){2,7}(?:\s?[A-Z0-9]{1,4})?\b"),
    ),
    (
        "[IPV4]",
        re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\b"),
    ),
    (
        "[PHONE]",
        re.compile(r"(?<!\w)(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?){2,4}\d{2,4}(?!\w)"),
    ),
]


def redact_pii(text: str) -> str:
    sanitized = text
    for placeholder, pattern in PII_RULES:
        sanitized = pattern.sub(placeholder, sanitized)
    return sanitized


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Redact emails, IBANs, IPv4 addresses, and phone numbers from text."
    )
    parser.add_argument("input_file", nargs="?", help="Path to text file (reads stdin if omitted)")
    parser.add_argument("-o", "--output", default="", help="Optional output file path")
    args = parser.parse_args()

    if args.input_file:
        with open(args.input_file, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    else:
        content = sys.stdin.read()

    cleaned = redact_pii(content)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(cleaned)
    else:
        print(cleaned, end="")


if __name__ == "__main__":
    main()
