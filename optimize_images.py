import os
from PIL import Image, ImageOps

SRC_DIR = os.path.join("img", "original")
OUT_DIR = "img"

# filename -> max width in px
SIZES = {
    "fondo.JPG": 1920,
    "alto.JPG": 1600,
    "alto2.JPG": 1600,
    "alto3.JPG": 1600,
    "alto4.JPG": 1600,
    "alto5.JPG": 1600,
}

QUALITY = 78

for fname, max_w in SIZES.items():
    src_path = os.path.join(SRC_DIR, fname)
    img = Image.open(src_path)
    img = ImageOps.exif_transpose(img)  # respect camera rotation
    if img.mode != "RGB":
        img = img.convert("RGB")

    w, h = img.size
    if w > max_w:
        new_h = int(h * (max_w / w))
        img = img.resize((max_w, new_h), Image.LANCZOS)

    out_name = os.path.splitext(fname)[0] + ".jpg"
    out_path = os.path.join(OUT_DIR, out_name)
    img.save(out_path, "JPEG", quality=QUALITY, optimize=True, progressive=True)

    # Also save a WebP version for modern browsers
    webp_path = os.path.join(OUT_DIR, os.path.splitext(fname)[0] + ".webp")
    img.save(webp_path, "WEBP", quality=QUALITY, method=6)

    size_kb = os.path.getsize(out_path) / 1024
    size_kb_webp = os.path.getsize(webp_path) / 1024
    print(f"{fname}: {img.size} -> {out_name} ({size_kb:.0f} KB) / webp ({size_kb_webp:.0f} KB)")

    # Small variant (800px wide) for srcset on mobile / thumbnails
    small_w = 800
    if img.size[0] > small_w:
        small_h = int(img.size[1] * (small_w / img.size[0]))
        small_img = img.resize((small_w, small_h), Image.LANCZOS)
    else:
        small_img = img

    base = os.path.splitext(fname)[0]
    small_jpg_path = os.path.join(OUT_DIR, f"{base}-800.jpg")
    small_webp_path = os.path.join(OUT_DIR, f"{base}-800.webp")
    small_img.save(small_jpg_path, "JPEG", quality=QUALITY, optimize=True, progressive=True)
    small_img.save(small_webp_path, "WEBP", quality=QUALITY, method=6)

    size_kb_s = os.path.getsize(small_jpg_path) / 1024
    size_kb_s_webp = os.path.getsize(small_webp_path) / 1024
    print(f"  -> {base}-800.jpg ({size_kb_s:.0f} KB) / {base}-800.webp ({size_kb_s_webp:.0f} KB)")
