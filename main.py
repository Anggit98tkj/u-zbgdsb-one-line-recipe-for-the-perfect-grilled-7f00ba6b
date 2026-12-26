#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os
import tempfile

ENTRY = (
    "Spread mayo thinly on outsides of two thick sourdough slices, fill "
    "with 40g grated sharp cheddar and 30g Gruyère, cook low 3 minutes "
    "a side, lidded for the first side, then rest on a rack 1 minute."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} characters, limit is {MAX_CHARS}")

    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp_file:
            tmp_file.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
