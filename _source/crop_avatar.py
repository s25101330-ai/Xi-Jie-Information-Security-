"""Make a square, web-sized profile picture from a person's photo.

Usage:  python crop_avatar.py photo.jpg assets/profile.jpg [cx cy size]

cx, cy = centre of the crop in ORIGINAL pixels (after EXIF rotation), size = side of the square.
Without them, a centred square of 92% of the short side is used (works for most portrait selfies).
Look at the result and re-run with cx/cy/size if the head or chin is cut off: leave room above the hair
and include the chin and a bit of shoulder.
"""
import sys
from PIL import Image, ImageOps


def main():
    if len(sys.argv) not in (3, 6):
        sys.exit(__doc__)
    im = ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGB")
    W, H = im.size
    if len(sys.argv) == 6:
        cx, cy, s = (int(v) for v in sys.argv[3:6])
    else:
        s = int(min(W, H) * 0.92)
        cx, cy = W // 2, int(H * 0.5)
    s = min(s, W, H)
    x0 = max(0, min(W - s, cx - s // 2))
    y0 = max(0, min(H - s, cy - s // 2))
    im.crop((x0, y0, x0 + s, y0 + s)).resize((480, 480), Image.LANCZOS).save(sys.argv[2], quality=88)
    print(f"original {W}x{H}; crop ({x0},{y0}) size {s} -> {sys.argv[2]}")


if __name__ == "__main__":
    main()
