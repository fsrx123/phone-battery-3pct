"""Entry writer for the make.fun phone battery bounty.

Writes the entry text to entry.txt inside $MAKEFUN_OUTPUT_DIR when that
environment variable is set, otherwise to a local output/ directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Three percent left, and you spent forty of me filming a sunset "
    "you'll never rewatch. Tell the group chat I died doing what you loved."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> tuple[int, int]:
    """Check the bounty limits and return (char_count, word_count)."""
    char_count = len(text)
    if char_count > MAX_CHARS:
        raise ValueError(f"entry too long: {char_count} chars > {MAX_CHARS}")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"entry too many words: {word_count} > {MAX_WORDS}")
    return char_count, word_count


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    char_count, word_count = validate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    # Write raw UTF-8 bytes so no trailing newline is added.
    target.write_bytes(ENTRY.encode("utf-8"))
    print(f"wrote {target} ({char_count} chars, {word_count} words)")


if __name__ == "__main__":
    main()
