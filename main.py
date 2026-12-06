#!/usr/bin/env python3
"""news-image-20261205 entrypoint (v2).

Copies the pre-rendered front page (entry.png, in this directory) to
/output/entry.png after a full PNG validation — signature, IHDR size,
chunk walk to IEND with per-chunk CRC checks, no trailing bytes.
Standard library only, no network, no clock, no input — two runs
write byte-identical files.
"""
import os
import struct
import sys
import zlib

MAX_BYTES = 1 << 20          # 1 MiB, the bounty limit
MAX_DIM = 1024               # 1024 x 1024, the bounty limit
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def validate_png(data):
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if data[:8] != PNG_SIGNATURE:
        fail("entry.png is not a PNG (bad signature)")
    pos = 8
    saw_ihdr = False
    saw_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            fail("truncated PNG chunk header")
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            fail(f"truncated {ctype!r} chunk")
        (crc_expected,) = struct.unpack(">I", data[end - 4:end])
        crc_actual = zlib.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if crc_actual != crc_expected:
            fail(f"{ctype!r} chunk has a bad CRC")
        if ctype == b"IHDR":
            if length != 13:
                fail("IHDR chunk has wrong length")
            w, h = struct.unpack(">II", data[pos + 8:pos + 16])
            if w > MAX_DIM or h > MAX_DIM:
                fail(f"image is {w}x{h}, over the 1024x1024 limit")
            saw_ihdr = True
        if ctype == b"IEND":
            if length != 0:
                fail("IEND chunk must be empty")
            if end != len(data):
                fail("trailing bytes after IEND")
            saw_iend = True
            break
        pos = end
    if not saw_ihdr:
        fail("no IHDR chunk")
    if not saw_iend:
        fail("no IEND chunk")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    try:
        with open(src, "rb") as f:
            data = f.read()
    except OSError as exc:
        fail(f"cannot read entry.png: {exc}")
    validate_png(data)
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "entry.png")
    with open(out, "wb") as f:
        f.write(data)
    print(f"wrote {out} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
