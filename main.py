"""news-image-20261121 entry: write the day's news poster to the output dir.

The image (entry.png, beside this file) sums up the world news of
21 November 2026. This program uses only the Python standard library,
touches no network, and copies the image byte for byte, so two runs
always produce identical bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def main() -> int:
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB gate limit", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as fh:
        magic = fh.read(8)
    if not (magic.startswith(b"\x89PNG\r\n\x1a\n") or magic.startswith(b"\xff\xd8\xff")):
        print("entry.png is neither a PNG nor a JPEG", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst, length=64 * 1024)
    if os.path.getsize(dest) != size:
        print("copied entry.png does not match the source size", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
