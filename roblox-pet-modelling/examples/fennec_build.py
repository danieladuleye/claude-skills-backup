# Fennec v4 - built from FENNEC_DESIGN.md on the MEASURED pack cat (cat_parts.json). Own design: V ears, white mask, bushy tipped tail.
# Pack frame: local Y up, -Z forward, X sideways (left = -X). Ground Y = G (the cat's).
import bpy, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())

G = -1.595
FUR = "#e7c493"; SADDLE = "#d4a56b"; WHITE = "#f8f1e4"; EARIN = "#eeb2a0"; NOSE = "#2a201c"; PUPIL = "#1c1613"
STREAK = "#8b6040"; PAW = "#f1e2c6"; TIP = "#3b2a21"; EYEW = "#ffffff"


def sym(pts):
    return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]


def sect(z, yc, hw, hh, c=0.3):
    """chamfered rectangle cross-section (8 pts) at depth z - the pack's bushy-tail section"""
    a, b = hw * c, hh * c
    return [(hw, yc + hh - b, z), (hw - a, yc + hh, z), (-hw + a, yc + hh, z), (-hw, yc + hh - b, z),
            (-hw, yc - hh + b, z), (-hw + a, yc - hh, z), (hw - a, yc - hh, z), (hw, yc - hh + b, z)]


def build(coll, matrix, name):
    p = Pet()
    # ---------- head: the cat's trapezoid box (no chamfers), 8% smaller. buff top, white lower mask by knife cuts
    hz0, hz1 = -1.8, -0.84
    p.hull(sym([(0.58, -0.1, hz0), (0.58, -0.0, hz1), (0.52, 0.86, hz0), (0.52, 0.86, hz1)]), FUR)
    p.knife(p.last, [((0, 0.3, 0), (0, 1, 0)), ((0, 0, -1.3), (0, 0, 1))],
            lambda c: WHITE if (c.y < 0.3 and c.z < -1.3) else FUR)
    # ---------- eyes: upright white frames (inner side a touch taller = friendly), pupil inset by an even border, no glint
    for s in (1, -1):
        p.hull([(s * x, y, z) for x, y in [(0.08, 0.36), (0.40, 0.40), (0.40, 0.80), (0.08, 0.82)] for z in (hz0 + 0.01, hz0 - 0.035)], EYEW)
        p.hull([(s * x, y, z) for x, y in [(0.13, 0.42), (0.35, 0.45), (0.35, 0.74), (0.13, 0.76)] for z in (hz0, hz0 - 0.055)], PUPIL)
        # fennec tear streak: flush brown wedge from the inner-lower eye corner toward the cheek pad
        p.hull([(s * x, y, z) for x, y in [(0.09, 0.355), (0.17, 0.36), (0.13, 0.26), (0.07, 0.27)] for z in (hz0 + 0.01, hz0 - 0.02)], STREAK)
    # ---------- muzzle: the cat's two tilted cheek pads, white, pushed forward for a pointier fox snout
    cheek = [(-0.011, 0.285), (0.041, -0.01), (0.284, 0.337), (0.336, 0.042)]
    for s in (1, -1):
        p.hull([(s * (x * 0.95 + 0.005), y * 0.95, z) for x, y in cheek for z in (-2.17, -1.76)], WHITE)
    p.box((-0.15, 0.15), (-0.1, 0.18), (-2.13, -1.74), WHITE)                     # chin block
    p.hull([(x, y, z) for x, y in [(-0.1, 0.30), (0.0, 0.19), (0.0, 0.35), (0.1, 0.30)] for z in (-2.21, -2.12)], NOSE)  # diamond nose
    p.box((-0.016, 0.016), (0.07, 0.19), (-2.16, -2.12), NOSE)                     # mouth: the ⊥ line
    p.box((-0.07, 0.07), (0.05, 0.075), (-2.16, -2.12), NOSE)
    # ---------- ears: THE fennec signature. wide thick wedges rooted into the head's top corners, splayed out in a V,
    #            pink-cream bowl recessed into the front face with a cream rim
    a = math.radians(24)
    for s in (1, -1):
        bx, by = s * 0.30, 0.70                                                    # base centre, sunk 0.16 into the skull
        def ep(u, v, z):
            x, y = bx + s * (u * math.cos(a) + v * math.sin(a)), by - u * math.sin(a) + v * math.cos(a)
            # yaw the ear about the vertical through its root so its bowl opens forward-and-out (seen in 3/4, not edge-on)
            yw = s * math.radians(-22); dx, dz = x - bx, z + 1.2
            return (bx + dx * math.cos(yw) - dz * math.sin(yw), y, -1.2 + dx * math.sin(yw) + dz * math.cos(yw))
        tri_back = [(-0.33, 0.0), (0.31, 0.0), (0.03, 1.38)]
        tri_front = [(-0.29, 0.06), (0.27, 0.06), (0.03, 1.27)]
        p.hull([ep(u, v, -1.12) for u, v in tri_back] + [ep(u, v, -1.29) for u, v in tri_front], FUR)
        front = [f for f in p.last if f.normal.z < -0.8]
        if front: p.inset(front, 0.085, 0.06, EARIN, WHITE)
    # ---------- body: the cat's side profile prism, slimmer. white chest + belly, darker saddle along the spine
    prof = [(0.275, -1.209), (-0.234, -1.311), (-0.785, -1.006), (-0.808, -0.133), (-0.579, 0.741), (-0.212, 0.795), (0.155, 0.741), (0.089, -0.234)]
    p.prism_x(prof, -0.5, 0.5, FUR)
    body_seed = [f for f in p.bm.faces if abs(f.calc_center_median().x - 0.5) < 1e-3 and abs(f.normal.x - 1) < 1e-3]
    p.knife(body_seed, [((0, -0.5, 0), (0, 1, 0)), ((0, 0, -0.95), (0, 0, 1))],
            lambda c: WHITE if (c.y < -0.5 or (c.z < -0.95 and c.y < 0.1)) else FUR)
    # ---------- legs: cat front column profile (slimmer), hind thigh + shank
    fprof = [(-0.038, -0.86), (-0.038, -0.64), (-0.147, -0.529), (-0.732, -0.514), (-1.44, -0.679), (-1.44, -0.991), (-0.732, -0.939), (-0.203, -1.006)]
    p.prism_x(fprof, 0.36, 0.62, FUR, mirror=True)
    for s in (1, -1):
        p.hull([(s * x, y, z) for x in (0.27, 0.70) for y, z in [(0.1, 0.18), (0.1, 0.78), (-0.62, 0.84), (-0.66, 0.3), (-0.3, 0.12)]], FUR)
    sprof = [(-0.5, 0.36), (-0.55, 0.74), (-1.44, 0.66), (-1.44, 0.34)]
    p.prism_x(sprof, 0.34, 0.63, FUR, mirror=True)
    # paws: the cat's pointed hex slabs, cream
    hexp = [(0.255, -1.105), (0.277, -1.289), (0.481, -1.358), (0.685, -1.289), (0.707, -1.105), (0.664, -0.758), (0.664, -0.613), (0.298, -0.613), (0.298, -0.758)]
    for dz in (0.0, 1.267):
        p.hull([(x, y, z + dz) for x, z in hexp for y in (G, G + 0.188)], PAW, mirror=True)
    # ---------- tail: bushy chamfered chain from the rump top, dips low then sweeps back, runs INTO a dark tip
    secs = [(0.55, -0.06, 0.15, 0.17), (1.05, -0.34, 0.30, 0.31), (1.6, -0.6, 0.41, 0.40), (2.1, -0.62, 0.37, 0.36)]
    for s0, s1 in zip(secs, secs[1:]):
        p.hull(sect(*s0) + sect(*s1), FUR)
    p.hull(sect(*secs[-1]) + sect(2.42, -0.52, 0.25, 0.24) + sect(2.58, -0.44, 0.09, 0.09), TIP)
    return p.build(name, coll, matrix)


def pack_tone(ob):
    """pack textures are flat per face: tops lighter, undersides darker, fronts a touch brighter. bake into partcol."""
    at = ob.data.attributes["partcol"]
    for poly in ob.data.polygons:
        n = poly.normal
        k = 1.0 + 0.07 * max(0.0, n.y) - 0.10 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.04 * abs(n.x)
        c = at.data[poly.index].color
        at.data[poly.index].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)


def paint(ob, name):
    pack_tone(ob)
    return uv_and_paint(ob, name, size=512, painted="flat", rim=True)


BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.25, 0.55), (0, -0.25, -0.95), "root"),
    "neck": ((0, -0.1, -0.95), (0, 0.2, -1.25), "body"),
    "head": ((0, 0.2, -1.25), (0, 1.0, -1.25), "neck"),
    "jaw": ((0, 0.05, -1.8), (0, 0.05, -2.15), "head"),
    "ear_L": ((-0.32, 0.72, -1.2), (-0.86, 1.95, -1.2), "head"),
    "ear_R": ((0.32, 0.72, -1.2), (0.86, 1.95, -1.2), "head"),
    "tail_1": ((0, 0.0, 0.55), (0, -0.55, 1.5), "body"),
    "tail_2": ((0, -0.55, 1.5), (0, -0.45, 2.58), "tail_1"),
    "fleg_L": ((-0.49, -0.2, -0.78), (-0.49, G, -0.78), "body"),
    "fleg_R": ((0.49, -0.2, -0.78), (0.49, G, -0.78), "body"),
    "bleg_L": ((-0.48, -0.1, 0.5), (-0.48, G, 0.5), "body"),
    "bleg_R": ((0.48, -0.1, 0.5), (0.48, G, 0.5), "body"),
}
CUTS = {"fleg": -0.8, "bleg": -0.85}


def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]
    side = "L" if c[0] < 0 else "R"
    if mx[1] < G + 0.25: return ("fleg_" if c[2] < 0 else "bleg_") + side          # paws
    if abs(c[0]) > 0.25 and mn[1] < -1.3 and mx[1] < 0.15:                          # leg columns / shanks
        return ("fleg_" if c[2] < 0 else "bleg_") + side
    if abs(c[0]) > 0.25 and c[2] > 0.1 and mn[1] < -0.55 and mx[1] < 0.15 and mx[0] - mn[0] < 0.5:   # hind thigh
        return "bleg_" + side
    if c[1] > 0.95 and mn[1] > 0.4: return "ear_" + ("L" if c[0] < 0 else "R")
    if c[2] > 1.6: return "tail_2"
    if c[2] > 0.7: return "tail_1"
    if c[2] < -1.7 and mx[1] < 0.2: return "jaw"                                    # chin + mouth line
    if c[2] < -0.75 and mx[1] > 0.1: return "head"                                  # head, eyes, pads, nose, streaks
    return "body"
