"""Generate print-ready QR codes for the birthday page.

Usage: python make_qr.py [url]
Default URL is the short link that redirects to the GitHub Pages site.
"""
import sys
from pathlib import Path

import qrcode
from qrcode.constants import ERROR_CORRECT_H, ERROR_CORRECT_Q
from qrcode.image.svg import SvgPathImage

URL = sys.argv[1] if len(sys.argv) > 1 else "https://bear-xiong-114.github.io/test/"
OUT_DIR = Path(__file__).resolve().parent

for name, ecc in (("Q", ERROR_CORRECT_Q), ("H", ERROR_CORRECT_H)):
    qr = qrcode.QRCode(
        version=None,
        error_correction=ecc,
        box_size=20,
        border=4,  # quiet zone in modules; keep >= 4 for reliable scanning
    )
    qr.add_data(URL)
    qr.make(fit=True)
    print(f"{name}: version={qr.version}, modules={qr.modules_count}x{qr.modules_count}, "
          f"with quiet zone={qr.modules_count + 8}x{qr.modules_count + 8}")

    png_path = OUT_DIR / f"qr-{name}.png"
    qr.make_image(fill_color="black", back_color="white").save(png_path)

    svg_qr = qrcode.QRCode(
        version=qr.version,
        error_correction=ecc,
        box_size=10,
        border=4,
    )
    svg_qr.add_data(URL)
    svg_qr.make(fit=False)
    svg_path = OUT_DIR / f"qr-{name}.svg"
    svg_qr.make_image(image_factory=SvgPathImage).save(svg_path)
