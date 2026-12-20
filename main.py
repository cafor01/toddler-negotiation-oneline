"""Write a toddler's fixed bargain for one more story.

The hidden snail gives the parent a reason to accept the child's trade.
Plain words keep the toddler voice; the last word supplies the surprise.
Keep the text deterministic, with no setup or explanation in the output.
"""

import os
from pathlib import Path


LINE = "Daddy, read one more story and I'll tell you which shoe has the snail."


def validate(line: str) -> None:
    """Check the output limits before creating or overwriting its file."""
    assert 1 <= len(line) <= 120, "The entry must contain 1 to 120 characters."
    assert line.strip(), "The entry must not contain only whitespace."
    assert line.splitlines() == [line], "The entry must be exactly one line."
    assert line == line.strip(), "The entry must not have surrounding whitespace."


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
