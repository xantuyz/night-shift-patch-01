"""Night Shift Operator mission patch entrypoint (stdlib only).

Copies the pre-rendered entry.png shipped beside this file into the output
directory and verifies the copy by SHA-256. Output directory resolution:
argv[1] if given, else $MAKEFUN_OUTPUT_DIR, else /output.
"""
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED = (1024, 1024)


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_png(path):
    """Self-check: real PNG, exactly 1024x1024, within the 1 MiB gate."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {len(data)} bytes")
    if not data.startswith(PNG_MAGIC) or data[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG with an IHDR header")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED:
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")
    return len(data)


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    check_png(source)
    if len(sys.argv) > 1 and sys.argv[1]:
        out_dir = Path(sys.argv[1])
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    else:
        out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    if digest(source) != digest(target):
        raise SystemExit("copy verification failed: sha256 mismatch")
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
