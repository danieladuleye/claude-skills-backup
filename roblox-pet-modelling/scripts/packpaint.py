# pack-style paint: flat per face (tops lighter, undersides darker, fronts a touch brighter) + thin light rim. needs petlib loaded.
def pack_tone(ob):
    at = ob.data.attributes["partcol"]
    for poly in ob.data.polygons:
        n = poly.normal
        k = 1.0 + 0.08 * max(0.0, n.y) - 0.10 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.04 * abs(n.x)
        c = at.data[poly.index].color
        at.data[poly.index].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)

def pack_paint(ob, name, size=512):
    pack_tone(ob)
    return uv_and_paint(ob, name, size=size, painted="flat", rim=True)
