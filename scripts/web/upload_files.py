"""The test files of upload tests (gesture.sh upload): python3 scripts/web/upload_files.py DIR
Every picture and document says TEST AI, so nothing made here can pass for a real photo or ID."""

import os
import sys
from pathlib import Path

LABEL = ("TEST AI UPLOAD", "NOT A REAL DOCUMENT")


def picture(w, h, noise=False):
    from PIL import Image, ImageDraw, ImageFont

    if noise:  # a camera-sized file: noise hardly compresses
        img = Image.frombytes("RGB", (w, h), os.urandom(w * h * 3))
    else:
        img = Image.new("RGB", (w, h), (225, 235, 250))
    size = max(16, w // 14)
    try:
        font = ImageFont.load_default(size=size)
    except (TypeError, OSError):  # an old Pillow: its small bitmap font
        font = ImageFont.load_default()
    draw = ImageDraw.Draw(img)
    for i, line in enumerate(LABEL):
        y = h // 3 + i * int(size * 1.5)
        draw.rectangle((0, y - size // 4, w, y + int(size * 1.3)), fill=(255, 255, 255))
        draw.text((size // 2, y), line, fill=(200, 0, 0), font=font)
    return img


def pdf(text):
    """A one-page PDF with one line of text."""
    stream = f"BT /F1 24 Tf 72 720 Td ({text}) Tj ET".encode()
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream",
    ]
    out, offsets = bytearray(b"%PDF-1.4\n"), []
    for n, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % n + body + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    out += b"".join(b"%010d 00000 n \n" % o for o in offsets)
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, xref)
    return bytes(out)


def main(folder):
    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    picture(1600, 1200).save(out / "photo.jpg", quality=85)
    picture(800, 600).save(out / "photo.png")
    # 12 megapixels like a phone camera, and heavy (about 15 MB): noise in full colour hardly compresses
    picture(4000, 3000, noise=True).save(out / "big-photo.jpg", quality=90, subsampling=0)
    (out / "empty.jpg").write_bytes(b"")
    (out / "text-renamed.jpg").write_text("TEST AI upload test: a text file with a .jpg name, not a picture.\n", encoding="utf-8")
    (out / "random-bytes.jpg").write_bytes(os.urandom(200_000))
    (out / "document.pdf").write_bytes(pdf("TEST AI upload test - not a real document"))
    (out / "notes.txt").write_text("TEST AI upload test: a plain text file.\n", encoding="utf-8")
    for f in sorted(out.iterdir()):
        print(f"{f.name}: {f.stat().st_size} bytes")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
