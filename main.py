"""Write one fixed toddler negotiation to the harness output directory."""

import os
from pathlib import Path


LINE = 'Mommy, one more story and you can have my cracker, even the wet half.'


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
