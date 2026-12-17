#!/usr/bin/env python3
"""Friendly robot baker entry: ships the generated 1024x1024 picture.

The artwork lives beside this program as entry.png (JPEG bytes, which
the gate accepts). This program copies it to the output directory and
pins its sha256 so a swapped or truncated file fails loudly instead
of silently entering the wrong picture.
"""

import hashlib
import os
import shutil

EXPECTED_SHA256 = "f7c10382e8456131784347710ecd450098acb4a96b80d8c773f0450d577d6c51"
EXPECTED_BYTES = 219597


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # One proud robot, one lopsided loaf: copy the reviewed bytes verbatim.
    shutil.copyfile(source, os.path.join(output_dir, "entry.png"))


if __name__ == "__main__":
    main()
