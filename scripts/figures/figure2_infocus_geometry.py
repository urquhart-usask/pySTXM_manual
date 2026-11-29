"""Figure 2: in-focus geometry of the example configuration along the beam.

Redraws docs/media/image2.png from the Table 2 values, to scale along z.
Change the values below if Table 2 changes, then run:

    python scripts/figures/figure2_infocus_geometry.py

Needs matplotlib.
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import rcParams

# --- Table 2 values ---------------------------------------------------------
A1 = 4.85471      # focal-length constant, µm/eV
E = 410.0         # photon energy, eV
A0 = 440.0        # working A0, µm
FL = A1 * E       # focal length, µm
ZP_OSA = FL - A0  # zone plate-to-OSA distance, µm

OUT = Path(__file__).resolve().parents[2] / "docs" / "media" / "image2.png"

# --- Style ------------------------------------------------------------------
rcParams["font.family"] = ["Inter", "Helvetica", "Arial", "Liberation Sans", "DejaVu Sans"]
INK = "#111111"
MUTED = "#666666"
BLUE = "#2f6fd0"        # recorded in HDF5
ORANGE = "#e8743b"      # pySTXM setting, not saved
GREEN = "#2bb07f"       # calculated
CONE = "#c3cfdc"
CONE_EDGE = "#1f3a68"
STOP = "#bdbdb0"
ZP_FILL = "#a9c8f0"

W, H = 1344, 706        # pixels; same size as the original figure
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)       # y down, as in pixel coordinates
ax.axis("off")

# Horizontal positions, to scale: zone plate at x0, focus (sample) at x1.
x0, x1 = 142.0, 1130.0
scale = (x1 - x0) / FL
x_osa = x0 + ZP_OSA * scale
yc = 286.0              # optical axis

# Title
ax.text(42, 42, "In focus, the zone plate sits (FL − A0) upstream of the OSA\n"
        "and the sample A0 downstream of the OSA",
        fontsize=17, fontweight="bold", color=INK, va="top", linespacing=1.5)

# Zone plate: two halves around the central stop
zp_top, zp_cs_top, zp_cs_bot, zp_bot = 167.0, 238.0, 333.0, 405.0
for ya, yb in [(zp_top, zp_cs_top), (zp_cs_bot, zp_bot)]:
    ax.add_patch(plt.Rectangle((x0 - 6, ya), 12, yb - ya, facecolor=ZP_FILL,
                               edgecolor=BLUE, linewidth=1.5, zorder=3))
ax.add_patch(plt.Rectangle((x0 - 5, zp_cs_top), 10, zp_cs_bot - zp_cs_top,
                           facecolor=STOP, edgecolor="none", zorder=2))

# First-order cone from each zone plate half to the focus
for ya, yb in [(zp_top, zp_cs_top), (zp_cs_bot, zp_bot)]:
    ax.fill([x0 + 6, x0 + 6, x1], [ya, yb, yc], color=CONE, zorder=1)
    ax.plot([x0 + 6, x1], [ya, yc], color=CONE_EDGE, linewidth=1.3, zorder=2)
    ax.plot([x0 + 6, x1], [yb, yc], color=CONE_EDGE, linewidth=1.3, zorder=2)


def cone_edge_y(x, y_start):
    return y_start + (yc - y_start) * (x - x0) / (x1 - x0)


# OSA: opening just passes the outer edge of the cone
gap_top = cone_edge_y(x_osa, zp_top) - 2
gap_bot = cone_edge_y(x_osa, zp_bot) + 2
for ya, yb in [(205.0, gap_top), (gap_bot, 368.0)]:
    ax.add_patch(plt.Rectangle((x_osa - 3.5, ya), 7, yb - ya, facecolor=STOP,
                               edgecolor="none", zorder=4))

# Sample at focus
ax.add_patch(plt.Rectangle((x1 - 2.5, 198), 5, 177, facecolor=STOP,
                           edgecolor="none", zorder=2))
ax.plot([x1], [yc], marker="o", markersize=7, color=GREEN,
        markeredgecolor="#1a7a57", zorder=5)

# Transmitted beam to the detector
ax.annotate("", xy=(1302, yc), xytext=(1150, yc),
            arrowprops=dict(arrowstyle="-|>", color=STOP, lw=1.6, mutation_scale=14))
ax.text(1237, 262, "detector", fontsize=13, color=MUTED, ha="center")

# Component labels
ax.text(83, 135, "Zone plate", fontsize=15, fontweight="bold", color=INK, va="center")
ax.text(x_osa, 135, "OSA (z = 0)", fontsize=15, fontweight="bold", color=INK,
        va="center", ha="center")
ax.text(x1, 135, "Sample at focus", fontsize=15, fontweight="bold", color=INK,
        va="center", ha="center")
ax.text(x_osa, 434, "d_OSA in config", fontsize=13, color=MUTED, ha="center", va="center")
ax.text(x1, 434, "Coarse Z (recorded)", fontsize=13, color=MUTED, ha="center", va="center")


def dimension(xa, xb, y, colour, label):
    ax.plot([xa, xb], [y, y], color=colour, linewidth=2)
    for x in (xa, xb):
        ax.plot([x, x], [y - 8, y + 8], color=colour, linewidth=2)
    ax.text((xa + xb) / 2, y - 14, label, fontsize=15, color=INK, ha="center", va="bottom")


dimension(x0, x_osa, 515, BLUE, f"|Zone plate Z| = FL − A0 = {ZP_OSA:.1f} µm")
dimension(x_osa, x1, 515, ORANGE, f"A0 = {A0:.1f} µm")
dimension(x0, x1, 592, GREEN, f"FL = A1 · E = {FL:.1f} µm")

# Legend
for x, colour, label in [(42, BLUE, "Recorded in HDF5"),
                         (352, ORANGE, "pySTXM setting, not saved"),
                         (760, GREEN, "Calculated")]:
    ax.plot([x, x + 38], [651, 651], color=colour, linewidth=3)
    ax.text(x + 56, 651, label, fontsize=14, color=INK, va="center")

fig.savefig(OUT, dpi=100, facecolor="white")
print(f"Wrote {OUT}  (A0 = {A0:.1f} µm, FL − A0 = {ZP_OSA:.1f} µm, FL = {FL:.1f} µm)")
