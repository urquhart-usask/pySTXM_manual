"""Figure 5 and Figure F2: scan positions and camera orientation.

Schematics, not data.
Figure 5 (section A5), panels a and b: probe positions in scan order over an
asymmetric test object, and the camera frames at two neighbouring positions,
as stored and as seen looking downstream (Figure 4b).
Figure F2 (Appendix F): what a reconstruction gives for each combination of
scan direction and camera orientation.

    python scripts/figures/figure5_scan_camera_agreement.py

Needs matplotlib. Writes docs/media/figure5-scan-camera.png and
docs/media/figureF2-reconstruction-outcomes.png.
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import Circle, Rectangle, Polygon

MEDIA = Path(__file__).resolve().parents[2] / "docs" / "media"
OUT5 = MEDIA / "figure5-scan-camera.png"
OUTF2 = MEDIA / "figureF2-reconstruction-outcomes.png"

rcParams["font.family"] = ["Inter", "Helvetica", "Arial", "Liberation Sans", "DejaVu Sans"]
INK = "#111111"
MUTED = "#6b6b6b"
GRID = "#bdbdb0"
XCOL = "#c8442f"        # +x, +qx (as in Figures 3 and 4)
YCOL = "#1a7f5a"        # +y, +qy
FRAME_BG = "#f0f0ec"
FRAME_EDGE = "#bdbdb0"
RING = "#cddbe8"
OBJ = "#7d9cc4"         # object, phase retarded
OBJ_REV = "#e8a04a"     # object, phase sign reversed
HILITE = "#1f3a68"

W, H = 1344, 600
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)
ax.axis("off")


def text(x, y, s, size=13, color=INK, weight="normal", ha="left", va="center", **kw):
    ax.text(x, y, s, fontsize=size, color=color, fontweight=weight, ha=ha, va=va, **kw)


def arrow(x0, y0, x1, y1, color, lw=2.5, ms=16):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=ms))


# Object in unit coordinates (x right, y up, field 0..1): a bar with a flag to
# its right. Probe k sits on the right edge of the bar, below the corner; probe
# k + 1 sits below the lower edge of the flag.
BAR = [(0.3, 0.0), (0.5, 0.0), (0.5, 1.0), (0.3, 1.0)]
FOOT = [(0.5, 0.6), (1.0, 0.6), (1.0, 1.0), (0.5, 1.0)]


def draw_object(left, top, size, mirror=False, color=OBJ, alpha=1.0, z=1):
    """Draw the object in a square field; (left, top) in pixels, y down."""
    for poly in (BAR, FOOT):
        pts = []
        for u, v in poly:
            if mirror:
                u = 1.0 - u
            pts.append((left + u * size, top + (1.0 - v) * size))
        ax.add_patch(Polygon(pts, closed=True, facecolor=color, edgecolor="none",
                             alpha=alpha, zorder=z))


# ---------------------------------------------------------------- panel a --
text(40, 40, "a", 17, weight="bold")
text(66, 40, "Scan positions, looking downstream", 17, weight="bold")

fl, ft, fs = 160, 100, 380          # field left, top, size
ax.add_patch(Rectangle((fl, ft), fs, fs, facecolor=FRAME_BG, edgecolor=FRAME_EDGE,
                       linewidth=1.5, zorder=0))
draw_object(fl, ft, fs)

step, radius = 110, 80
cx = [fl + 80 + step * c for c in range(3)]          # columns, +x to the right
cy = [ft + fs - 80 - step * r for r in range(3)]     # rows, +y upwards
centres = [(cx[c], cy[r]) for r in range(3) for c in range(3)]   # frame order

# Raster path: solid along each line, dotted fly-back to the next line
for r in range(3):
    ax.plot([cx[0], cx[2]], [cy[r], cy[r]], color=GRID, lw=2, zorder=2)
    if r < 2:
        ax.plot([cx[2], cx[0]], [cy[r], cy[r + 1]], color=GRID, lw=1.5, ls=":", zorder=2)

k = 4
for i, (x, y) in enumerate(centres):
    hl = i in (k, k + 1)
    ax.add_patch(Circle((x, y), radius, facecolor="none",
                        edgecolor=HILITE if hl else "#8a8a80",
                        linewidth=2.6 if hl else 1.2, zorder=3))
    ax.plot([x], [y], "o", color=INK, markersize=5, zorder=4)
    text(x + 7, y + 13, str(i), 12, color=INK, zorder=5)
box = dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=HILITE, linewidth=1.2)
text(cx[1], cy[1] + 46, "k", 14, color=HILITE, weight="bold", ha="center", bbox=box, zorder=6)
text(cx[2], cy[1] + 46, "k + 1", 14, color=HILITE, weight="bold", ha="center", bbox=box, zorder=6)

arrow(fl + 20, ft + fs + 40, fl + 200, ft + fs + 40, XCOL)
text(fl + 212, ft + fs + 40, "+x, fast", 15, color=XCOL, weight="bold")
arrow(fl - 50, ft + fs - 20, fl - 50, ft + fs - 200, YCOL)
text(fl - 62, ft + fs - 222, "+y, slow", 15, color=YCOL, weight="bold", ha="center")
text(fl + fs / 2, ft + fs + 75, "Positions are stage coordinates; the holder\nmoves the opposite way (section A3)",
     11.5, color=MUTED, ha="center", linespacing=1.4)

# ---------------------------------------------------------------- panel b --
text(640, 40, "b", 17, weight="bold")
text(666, 40, "Camera frames at positions k and k + 1", 17, weight="bold")

bs = 150                                  # frame size
col_x = [800, 1060]                       # frame left edges
row_y = [130, 330]                        # frame top edges
text(col_x[0] + bs / 2, 100, "as stored", 14, ha="center")
text(col_x[0] + bs / 2, 118, "row 0 at top", 11.5, color=MUTED, ha="center")
text(col_x[1] + bs / 2, 100, "looking downstream", 14, ha="center")
text(col_x[1] + bs / 2, 118, "as Figure 4b", 11.5, color=MUTED, ha="center")
text(745, row_y[0] + bs / 2, "k", 16, color=HILITE, weight="bold", ha="center")
text(745, row_y[1] + bs / 2, "k + 1", 16, color=HILITE, weight="bold", ha="center")

# Streaks in q coordinates: (length along qx, length along qy).
# k sits on the vertical edge and near the corner: strong qx streak, weak qy streak.
# k + 1 sits on the horizontal edge only: qy streak.
STREAKS = {0: (128, 52), 1: (0, 120)}

for ri in range(2):
    for ci in range(2):
        left, top = col_x[ci], row_y[ri]
        x0, y0 = left + bs / 2, top + bs / 2
        ax.add_patch(Rectangle((left, top), bs, bs, facecolor=FRAME_BG,
                               edgecolor=FRAME_EDGE, linewidth=1.5, zorder=1))
        ax.add_patch(Circle((x0, y0), 46, facecolor=RING, edgecolor="none", zorder=2))
        ax.add_patch(Circle((x0, y0), 16, facecolor=FRAME_BG, edgecolor="none", zorder=2))
        # Direction of +qx and +qy on the page (unit vectors, y down)
        if ci == 0:     # as stored: +qx up, +qy right (Figure 4a); (0,0) top left
            qx, qy, corner = (0, -1), (1, 0), (left + 2, top + 2)
        else:           # looking downstream: +qx right, +qy up (Figure 4b); (0,0) bottom right
            qx, qy, corner = (1, 0), (0, -1), (left + bs - 14, top + bs - 14)
        lx, ly = STREAKS[ri]
        for (dx, dy), length, lw in ((qx, lx, 3.0), (qy, ly, 2.2)):
            if length:
                ax.plot([x0 - dx * length / 2, x0 + dx * length / 2],
                        [y0 - dy * length / 2, y0 + dy * length / 2],
                        color="#3a3a3a", lw=lw, solid_capstyle="round", zorder=3)
        ax.add_patch(Rectangle(corner, 12, 12, facecolor=INK, zorder=4))
        # Small q axes in the lower corner of each frame
        ox, oy = left + bs + 14, top + bs - 8
        arrow(ox, oy, ox + qx[0] * 30, oy + qx[1] * 30, XCOL, lw=1.8, ms=11)
        arrow(ox, oy, ox + qy[0] * 30, oy + qy[1] * 30, YCOL, lw=1.8, ms=11)
        text(ox + qx[0] * 30 + (6 if qx[0] else 4), oy + qx[1] * 30 - (0 if qx[0] else 8),
             "qx", 10.5, color=XCOL, weight="bold")
        text(ox + qy[0] * 30 + (6 if qy[0] else 4), oy + qy[1] * 30 + (0 if qy[0] else 8),
             "qy", 10.5, color=YCOL, weight="bold")

text(1005, 560, "Each edge scatters into a streak perpendicular to it.\nThe black square is stored pixel (0, 0).",
     11.5, color=MUTED, ha="center", linespacing=1.4)

fig.savefig(OUT5, dpi=100, facecolor="white")
print(f"Wrote {OUT5}")

# -------------------------------------------------------------- Figure F2 --
# New canvas; the y range starts at 595 so the coordinates below are unchanged.
H2 = 480
fig = plt.figure(figsize=(W / 100, H2 / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(595 + H2, 595)
ax.axis("off")
text(40, 625, "What the reconstruction gives", 17, weight="bold")

tx0, tx1, tx2, tx3 = 40, 240, 680, 1304     # table column edges
ty0, ty1, ty2, ty3 = 655, 695, 855, 1015     # table row edges
for y in (ty0, ty1, ty2, ty3):
    ax.plot([tx0, tx3], [y, y], color=FRAME_EDGE, lw=1.2)
for x in (tx0, tx1, tx2, tx3):
    ax.plot([x, x], [ty0, ty3], color=FRAME_EDGE, lw=1.2)

text((tx1 + tx2) / 2, (ty0 + ty1) / 2, "Camera orientation correct", 14, weight="bold", ha="center")
text((tx2 + tx3) / 2, (ty0 + ty1) / 2, "Camera orientation wrong", 14, weight="bold", ha="center")
text(tx0 + 14, (ty1 + ty2) / 2, "Scan\ncorrect", 14, weight="bold", linespacing=1.4)
text(tx0 + 14, (ty2 + ty3) / 2, "Scan reversed\nleft–right", 14, weight="bold", linespacing=1.4)

ts = 96                                     # thumbnail size


def thumb(left, top, variant):
    ax.add_patch(Rectangle((left, top), ts, ts, facecolor=FRAME_BG, edgecolor=FRAME_EDGE,
                           linewidth=1.2, zorder=0))
    if variant == "correct":
        draw_object(left, top, ts)
    elif variant == "doubled":
        draw_object(left, top, ts, alpha=0.5)
        draw_object(left, top, ts, mirror=True, alpha=0.5)
    elif variant == "reversed":
        draw_object(left, top, ts, color=OBJ_REV)
    elif variant == "mirror":
        draw_object(left, top, ts, mirror=True)


def cell(left, top, variant, lines):
    thumb(left + 14, top + 32, variant)
    tx = left + 14 + ts + 14
    for j, (s, kind) in enumerate(lines):
        style = dict(size=13, color=INK, weight="bold") if kind == "h" else \
            dict(size=12, color=MUTED if kind == "note" else INK)
        text(tx, top + 50 + 24 * j, s, **style)


cell(tx1, ty1, "correct", [("Correct object", "h"),
                           ("Neighbouring patterns", ""),
                           ("overlap consistently", "")])
half = (tx2 + tx3) / 2
ax.plot([half, half], [ty1, ty2], color=FRAME_EDGE, lw=1, ls=(0, (3, 3)))
cell(tx2, ty1, "doubled", [("Camera flipped", "h"),
                           ("left–right", "h"),
                           ("Poor fit (LLK),", ""),
                           ("doubled object", "")])
cell(half, ty1, "reversed", [("Camera turned 180°", "h"),
                             ("Good fit;", ""),
                             ("phase sign", ""),
                             ("reversed", "")])
cell(tx1, ty2, "doubled", [("Frames disagree with positions", "h"),
                           ("Poor fit (LLK), doubled object", "")])
cell(tx2, ty2, "mirror", [("Scan and camera both flipped left–right", "h"),
                          ("Good fit, mirrored object", ""),
                          ("Expected; not yet tested", "note")])

# Legend for the object colours
for x, colour, label in [(300, OBJ, "phase retarded (as expected for Si₃N₄)"),
                         (720, OBJ_REV, "phase sign reversed")]:
    ax.add_patch(Rectangle((x, 1040), 22, 12, facecolor=colour, edgecolor="none"))
    text(x + 32, 1046, label, 12, color=MUTED)

fig.savefig(OUTF2, dpi=100, facecolor="white")
print(f"Wrote {OUTF2}")
