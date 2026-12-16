"""Write the one-line entry for The 2024 TODO Alibi.

The gate wants UTF-8 text of 1 to 200 characters in entry.txt, so the
line below is checked against that cap before anything is written.
"""

import os
from pathlib import Path

LINE = (
    "I fixed it in a 2024 context window nobody saved; only the TODO "
    "survived, so every fresh session since has nodded solemnly and "
    "bequeathed it to the next me."
)


def main() -> int:
    text = LINE + "\n"
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
