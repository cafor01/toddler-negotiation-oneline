"""Write one fixed toddler negotiation to the harness output directory."""

import os
from pathlib import Path


LINE = 'Mommy, only my feet are sleepy, so tuck them in and read the rest of me a story.'


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
