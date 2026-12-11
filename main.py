#!/usr/bin/env python3
"""Write one short text for make.fun's funniest-error-message bounty.

The destination is MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output.
"""

import os
import sys
from pathlib import Path

TEXT = "ERR_SHOWER_429: The hot water ran out; the shampoo is in my eyes and the bottle is empty."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "text must be between 1 and 280 characters"
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    target = Path(output_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
