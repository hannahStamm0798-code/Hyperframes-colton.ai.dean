"""Export carousel PNGs (rendered at 2x) as Instagram-safe JPEGs: exactly 1080x1350, RGB/sRGB, standard
4:2:0 baseline JPEG at quality 95, downscaled with Lanczos for crisp text.
python3 export_slides.py <carousel dir> <out dir>
"""
import os, sys
from PIL import Image, ImageFilter

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for i in range(1, 8):
    im = Image.open(os.path.join(src, "out", f"slide-{i}.png")).convert("RGB")
    im = im.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1, percent=40, threshold=2))
    im.save(os.path.join(out, f"slide-{i}.jpg"), "JPEG", quality=95, subsampling=2, optimize=True, progressive=False)
print("exported", src)
