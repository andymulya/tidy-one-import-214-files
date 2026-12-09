"""Review Only the Import — one text for make.fun bounty u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

Standard library only. Fully deterministic: the same bytes on every run.
Commit voice, deadpan understatement against the 214-file scale, and a review request that admits nothing.
"""

import os
from pathlib import Path

LINE = 'refactor: tidy one import (214 files, +9,812/-9,811); please review only the import'
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"text is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("text must contain a non-whitespace character")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the text")


if __name__ == "__main__":
    main()
