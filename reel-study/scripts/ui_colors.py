"""Pull the colours out of a UI screenshot or video frame.

  python -I ui_colors.py frame.png                 palette of the whole image
  python -I ui_colors.py frame.png --box x0 y0 x1 y1   palette of one panel
  python -I ui_colors.py frame.png --line x0 y0 x1 y1  colours along a line (gradients, strokes)

The palette groups near colours together and prints each with its share, hex and HSV,
so you can see at a glance which hue is the accent, how dark the body is and how
saturated the buttons are. The line mode is for gradients: run it top to bottom
through a header or button and read the start, middle and end stops.
"""
import argparse
import colorsys

from PIL import Image


def hsv(rgb):
    h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
    return f"H{round(h * 360):3d} S{round(s * 100):3d} V{round(v * 100):3d}"


def palette(img, count):
    small = img.copy()
    small.thumbnail((400, 400))
    quant = small.quantize(colors=count, method=Image.Quantize.MEDIANCUT)
    pal = quant.getpalette()
    total = small.width * small.height
    rows = []
    for n, index in sorted(quant.getcolors(), reverse=True):
        rgb = tuple(pal[index * 3:index * 3 + 3])
        rows.append((n / total, rgb))
    return rows


def line(img, x0, y0, x1, y1, steps):
    out = []
    for i in range(steps + 1):
        t = i / steps
        x, y = round(x0 + (x1 - x0) * t), round(y0 + (y1 - y0) * t)
        out.append(((x, y), img.getpixel((x, y))))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--box", nargs=4, type=int)
    ap.add_argument("--line", nargs=4, type=int)
    ap.add_argument("--colors", type=int, default=12)
    ap.add_argument("--steps", type=int, default=12)
    a = ap.parse_args()
    img = Image.open(a.image).convert("RGB")
    if a.box:
        img = img.crop(tuple(a.box))
    if a.line:
        for (x, y), rgb in line(img, *a.line, a.steps):
            print(f"({x:4d},{y:4d})  #{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}  rgb{rgb}  {hsv(rgb)}")
        return
    for share, rgb in palette(img, a.colors):
        print(f"{share * 100:5.1f}%  #{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}  rgb{rgb}  {hsv(rgb)}")


if __name__ == "__main__":
    main()
