#!/usr/bin/env python3
"""Entry program for One-Star Review, Written by the Cat.

The house cat reviews its owner's work-from-home setup: one
star, for occupying the cat's own chair and sunbeam through
the 3 p.m. meeting. Roughly twenty words, one line, with the
grievance and the punchline both feline. The script checks
the shape and writes entry.txt to the output directory.
"""

import os
from pathlib import Path

REVIEW = (
    "One star: works from home all day, yet sits in my chair, on "
    "my sunbeam, and ignores my 3 p.m. meeting entirely."
)

MAX_WORDS = 24
MAX_CHARS = 280


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned.startswith("One star"):
        raise ValueError("a one-star review should say so up front")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the review spills onto a second line")
    words = cleaned.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"the review runs to {len(words)} words")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the review runs to {len(cleaned)} characters")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(REVIEW) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
