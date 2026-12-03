"""Makes the site's paper grain, `src/grain.png`, from the app's texture.

The app's texture (`atelier-desktop/assets/textures/paper-grain.png`) is
black, drawn only through its transparency, stored as full colour: 410 KB.
The site shows it at 5 to 6 % opacity, where the colour channels carry
nothing, so this keeps one grey channel and the transparency (PNG colour
type 4) and halves its size, from 512 to 256 pixels (it tiles every 256
pixels on screen). The result looks the same and weighs about a sixth.

Run it again only when the app's texture changes. Only the Python
standard library is used.

Usage: python3 scripts/make-grain.py ../atelier-desktop/assets/textures/paper-grain.png
"""

from __future__ import annotations

import struct
import sys
import zlib
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent.parent / "src" / "grain.png"


def read_rgba(path: Path) -> tuple[int, int, list[bytearray]]:
    """Width, height and rows of an 8-bit RGBA PNG, its filters undone."""
    data = path.read_bytes()
    position, compressed = 8, b""
    width = height = 0
    while position < len(data):
        length, kind = struct.unpack(">I4s", data[position : position + 8])
        body = data[position + 8 : position + 8 + length]
        position += 12 + length
        if kind == b"IHDR":
            width, height, depth, colour_type = struct.unpack(">IIBB", body[:10])
            if (depth, colour_type) != (8, 6):
                sys.exit("error: expected an 8-bit RGBA PNG")
        elif kind == b"IDAT":
            compressed += body
    raw = zlib.decompress(compressed)
    pixel_size, stride = 4, width * 4
    rows, previous, offset = [], bytearray(stride), 0
    for _ in range(height):
        filter_type = raw[offset]
        row = bytearray(raw[offset + 1 : offset + 1 + stride])
        offset += 1 + stride
        for x in range(stride):
            left = row[x - pixel_size] if x >= pixel_size else 0
            up = previous[x]
            up_left = previous[x - pixel_size] if x >= pixel_size else 0
            if filter_type == 1:
                row[x] = (row[x] + left) & 0xFF
            elif filter_type == 2:
                row[x] = (row[x] + up) & 0xFF
            elif filter_type == 3:
                row[x] = (row[x] + (left + up) // 2) & 0xFF
            elif filter_type == 4:
                estimate = left + up - up_left
                distances = (abs(estimate - left), abs(estimate - up), abs(estimate - up_left))
                nearest = left if distances[0] <= distances[1] and distances[0] <= distances[2] else up if distances[1] <= distances[2] else up_left
                row[x] = (row[x] + nearest) & 0xFF
        rows.append(row)
        previous = row
    return width, height, rows


def chunk(kind: bytes, body: bytes) -> bytes:
    return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))


def main() -> None:
    width, height, rows = read_rgba(Path(sys.argv[1]))
    # Half size: each new pixel is the average of a 2 × 2 square.
    half_width, half_height = width // 2, height // 2
    lines = bytearray()
    for y in range(half_height):
        lines.append(0)  # no filter: noise doesn't predict
        for x in range(half_width):
            square = [rows[2 * y + dy][(2 * x + dx) * 4 :][:4] for dy in (0, 1) for dx in (0, 1)]
            grey = sum(pixel[0] for pixel in square) // 4
            alpha = sum(pixel[3] for pixel in square) // 4
            lines += bytes((grey, alpha))
    header = struct.pack(">IIBBBBB", half_width, half_height, 8, 4, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(bytes(lines), 9)) + chunk(b"IEND", b"")
    OUTPUT.write_bytes(png)
    print(f"wrote {OUTPUT.name}: {len(png)} bytes, {half_width} x {half_height}")


if __name__ == "__main__":
    main()
