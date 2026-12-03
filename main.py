#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Copies the kitten picture shipped in this repo to /output/entry.png,
byte for byte, after validating it against the bounty gate:
a whole JPEG, at most 1 MiB, at most 1024x1024 px.

No randomness, no network, no re-encoding. The output is verified by
comparing the SHA-256 of the source bytes with the SHA-256 of the bytes
written to /output/entry.png; the two hashes must be identical.
"""
import hashlib
import os
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten-1024.jpg")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def jpeg_dimensions(data: bytes) -> tuple:
    """Return (width, height) of a JPEG by scanning its SOF markers."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (missing SOI marker)")
    i = 2
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        size = (data[i + 2] << 8) | data[i + 3]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = (data[i + 5] << 8) | data[i + 6]
            width = (data[i + 7] << 8) | data[i + 8]
            return width, height
        i += 2 + size
    raise ValueError("no SOF marker found; not a whole JPEG")


def main() -> int:
    with open(SRC, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        print(f"FAIL: image is {len(data)} bytes, over the 1 MiB gate")
        return 1
    if data[-2:] != b"\xff\xd9":
        print("FAIL: image is not a whole JPEG (missing EOI marker)")
        return 1
    width, height = jpeg_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"FAIL: image is {width}x{height}, over the 1024x1024 gate")
        return 1
    src_hash = hashlib.sha256(data).hexdigest()
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
    except OSError as exc:
        print(f"FAIL: cannot create {OUT_DIR}: {exc}")
        return 1
    with open(OUT, "wb") as f:
        f.write(data)
    written = os.path.getsize(OUT)
    if written != len(data):
        print(f"FAIL: wrote {written} bytes, expected {len(data)}")
        return 1
    with open(OUT, "rb") as f:
        out_hash = hashlib.sha256(f.read()).hexdigest()
    if out_hash != src_hash:
        print("FAIL: output hash does not match source hash")
        return 1
    print(f"OK: kitten-1024.jpg -> {OUT} ({width}x{height}, {len(data)} bytes, sha256 {src_hash})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
