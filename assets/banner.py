"""Builds assets/banner.svg: a name quilted into red chopda cloth.

Rows of running stitch are offset curves of the lettering itself (echo quilting).
Needs numpy, shapely, fonttools and Shrikhand (OFL, from Google Fonts).
Usage: python banner.py Shrikhand-Regular.ttf banner.svg
"""
import sys
import numpy as np
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

W, H = 1280, 380
CLOTH, SHADE, THREAD, SATIN, GOLD = "#A5161D", "#7E0D14", "#FBF3E4", "#E5D3B8", "#F2B32C"
TEXT, SIZE, TRACK = "Smit Chavda", 160, 3
FIRST, GAP = 14, 17          # px from letter edge to first row, then between rows

font = TTFont(sys.argv[1])
gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
s = SIZE / upm

def outline(rec, n=10):
    """Flatten a recorded glyph to closed point rings."""
    rings, cur = [], []
    for op, a in rec:
        if op == "moveTo": cur = [a[0]]
        elif op == "lineTo": cur.append(a[0])
        elif op == "curveTo":
            p0, (p1, p2, p3) = np.array(cur[-1]), map(np.array, a)
            cur += [tuple((1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t*t*p2 + t**3*p3) for t in np.linspace(0, 1, n+1)[1:]]
        elif op == "qCurveTo":
            pts = list(a)
            while len(pts) > 1:
                c = np.array(pts.pop(0)); e = np.array(pts[0]) if len(pts) == 1 else (c + np.array(pts[0])) / 2
                p0 = np.array(cur[-1])
                cur += [tuple((1-t)**2*p0 + 2*(1-t)*t*c + t*t*e) for t in np.linspace(0, 1, n+1)[1:]]
        elif op in ("closePath", "endPath"): rings.append(cur)
    return rings

adv = [gs[cmap[ord(c)]].width * s + TRACK for c in TEXT]
x, items, bounds = 0, [], []
for c, a in zip(TEXT, adv):
    g = gs[cmap[ord(c)]]; bp = BoundsPen(gs); g.draw(bp)
    if bp.bounds: b = bp.bounds; bounds.append((x+b[0]*s, b[1]*s, x+b[2]*s, b[3]*s))
    items.append((g, x)); x += a
b = np.array(bounds); x0, y0, x1, y1 = b[:,0].min(), b[:,1].min(), b[:,2].max(), b[:,3].max()
ox, oy = (W - (x1 - x0)) / 2 - x0, H / 2 + (y0 + y1) / 2

d, shapes = [], []
for g, gx in items:
    T = (s, 0, 0, -s, ox + gx, oy)
    p = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip(".")); g.draw(TransformPen(p, T)); d.append(p.getCommands())
    r = DecomposingRecordingPen(gs); g.draw(TransformPen(r, T))
    shape = Polygon()
    for ring in outline(r.value): 
        if len(ring) > 3: shape = shape.symmetric_difference(Polygon(ring).buffer(0))
    shapes.append(shape)
word = unary_union(shapes)

def path(ring):
    pts = list(ring.coords)[:-1]
    return "M" + "L".join(f"{px:.1f} {py:.1f}" for px, py in pts) + "Z"

frame, rows, k = box(0, 0, W, H), [], 0
while True:
    # opening after buffering softens the creases where neighbouring letters meet
    off = word.buffer(FIRST + GAP * k + 10, 24).buffer(-10, 24)
    if off.contains(frame): break
    polys = getattr(off, "geoms", [off]); parts = []
    for poly in polys:
        for ring in [poly.exterior, *poly.interiors]:
            if ring.is_ring and Polygon(ring).area > 900 and ring.intersects(frame): parts.append(path(ring.simplify(.25)))
    rows.append("".join(parts)); k += 1

m = 17
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t"><title id="t">Smit Chavda, stitched in white thread on red cloth</title>',
f'''<style>
.g{{fill:none;stroke:{SHADE};stroke-width:6;stroke-opacity:.42}}
.s{{fill:none;stroke:{THREAD};stroke-width:2.2;stroke-linecap:round;stroke-dasharray:8 7}}
.r{{animation:sew .5s ease-out both}}
@keyframes sew{{from{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.r{{animation:none}}}}
</style>
<defs>
<pattern id="w" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 .5H4M0 2.5H4" stroke="#fff" stroke-opacity=".055"/><path d="M.5 0V4M2.5 0V4" stroke="#000" stroke-opacity=".10"/></pattern>
<pattern id="f" width="3.4" height="3.4" patternUnits="userSpaceOnUse" patternTransform="rotate(28)"><rect width="3.4" height="3.4" fill="{THREAD}"/><path d="M0 3H3.4" stroke="{SATIN}" stroke-width=".9"/></pattern>
<clipPath id="c"><rect width="{W}" height="{H}" rx="10"/></clipPath>
<clipPath id="i"><rect x="{m+9}" y="{m+9}" width="{W-2*m-18}" height="{H-2*m-18}"/></clipPath>
</defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{CLOTH}"/><rect width="{W}" height="{H}" fill="url(#w)"/><g clip-path="url(#i)">''']
for n, r in enumerate(rows):
    o.append(f'<g class="r" style="animation-delay:{.15+n*.09:.2f}s"><path class="g" d="{r}"/><path class="s" d="{r}"/></g>')
o.append(f'</g><rect class="s" x="{m}" y="{m}" width="{W-2*m}" height="{H-2*m}" rx="3" style="stroke:{GOLD}"/>')
word_d = "".join(d)
o.append(f'<path d="{word_d}" transform="translate(2 3.5)" fill="{SHADE}"/><path d="{word_d}" fill="url(#f)"/></g></svg>')
open(sys.argv[2], "w").write("\n".join(o)); print(len(rows), "rows", len("\n".join(o)) // 1024, "KB")
