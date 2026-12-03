#!/usr/bin/env python3
"""news-image-20261203: write the day's front-page image to /output/entry.png.

The image is bundled in this repository (entry.png, a newspaper front page
summing up Thursday 3 December 2026). This program just copies it to the
output directory and checks its checksum and size first, so both runs write
exactly the same bytes. No network, standard library only.
"""

import hashlib
import os
import sys

EXPECTED_SHA256 = "663b31450ab7afbd8a0bed03c3cf4644197cfd44c9fc09a8f017ab800c6f95b4"
MAX_BYTES = 1048576


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("checksum mismatch: got %s" % digest, file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("image over 1 MiB: %d bytes" % len(data), file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n" or len(data) < 24:
        print("not a PNG file", file=sys.stderr)
        return 1
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        print("bad size: %dx%d, want 1024x1024" % (width, height),
              file=sys.stderr)
        return 1

    with open(dst, "wb") as f:
        f.write(data)
    os.chmod(dst, 0o644)
    print("verified: %d bytes sha256=%s" % (len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
