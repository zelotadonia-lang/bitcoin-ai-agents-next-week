"""One-line prediction for the make.fun bounty.

The program holds a single sentence about Bitcoin and AI agents next
week, then writes it to /output/entry.txt exactly as stored, with no
trailing newline, so the file on disk matches the line byte for byte.
"""

import os
from pathlib import Path

# The prediction itself, kept as one plain string.
LINE = (
    "Ten thousand agents read the same tweet, all panic in "
    "alphabetical order, and Bitcoin drops $3,000 in an hour."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Byte-for-byte write: no newline is appended and the encoding
    # stays UTF-8, so the stored file is exactly the line above.
    (out_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
