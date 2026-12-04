"""Measure the look of an image: a screenshot, a thumbnail, a UI, a render, a frame.

    python look.py IMAGE [IMAGE ...] [--colors 10]

Prints the palette (hex, share of pixels), how bright and saturated it is, how busy it is
(edge density), where the busy part sits (a 3x3 heat grid), and the outline colour guess
(the darkest common colour). Numbers to quote and match in a rebuild, not a judgement.
"""
import argparse
import colorsys

from PIL import Image, ImageFilter, ImageStat


def palette(img, n):
    # quantize fine, then merge near-duplicates; quantizing straight to n blends real colours into mud
    small = img.convert("RGB").resize((240, int(240 * img.height / img.width) or 1))
    q = small.quantize(colors=48, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    merged = []  # [count, (r, g, b)]
    for c, i in sorted(q.getcolors(), reverse=True):
        rgb = tuple(pal[i * 3: i * 3 + 3])
        for m in merged:
            if sum((x - y) ** 2 for x, y in zip(rgb, m[1])) < 30 ** 2:
                m[0] += c
                break
        else:
            merged.append([c, rgb])
    merged.sort(reverse=True)
    total = sum(c for c, _ in merged)
    out = []
    for c, (r, g, b) in merged[:n]:
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        out.append((f"#{r:02x}{g:02x}{b:02x}", round(100 * c / total, 1), round(l * 100), round(s * 100), round(h * 360)))
    return out


def grid_busy(edges):
    w, h = edges.size
    cells = []
    for gy in range(3):
        row = []
        for gx in range(3):
            box = (gx * w // 3, gy * h // 3, (gx + 1) * w // 3, (gy + 1) * h // 3)
            row.append(round(ImageStat.Stat(edges.crop(box)).mean[0], 1))
        cells.append(row)
    return cells


def main():
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("images", nargs="+")
    ap.add_argument("--colors", type=int, default=10)
    a = ap.parse_args()
    for path in a.images:
        img = Image.open(path)
        rgb = img.convert("RGB")
        hsv = rgb.convert("HSV")
        st = ImageStat.Stat(hsv)
        edges = rgb.convert("L").resize((480, max(1, int(480 * img.height / img.width)))).filter(ImageFilter.FIND_EDGES)
        pal = palette(img, a.colors)
        print(f"# {path}  {img.width}x{img.height}  aspect {img.width / img.height:.3f}")
        print(f"brightness {st.mean[2] / 2.55:.0f}%  saturation {st.mean[1] / 2.55:.0f}%  "
              f"contrast (lum stdev) {ImageStat.Stat(rgb.convert('L')).stddev[0]:.0f}  busy (edge mean) {ImageStat.Stat(edges).mean[0]:.1f}")
        print("busy grid (top row first):", grid_busy(edges))
        print("palette: hex  share%  light%  sat%  hue")
        for p in pal:
            print("  ", *p)
        dark = [p for p in pal if p[2] < 22 and p[1] > 1.5]
        if dark:
            print("likely outline/shadow colour:", dark[0][0])
        print()


if __name__ == "__main__":
    main()
