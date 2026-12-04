#!/usr/bin/env python3
"""Deliver the finished front page for news-image-20261204.

The artwork itself is produced ahead of time by draw.py and committed
next to this file as entry.png.  All this entrypoint does at grade time
is place a byte-for-byte copy of that PNG into the output directory and
report what it wrote, so the result is identical on every run.

Only the Python standard library is used, and nothing is imported from
this repository.  That matters because the grader starts the script
with `python3 -P -s`: -P removes the script's own directory from
sys.path, so a local import would fail.  Locating entry.png through
__file__ instead of sys.path sidesteps the problem entirely.
"""

import hashlib
import os
import sys
from pathlib import Path

PAGE_NAME = "entry.png"
ENV_OUTPUT_DIR = "MAKEFUN_OUTPUT_DIR"
SYSTEM_OUTPUT_DIR = Path("/output")


def source_page() -> Path:
    """Path of the committed front page, resolved from this file."""
    return Path(__file__).resolve().parent / PAGE_NAME


def output_directory() -> Path:
    """Where the copy belongs, in priority order.

    An explicit MAKEFUN_OUTPUT_DIR wins.  Otherwise prefer the system
    output directory when it is already there, and fall back to a local
    ./output folder for plain developer runs.
    """
    override = os.environ.get(ENV_OUTPUT_DIR)
    if override:
        return Path(override)
    if SYSTEM_OUTPUT_DIR.is_dir():
        return SYSTEM_OUTPUT_DIR
    return Path("output")


def deliver() -> int:
    """Copy the page into the output directory and print its receipt."""
    src = source_page()
    payload = src.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()

    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    dst = target_dir / PAGE_NAME
    dst.write_bytes(payload)

    # Read the copy back: the run only counts if the bytes on disk in
    # the output directory hash to exactly the committed page.
    written = dst.read_bytes()
    if hashlib.sha256(written).hexdigest() != digest:
        raise SystemExit(f"copy verification failed for {dst}")

    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
