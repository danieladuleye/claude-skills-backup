# Platypus v3 - built from PLATYPUS_DESIGN.md on the measured pack TURTLE (Animalturtle1_parts.json). Own design.
# Pack frame: local Y up, -Z forward, X sideways (left = -X). Ground Y = G.
import bpy, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())

G = -1.16
FUR = "#7c4f33"; BELLY = "#caa27c"; TAIL = "#6b4430"; BILL = "#3b4047"; BILLRIM = "#4a5058"; LOWER = "#2c3035"
MOUTH = "#1d1f22"; FEET = "#3b4047"; EYEW = "#ffffff"; PUPIL = "#1c1613"


def sym(pts):
    return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]


def cbox(p, x0, x1, y0, y1, z0, z1, col, c=0.08, mirror=False):
    pts = []
    for x in (x0, x1):
        for y in (y0, y1):
            for z in (z0, z1):
                sx = c if x == x0 else -c; sy = c if y == y0 else -c; sz = c if z == z0 else -c
                pts += [(x + sx, y, z + sz), (x, y + sy, z + sz), (x + sx, y + sy, z)]
    p.hull(pts, col, mirror)


def build(coll, matrix, name):
    p = Pet()
    # ---------- head: turtle-style chamfered box, overlaps the body front = one mass
    hz0 = -1.72
    cbox(p, -0.74, 0.74, -0.38, 0.88, hz0, -0.62, FUR, c=0.12)
    # ---------- eyes: high on the head front, inner side taller, pupil inset with an even border
    for s in (1, -1):
        p.hull([(s * x, y, z) for x, y in [(0.12, 0.40), (0.40, 0.42), (0.40, 0.72), (0.12, 0.76)] for z in (hz0 + 0.01, hz0 - 0.035)], EYEW)
        p.hull([(s * x, y, z) for x, y in [(0.17, 0.46), (0.35, 0.47), (0.35, 0.67), (0.17, 0.70)] for z in (hz0, hz0 - 0.055)], PUPIL)
    # ---------- bill: shield rim where the bill meets the face, then the wide flat upper bill (spatula, front corners cut)
    p.hull(sym([(0.7, -0.1, hz0 + 0.02), (0.7, 0.3, hz0 + 0.02), (0.66, -0.06, hz0 - 0.12), (0.66, 0.26, hz0 - 0.12)]), BILLRIM)
    p.hull(sym([(0.62, 0.03, hz0 - 0.1), (0.62, 0.26, hz0 - 0.1), (0.62, 0.03, -2.4), (0.6, 0.22, -2.4),
                (0.42, 0.03, -2.68), (0.4, 0.2, -2.66), (0.2, 0.03, -2.74), (0.2, 0.19, -2.72)]), BILL)
    for s in (1, -1):                                                                  # nostril slots on top near the tip
        p.box((s * 0.12, s * 0.22), (0.19, 0.22), (-2.56, -2.44), MOUTH)
    # dark mouth recessed between the halves - shows on the front AND the sides
    p.hull(sym([(0.54, -0.12, hz0 - 0.1), (0.54, 0.05, hz0 - 0.1), (0.5, -0.12, -2.42), (0.5, 0.05, -2.42), (0.2, -0.12, -2.6), (0.2, 0.05, -2.6)]), MOUTH)
    # lower bill: narrower, darker, tapers to the chin
    p.hull(sym([(0.52, -0.3, hz0 - 0.1), (0.52, -0.1, hz0 - 0.1), (0.46, -0.28, -2.3), (0.46, -0.1, -2.36),
                (0.18, -0.24, -2.54), (0.18, -0.1, -2.58)]), LOWER)
    # ---------- body: low wide chamfered barrel, tan belly by knife cut
    prof = [(0.42, -1.15), (0.52, -0.7), (0.52, 0.9), (0.36, 1.25), (-0.5, 1.3), (-0.78, 1.0), (-0.82, -0.85), (-0.6, -1.2), (0.1, -1.32)]
    p.prism_x(prof, -0.96, 0.96, FUR)
    seed = [f for f in p.bm.faces if abs(f.calc_center_median().x - 0.96) < 1e-3]
    p.knife(seed, [((0, -0.62, 0), (0, 1, 0))], lambda c: BELLY if c.y < -0.62 else FUR)
    # ---------- legs: short columns splayed outward (feet wider than hips)
    for z0, z1 in ((-0.95, -0.42), (0.65, 1.18)):
        p.hull([(x, y, z) for x, y in [(0.62, -0.35), (1.06, -0.35), (0.78, G + 0.12), (1.24, G + 0.12)] for z in (z0, z1)], FUR, mirror=True)
        # webbed feet: charcoal palm + 3 split toes pointing forward
        p.box((0.72, 1.32), (G, G + 0.13), (z0 - 0.05, z1 + 0.04), FEET, mirror=True)
        for tx in (0.74, 0.94, 1.14):
            p.box((tx, tx + 0.16), (G, G + 0.1), (z0 - 0.3, z0 - 0.04), FEET, mirror=True)
    # ---------- tail: flat paddle beaver tail rooted inside the rump, widens then chamfered tip, just above the ground
    p.hull(sym([(0.5, -0.62, 1.0), (0.5, -0.12, 1.0), (0.62, -0.72, 1.7), (0.62, -0.38, 1.7)]), TAIL)
    p.hull(sym([(0.62, -0.72, 1.7), (0.62, -0.38, 1.7), (0.68, -0.82, 2.45), (0.68, -0.56, 2.45),
                (0.45, -0.84, 2.85), (0.45, -0.6, 2.85), (0.2, -0.85, 2.95), (0.2, -0.62, 2.95)]), TAIL)
    return p.build(name, coll, matrix)


def pack_tone(ob):
    at = ob.data.attributes["partcol"]
    for poly in ob.data.polygons:
        n = poly.normal
        k = 1.0 + 0.08 * max(0.0, n.y) - 0.10 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.04 * abs(n.x)
        c = at.data[poly.index].color
        at.data[poly.index].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)


def paint(ob, name):
    pack_tone(ob)
    return uv_and_paint(ob, name, size=512, painted="flat", rim=True)


BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.3, 0.6), (0, -0.3, -0.9), "root"),
    "head": ((0, -0.1, -1.0), (0, 0.8, -1.0), "body"),
    "jaw": ((0, -0.15, -1.8), (0, -0.15, -2.55), "head"),
    "tail_1": ((0, -0.4, 1.0), (0, -0.55, 1.7), "body"),
    "tail_2": ((0, -0.55, 1.7), (0, -0.72, 2.95), "tail_1"),
    "fleg_L": ((-0.84, -0.35, -0.68), (-0.84, G, -0.68), "body"),
    "fleg_R": ((0.84, -0.35, -0.68), (0.84, G, -0.68), "body"),
    "bleg_L": ((-0.84, -0.35, 0.92), (-0.84, G, 0.92), "body"),
    "bleg_R": ((0.84, -0.35, 0.92), (0.84, G, 0.92), "body"),
}
CUTS = {"fleg": -0.72, "bleg": -0.72}


def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]
    side = "L" if c[0] < 0 else "R"
    if abs(c[0]) > 0.55 and mx[1] < -0.3 and mn[1] < G + 0.2 and (mx[2] - mn[2]) < 1.0:   # legs, palms, toes
        return ("fleg_" if c[2] < 0 else "bleg_") + side
    if c[2] > 1.65: return "tail_2"
    if c[2] > 0.95 and mx[1] < 0.0: return "tail_1"
    if c[2] < -1.75 and mx[1] < -0.04: return "jaw"                                   # lower bill
    if c[2] < -0.9 and mx[1] > -0.05 and (mx[0] - mn[0]) < 2.0 and mn[1] > -0.45: return "head"
    return "body"
