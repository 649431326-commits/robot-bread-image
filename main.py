#!/usr/bin/env python3
"""Write the entry picture to the make.fun output directory.

The picture itself lives next to this script as ``image.png``
(1024x1024 PNG). This program copies it, byte for byte, to
``$MAKEFUN_OUTPUT_DIR/entry.png`` -- or ``/output/entry.png``
when the environment variable is not set -- creating the
output directory if it does not exist yet.

Standard library only; no network, no third-party packages.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "image.png"
    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1

    # Sanity-check the picture before handing it over: it must be a
    # whole PNG (signature present) and fit the 1 MiB gate.
    data_head = source.read_bytes()[:8]
    if data_head != b"\x89PNG\r\n\x1a\n":
        print(f"source is not a PNG: {source}", file=sys.stderr)
        return 1
    if source.stat().st_size > 1024 * 1024:
        print(f"source exceeds 1 MiB: {source}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
