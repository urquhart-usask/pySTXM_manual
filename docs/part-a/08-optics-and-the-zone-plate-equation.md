# 8. Optics and the zone plate equation

**Diffraction orders (Figure 5).**

- The STXM uses first-order diffracted light. Only the first-order cone fits through the OSA pinhole to the zone plate focus at FL.
- Undiffracted (zero-order) light is blocked by the central stop and the OSA.
- Higher diffraction orders are blocked by the OSA.

![Figure 2. Zero, first and second diffraction orders and the OSA](../media/image5.png)

Figure 5. Zero, first and second diffraction orders and the OSA

**Focal length.** The first-order focal length scales with photon energy:

$$FL=\frac{D Δr}{λ}={A}_{1}E,  λ=\frac{hc}{E}=\frac{1239.84 \mathrm{eV} \mathrm{nm}}{E} \tag{1}$$

From the nominal geometry, A1 = D × Δr / 1239.84 = 4.839 µm/eV for the example zone plate. pySTXM instead uses the A1 stored for each zone plate in its configuration file [6] (4.85471 µm/eV for the example zone plate).

**Aperture and resolution.** The numerical aperture, the focused spot size and the depth of focus all follow from Δr and λ (Eqs. 2–4). Values are for the example configuration (E = 410 eV, λ = 3.024 nm, Δr = 25 nm).

Numerical aperture:

$$\mathrm{NA}=\frac{D}{2 FL}=\frac{λ}{2 Δr}=\frac{3.024 \mathrm{nm}}{2×25 \mathrm{nm}}=0.060 \tag{2}$$

Diffraction-limited (focused) spot size:

$$δ=\frac{0.61 λ}{\mathrm{NA}}=1.22 Δr=1.22×25 \mathrm{nm}=30.5 \mathrm{nm} \tag{3}$$

Depth of focus:

$$\mathrm{DOF}=\frac{λ}{{\mathrm{NA}}^{2}}=\frac{4 Δ{r}^{2}}{λ}=\frac{4×{\left( 25 \mathrm{nm} \right)}^{2}}{3.024 \mathrm{nm}}=0.83 μm \tag{4}$$

**Order sorting.** The converging first-order cone must pass through the OSA pinhole, and the zero order must be blocked. At a distance A0 upstream of the focus, the cone is D × A0 / FL wide, which sets the largest usable A0:

$${A}_{0}≤{A}_{0,\mathrm{max}}=\frac{{d}_{\mathrm{OSA}} FL}{D} \tag{5}$$

The OSA must also be smaller than the central stop (60 µm < 95 µm in the example) to prevent zero-order light leaking around it.

**Table 5.** Focal length (Eq. 1), largest usable A0 (Eq. 5) and depth of focus (Eq. 4) for the example zone plate.

| Energy (eV) | λ (nm) | FL = A1·E (µm) | A0max, 60 µm OSA (µm) | Depth of focus (µm) |
|---|---|---|---|---|
| 380 | 3.263 | 1844.8 | 461.2 | 0.77 |
| 500 | 2.480 | 2427.4 | 606.8 | 1.01 |
| 600 | 2.066 | 2912.8 | 728.2 | 1.21 |

Because FL and A0max both scale with E, the allowed A0 shrinks at low energy (Table 5).

**Defocused spot.** Some measurements need a larger spot, of size s. Moving the zone plate upstream by a distance Δz produces it.

When Δz is much larger than the depth of focus, the beam at the sample is the first-order cone Δz past the focus. The cone widens by D for every FL it travels, so the spot size is:

$$s=Δz \frac{D}{FL} ⟹ Δz=s \frac{FL}{D}=s \frac{Δr}{λ}=\frac{s Δr E}{1239.8} \tag{6}$$

For a 1 µm spot in the example configuration (E = 410 eV, λ = 3.024 nm, Δr = 25 nm):

$$Δz=1 μm×\frac{25 \mathrm{nm}}{3.024 \mathrm{nm}}=8.27 μm \tag{7}$$

That is 10 times the 0.83 µm depth of focus, so the geometric picture holds. The spot is an annulus; its central hole is the shadow of the central stop:

$${s}_{\mathrm{hole}}=s \frac{\mathrm{CsD}}{D}=1 μm×\frac{95 μm}{240 μm}=0.40 μm \tag{8}$$

In the example (Figure 6), the spot is a ring 1 µm across with a 0.40 µm hole. At the same scale, the 30 nm focused spot is a dot.

![Figure 3. A 1 µm defocused spot compared with the 30 nm focus](../media/image6.png)

Figure 6. A 1 µm defocused spot compared with the 30 nm focus (example configuration, 410 eV)

pySTXM produces the defocus by moving only the zone plate, upstream by Δz; the OSA, the sample and the A0 setting are unchanged.

![Figure 4. In focus vs defocused: only the zone plate moves](../media/image7.png)

Figure 7. In focus vs defocused: only the zone plate moves

The focus moves upstream with the zone plate and lands Δz before the sample, which sees a ring of diameter s (Figure 7).

**Zone plate equation.** pySTXM calculates the zone plate position from the photon energy [3]. Table 6 lists the variables. In the normal (sample-focus) mode:

$${Z}_{\mathrm{ZP}}=-FL+{A}_{0},  FL={A}_{1}E \tag{9}$$

A temporary focus correction ΔA0, set with Set Delta A0 to Cursor, adds to A0 and is reset to zero whenever A0 is set. While it is active, replace A0 by A0 + ΔA0 in Eqs. (9) and (10).

**Defocus correction.** For ptychography, pySTXM adds the defocus Δz (Eq. 6) to the focal length, which moves the zone plate Δz upstream (Figure 7):

$${Z}_{\mathrm{ZP}}=-\left( FL+Δz \right)+{A}_{0},  Δz=\frac{s Δr E}{1239.8} \tag{10}$$

With no defocus requested, Δz = 0 and this reduces to Eq. (9). pySTXM can also add a manual zone plate offset, z_adj (`zpz_adjust`), used in tomography scans to step the focus with rotation angle; it is normally zero.

In OSA-focus mode, used for calibration, pySTXM ignores A0 and ΔA0 and sets Z_ZP = −FL, so the focus sits on the OSA plane. In sample-focus mode the focus, and a focused sample, lie at z = A0 + ΔA0.

**Table 6.** pySTXM focus variables and how each is set.

| Variable | pySTXM name | Physical meaning | Set by |
|---|---|---|---|
| A1 | zone plate `a1` (`zpA1`) | Focal length per eV | Beamline config |
| D, CsD, Δr | zone plate `D`, `CsD`, `OZone` | Zone plate geometry | Beamline config |
| d_OSA | OSA `D` | OSA pinhole diameter | Beamline config |
| FL | `FL` | First-order focal length | Calculated, A1 × E (Eq. 1) |
| A0 | `A0` | OSA-to-focus distance with no defocus; OSA-to-sample distance once focused | User: Preferences, or Set A0 to Cursor |
| ΔA0 | `delta_A0` | Extra focus offset on top of A0 | Set Delta A0 to Cursor; reset to 0 whenever A0 changes |
| A0max | `A0Max` | Largest A0 the OSA accepts (Eq. 5) | Calculated |
| s | Defocus spot size (scan tab) | Requested illuminated diameter on the sample | User, per scan |
| Δz | defocus (`zp:dfcus`) | Focus-to-sample distance (Eq. 6) | Calculated from s when s is entered; not updated when the energy changes |
| z_adj | `zpz_adjust` | Manual zone plate offset | User; normally 0 |
| Focus mode | `zp_focus_mode` | OSA (0) or SAMPLE (1) | Scan type |
| FL change with energy | checkbox | Recompute Z_ZP whenever the energy changes | User |
