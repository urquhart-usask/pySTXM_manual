# Guide to pySTXM on the CLS SM Ambient STXM

Version 0.7<!-- build-info -->

**Acknowledgements.** This guide builds on the work of many people. Jian Wang wrote the CLS ambient STXM and ptychography short operation manual [1]. The 2011 SM beamline staff and beam team leaders, Chithra Karunakaran, Jian Wang, Uday Lanke, Yingshen Lu, James Dynes, Adam Hitchcock, Stephen Urquhart and others, documented the earlier STXM_Control operation that this guide replaces in the 10ID-1 SM beamline manual [2]. Russ Berg wrote pySTXM [3–6] and its documentation [7]. The microscope, its software and the practice described here are also the work of many others, including CLS beamline and controls staff, past and present, and the users who have run, tested and improved the instrument.

**Copyright and licence.** © 2026 Stephen Urquhart. This guide is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): you may share and adapt it for any purpose, provided you give credit and indicate changes. The licence covers this guide's own text and figures; the sources acknowledged above remain the work of their authors. Corrections and additions are welcome from anyone: see [how to contribute](https://github.com/urquhart-usask/pySTXM_manual/blob/main/CONTRIBUTING.md).

**Contents**

- [Scope and conventions](#scope)
- [Part A. Microscope Coordinate systems](#part-a)
    - [A1. Microscope axes](#a1)
    - [A2. The z axis and the example configuration](#a2)
    - [A3. Sample X and Y](#a3)
    - [A4. Scan grid and frame order](#a4)
    - [A5. Camera orientation](#a5)
    - [A6. Optics and the zone plate equation](#a6)
- [Part B. Operating guide](#part-b)
    - [B1. Start-of-shift checks](#b1)
    - [B2. Calibrate the zone plate z axis](#b2)
    - [B3. Choose A0](#b3)
    - [B4. Focus the sample](#b4)
    - [B5. Change energy and run stacks](#b5)
    - [B6. Ptychography](#b6)
    - [B7. Record by hand](#b7)
- [Part C. Data file and recommendations](#part-c)
    - [C1. What the HDF5 file contains](#c1)
    - [C2. Software recommendations for pySTXM](#c2)
- [References](#references)
- [Appendix D. Reasons behind the steps](#appendix-d)
    - [D1. What the z calibration does](#d1)
    - [D2. Measuring or checking A1](#d2)
    - [D3. Limits on A0](#d3)
    - [D4. The focus scan](#d4)
    - [D5. Sample thickness and mounting](#d5)
    - [D6. Working out the defocus afterwards](#d6)
    - [D7. Evidence that Δz is not updated with energy](#d7)
- [Appendix E. Evidence for the camera orientation](#appendix-e)
- [Appendix F. Reconstruction with PyNX and pyPIE](#appendix-f)

## <a id="scope"></a>Scope and conventions

This guide is for experienced STXM operators who use pySTXM on the ambient STXM.

It has three parts and three appendices:

- **Part A** defines the coordinate systems of the microscope, the scan and the detectors.
- **Part B** is an operating guide.
- **Part C** describes the data file and recommends changes to pySTXM.
- **Appendix D** gives the reasons behind the steps in Part B.
- **Appendix E** gives the evidence for the camera orientation, and tests that would confirm it.
- **Appendix F** covers reconstruction with PyNX and pyPIE.

The guide complements the CLS short operating manual (2026-06-08) [1], which lists the operating sequence, and replaces the `STXM_Control` content from the 2011 SM beamline manual [2]. The formulas come from the pySTXM source code [3–6] and are checked against scans recorded on 2026-11-04 (session SM-261104) [9].

<div class="admonition warning" markdown>
<p class="admonition-title"><mark><strong>NOTE – THIS GUIDE MAY CONTAIN ERRORS. EACH USER IS RESPONSIBLE FOR THEIR OWN USE AND ABUSE</strong></mark></p>

</div>


# <a id="part-a"></a>Part A. Microscope Coordinate systems

**Conventions.** Views look downstream, along the beam, unless stated:

-  The coordinate system follows the left hand rule, where z increases downstream. 
-  Distances are in µm and photon energies in eV unless stated. 
-  “Inferred” means worked out from data and not confirmed.

## <a id="a1"></a>A1. Microscope axes

**Table 1**. Axes used in this guide. Figure 1 shows the directions.

| Axis | Zero | Positive direction | Status |
|---|---|---|---|
| Zone plate z (`DNM_ZONEPLATE_Z`) | OSA plane, set by the OSA focus calibration | Downstream; the zone plate is at negative z | Confirmed [3, 4] |
| Coarse Z - sample position along z (`DNM_COARSE_Z`) | Arbitrary | Downstream | Confirmed [5, 9] |
| Sample x (`DNM_SAMPLE_X`) | Set by the stage | Right, looking downstream | Confirmed [13] |
| Sample y (`DNM_SAMPLE_Y`) | Set by the stage | Up | Confirmed [13] |
| Scan column, scan row | First point of the scan | Column: +x. Row: +y | Confirmed [9, 11] |
| Detector X (`DNM_DETECTOR_X`) | Selects which detector is in the beam | Displacement in x; about −83000 µm for the camera, 0 for the point detector | Confirmed [1, 9] |
| Detector Z (`DNM_DETECTOR_Z`) | Not known | Moves the point detector along z, not the camera; direction and units not known | Exists in the data [9]; zero, direction and units to confirm |

![Figure 1. Axes of the microscope: side view, and sample X/Y looking downstream](media/image1.png)

Figure 1. Axes of the microscope: (a) side view, with the sample defocused for ptychography; (b) sample X/Y

## <a id="a2"></a>A2. The z axis and the example configuration

The OSA plane is the origin of the optical z axis: the zone plate sits at negative z and the sample sits at positive z. The OSA cannot move in z, so this origin is fixed; the zone plate z scale is set relative to it. The pySTXM documentation [7] uses the sample as the zero in its examples, but this guide follows the zone plate motor.

Table 2. An example configuration: using zone plate #5 (as defined in November 2026) and with a 60 µm OSA at 410 eV. All examples in this guide use this zone plate and OSA. 

| Quantity | Symbol and formula | Example value |
|---|---|---|
| Photon energy | E | 410 eV (λ = 3.024 nm) |
| Zone plate diameter | D | 240 µm |
| Outermost zone width | Δr | 25 nm |
| Central stop diameter | CsD | 95 µm |
| Focal-length constant | A1 | 4.85471 µm/eV |
| OSA diameter | d<sub>OSA</sub> | 60 µm |
| Focal length | FL = A1 × E | 1990.4 µm |
| Largest usable A0 | A0max = d<sub>OSA</sub> × FL / D | 497.6 µm |
| Working A0 | 0.8–0.9 × A0max (section B3); here 0.88 × A0max | 440 µm |
| Zone plate-to-OSA distance | FL − A0 = −Z<sub>ZP</sub> | 1550.4 µm |

![Figure 1. In-focus geometry of the example configuration along the beam](media/image2.png)

Figure 2. In-focus geometry of the example configuration along the beam

When the microscope is in focus (Figure 2):

- The zone plate sits upstream, at Z<sub>ZP</sub>. The OSA focus calibration sets the Z<sub>ZP</sub> scale (section B2). The focus lies FL downstream of the zone plate.
- An in-focus sample sits at the focus, a distance A0 downstream of the OSA.

The defocus geometry is described in section 7.

## <a id="a3"></a>A3. Sample X and Y

- A stage coordinate is the position of the beam on the sample, seen looking downstream. The beam is fixed, so the holder moves the opposite way: left to reach +x, down to reach +y (Figure 1b) [13].
- The pySTXM image is drawn with +x to the right and +y up, so it shows the sample as seen looking downstream [13].
- Probe positions for ptychography are the stage coordinates, with no change of sign [13].
- The fine stages are held in position by feedback from the interferometer.

Table 3. Sample X/Y positioners in pySTXM.

| Positioner | pySTXM name | EPICS name | What it is |
|---|---|---|---|
| Combined | `DNM_SAMPLE_X`, `DNM_SAMPLE_Y` | PSMTR1610-3-I12-00, -01 | The sample position used for scans and images; it combines the two below |
| Fine | `DNM_SAMPLE_FINE_X`, `DNM_SAMPLE_FINE_Y` | PZAC1610-3-I12-40, -41 | Piezo stages run by the PI E-712 controller |
| Coarse | `DNM_COARSE_X`, `DNM_COARSE_Y` | SMTR1610-3-I12-45, -46 | Motors for large moves |

## <a id="a4"></a>A4. Scan grid and frame order

**Raster.** X is the fast axis and Y the slow axis. Every line starts at the lowest x and runs towards +x; each new line is one step towards +y (Figure 3). The HDF5 image is stored as [energy, y, x].

![Figure 3. Scan raster and frame numbering](media/image3.png)

Figure 3. Scan raster and frame numbering. Frame 0 is at the lowest x and the lowest y.

**How the scan runs.** A ptychography scan is a pySTXM sample image scan in point-by-point mode. The E-712 controller moves the fine stages through a stored waveform and triggers the camera directly: one trigger per point, plus one extra trigger at each row change [11]. The camera records in its own software (Mosaic) [13]. pySTXM rounds the X step to 1 nm: for example, a step of 0.2069 µm becomes 0.207 µm.

**Frame numbering.** Frames are numbered from 0 and fill one line before starting the next. With N points per line, frame k is in row k ÷ N, rounded down (k div N), and in the column given by the remainder (k mod N); rows and columns are also counted from 0. For example, with 30 points per line, frame 65 is in row 2, column 5. A multi-page TIFF set is one sequence: all pages of `_1_1.tif`, then all pages of `_2_1.tif`. The `bg` file holds dark frames, taken with the shutter closed.

<div class="admonition warning" markdown>
<p class="admonition-title"><mark><strong>NOTE – Possible error: last frame of each line</strong></mark></p>

The last frame of a line MIGHT mix the pattern at the end of that line with the pattern at the start of the next, so it does not match its nominal position. To check, compare it with the frame before it and with the first frame of the next line, by total intensity and by a least-squares fit of the last frame as a mix of the two; this works only where those two frames differ clearly. In session SM-261104, one of two scans with the same grid and dwell had this error (about 75% line start) and the other did not [9]. If the frame is mixed, drop it; the other frames may then be one step off in x, which shifts the image by one step and changes nothing else. The cause is not known. The scan code sends an extra trigger at each row change, yet both scans had one frame per point. Counting the camera triggers in a short test scan, and repeating it with a different dwell, would show whether the row-change timing is the cause.

</div>

## <a id="a5"></a>A5. Camera orientation

**Camera.** The camera is a Tucsen Dhyana 95V2 with 2048 × 2048 pixels of 11 µm [8]. The TIFF files carry no metadata, and pySTXM does not flip or rotate the frames.

**Orientation of the stored frame.** Row 0 is at the top of the stored TIFF. Seen looking downstream, the stored frame is transposed (rows and columns swapped) and turned through 180° (Figure 4). Table 4 gives the camera axes in terms of the stage axes.

Table 4. Camera frame axes, looking downstream. E1–E5 refer to the entries in Appendix E (Table 10), which give the evidence, its uncertainty and the test that would settle each.

| Stored frame | Looking downstream | Status |
|---|---|---|
| Row index ↔ stage x; column index ↔ stage y | Rows and columns swapped relative to the stage | Firm, inferred (E1) |
| Row index increasing (down the stored image) | Towards −x | Inferred; needs confirmation (E2, E3) |
| Column index increasing | Towards +y | Inferred, uncertain; needs confirmation (E2, E3) |
| Pixel (0, 0) | The +x, −y corner | Follows from the two rows above |
| Tilt of the camera rows relative to stage x | Not known | Open (E5) |

![Figure 4. Camera frame as stored and looking downstream](media/figure4-camera-frames.png)

Figure 4. One camera frame (a) as stored, row 0 at the top; (b) looking downstream: rows and columns swapped, then turned 180°. +qx and +qy are the far-field directions along stage x and y. The black square is stored pixel (0, 0); the ring is the zone plate cone.

<div class="admonition warning" markdown>
<p class="admonition-title"><mark><strong>NOTE – These camera axes are not validated</strong></mark></p>

We're confident that the camera rows follow stage x and camera columns follow stage y. However, any mirroring or rotation needs to eb clarified. Appendix E reviews the evidence from one scale - perhaps explicitly from the camera mounting. **Why is this important** (Figure 5) - any scan or camera flip for processing should be physically defined, not managed by arbirary manipulation.

</div>

**Scan and camera together.** A reconstruction places each camera frame at its scan position (section A4), so the scan and the camera must be described in the same frame of reference: the sample, looking downstream (Figure 5). Each edge of the sample scatters light into a streak at right angles to the edge, so the streaks in neighbouring frames link the camera axes to the stage axes. Appendix F shows what a reconstruction gives when the two do not agree (Figure F2).

![Figure 5. Scan positions and camera frames, looking downstream](media/figure5-scan-camera.png)

Figure 5. Scan positions and camera frames, both looking downstream. (a) Probe positions in scan order (as in Figure 3); k (here 4) and the next position, k + 1, are marked. (b) The camera frames at k and k + 1, as stored and looking downstream (Figure 4b). Each edge of the object gives a streak at right angles to it.

<div class="admonition warning" markdown>
<p class="admonition-title"><mark><strong>NOTE – Confirming the orientation</strong></mark></p>

Table 4 rests on reconstructions of one scan (Appendix E). The camera mounting and a shadow test with the stage, described at the end of Appendix E, would confirm it without a reconstruction.

</div>

**Converting pixels to q.** A pixel n<sub>r</sub> rows and n<sub>c</sub> columns from the centre of the pattern is at q<sub>x</sub> = 2π n<sub>r</sub> p / (λ d) and q<sub>y</sub> = 2π n<sub>c</sub> p / (λ d), so |q| = 2π p √(n<sub>r</sub>² + n<sub>c</sub>²) / (λ d) (small angles; rows follow x, Table 4). Here p = 11 µm and d is the sample-to-camera distance. A crop of N × N pixels gives a reconstructed image with pixels of λ d / (N p). This pixel size is not the resolution, which depends on how far out in q the patterns carry signal. For example, at 500 eV (λ = 2.480 nm) with d = 130 mm, one camera pixel is 0.214 rad/µm, and a 1280-pixel crop gives reconstructed pixels of 22.9 nm.

## <a id="a6"></a>A6. Optics and the zone plate equation

**Diffraction orders (Figure 6).**

- The STXM uses first-order diffracted light. Only the first-order cone fits through the OSA pinhole to the zone plate focus at FL.
- Undiffracted (zero-order) light is blocked by the central stop and the OSA.
- Higher diffraction orders are blocked by the OSA.

![Figure 2. Zero, first and second diffraction orders and the OSA](media/image5.png)

Figure 6. Zero, first and second diffraction orders and the OSA

**Focal length.** The first-order focal length scales with photon energy:

$$
FL = \frac{D\,\Delta r}{\lambda} = A_1 E, \qquad \lambda = \frac{hc}{E} = \frac{1239.84\,\mathrm{eV\,nm}}{E} \qquad (1)
$$

From the nominal geometry, A1 = D × Δr / 1239.84 = 4.839 µm/eV for the example zone plate. pySTXM instead uses the A1 stored for each zone plate in its configuration file [6] (4.85471 µm/eV for the example zone plate).

**Aperture and resolution.** The numerical aperture, the focused spot size and the depth of focus all follow from Δr and λ (Eqs. 2–4). Values are for the example configuration (E = 410 eV, λ = 3.024 nm, Δr = 25 nm).

Numerical aperture:

$$
\mathrm{NA} = \frac{D}{2\,FL} = \frac{\lambda}{2\,\Delta r} = \frac{3.024\,\mathrm{nm}}{2 \times 25\,\mathrm{nm}} = 0.060 \qquad (2)
$$

Diffraction-limited (focused) spot size:

$$
\delta = \frac{0.61\,\lambda}{\mathrm{NA}} = 1.22\,\Delta r = 1.22 \times 25\,\mathrm{nm} = 30.5\,\mathrm{nm} \qquad (3)
$$

Depth of focus:

$$
\mathrm{DOF} = \frac{\lambda}{\mathrm{NA}^2} = \frac{4\,\Delta r^2}{\lambda} = \frac{4 \times (25\,\mathrm{nm})^2}{3.024\,\mathrm{nm}} = 0.83\,\mu\mathrm{m} \qquad (4)
$$

**Order sorting.** The converging first-order cone must pass through the OSA pinhole, and the zero order must be blocked. At a distance A0 upstream of the focus, the cone is D × A0 / FL wide, which sets the largest usable A0:

$$
A_0 \le A_{0,\mathrm{max}} = \frac{d_\mathrm{OSA}\,FL}{D} \qquad (5)
$$

The OSA must also be smaller than the central stop (60 µm < 95 µm in the example) to prevent zero-order light leaking around it.

**Table 5.** Focal length (Eq. 1), largest usable A0 (Eq. 5) and depth of focus (Eq. 4) for the example zone plate (A1 = 4.85471 µm/eV, Δr = 25 nm), from 300 eV and then in 200 eV steps from 400 to 2400 eV. These are geometric values only; they say nothing about the zone plate efficiency at each energy.

| Energy (eV) | λ (nm) | FL = A1·E (µm) | A0max, 60 µm OSA (µm) | Depth of focus (µm) |
|---|---|---|---|---|
| 300 | 4.133 | 1456.4 | 364.1 | 0.60 |
| 400 | 3.100 | 1941.9 | 485.5 | 0.81 |
| 600 | 2.066 | 2912.8 | 728.2 | 1.21 |
| 800 | 1.550 | 3883.8 | 970.9 | 1.61 |
| 1000 | 1.240 | 4854.7 | 1213.7 | 2.02 |
| 1200 | 1.033 | 5825.7 | 1456.4 | 2.42 |
| 1400 | 0.886 | 6796.6 | 1699.1 | 2.82 |
| 1600 | 0.775 | 7767.5 | 1941.9 | 3.23 |
| 1800 | 0.689 | 8738.5 | 2184.6 | 3.63 |
| 2000 | 0.620 | 9709.4 | 2427.4 | 4.03 |
| 2200 | 0.564 | 10680.4 | 2670.1 | 4.44 |
| 2400 | 0.517 | 11651.3 | 2912.8 | 4.84 |

Because FL and A0max scale with E, the allowed A0 shrinks at low energy (Table 5).

**Defocused spot.** Some measurements need a larger spot, of size s. This is produced by oving the zone plate upstream by a distance Δz.

When Δz is much larger than the depth of focus, the beam at the sample is the first-order cone Δz past the focus, which appears like a donut in a 2D image. The cone widens by D for every FL it travels, so the spot size is:

$$
s = \Delta z\,\frac{D}{FL} \;\Longrightarrow\; \Delta z = s\,\frac{FL}{D} = s\,\frac{\Delta r}{\lambda} = \frac{s\,\Delta r\,E}{1239.8} \qquad (6)
$$

For a 1 µm spot in the example configuration (E = 410 eV, λ = 3.024 nm, Δr = 25 nm):

$$
\Delta z = 1\,\mu\mathrm{m} \times \frac{25\,\mathrm{nm}}{3.024\,\mathrm{nm}} = 8.27\,\mu\mathrm{m} \qquad (7)
$$

That is 10 times the 0.83 µm depth of focus, so the spot can be treated as the cross-section of the cone of rays; diffraction only blurs its edges. The spot is an annulus (Homer Simpson: '_doughnut_'). The central hole is the shadow of the central stop:

$$
s_\mathrm{hole} = s\,\frac{\mathrm{CsD}}{D} = 1\,\mu\mathrm{m} \times \frac{95\,\mu\mathrm{m}}{240\,\mu\mathrm{m}} = 0.40\,\mu\mathrm{m} \qquad (8)
$$

In the example (Figure 7), the spot is a ring 1 µm across with a 0.40 µm hole. At the same scale, the 30 nm focused spot is a dot.

![Figure 3. A 1 µm defocused spot compared with the 30 nm focus](media/image6.png)

Figure 7. A 1 µm defocused spot compared with the 30 nm focus (example configuration, 410 eV)

pySTXM produces the defocus by moving only the zone plate, upstream by Δz; the OSA, the sample and the A0 setting are unchanged.

![Figure 4. In focus vs defocused: only the zone plate moves](media/image7.png)

Figure 8. In focus vs defocused: only the zone plate moves

The focus moves upstream with the zone plate and lands Δz before the sample, which sees a ring of diameter s (Figure 8).

**Zone plate equation.** pySTXM calculates the zone plate position from the photon energy [3]. The microscope variables are listed in Table 6. For normal (sample-focus) mode:

$$
Z_\mathrm{ZP} = -FL + A_0, \qquad FL = A_1 E \qquad (9)
$$

A temporary focus correction ΔA0, set using _Set Delta A0 to Cursor_, adds to A0 and is reset to zero whenever A0 is set. While this correction is in place, replace A0 by A0 + ΔA0 in Eqs. (9) and (10).

**Defocus equation.** For ptychography, pySTXM adds the defocus Δz (Eq. 6) to the focal length, which moves the zone plate Δz upstream (Figure 8):

$$
Z_\mathrm{ZP} = -(FL + \Delta z) + A_0, \qquad \Delta z = \frac{s\,\Delta r\,E}{1239.8} \qquad (10)
$$

When defocus is not requested, Δz = 0 and this equation reduces to Eq. (9). pySTXM can also add a manual zone plate offset, z<sub>adj</sub> (`zpz_adjust`), used in tomography scans to step the focus with rotation angle; the value of this correction is normally zero.

**OSA Focus Mode** When OSA-focus mode is used for calibration, pySTXM ignores  the A0 and ΔA0 values and sets Z<sub>ZP</sub> = −FL. This sets the focus into the OSA plane, and OSA-focus is used to calibrate the Z<sub>ZP</sub> scale.

**Table 6.** pySTXM focus variables and how each is set.

| Variable | pySTXM name | Physical meaning | Set by |
|---|---|---|---|
| A1 | zone plate `a1` (`zpA1`) | Focal length per eV | Experimentally easured value for the zone plate |
| D, CsD, Δr | zone plate `D`, `CsD`, `OZone` | Zone plate geometry | Zoneplate parameter |
| d<sub>OSA</sub> | OSA `D` | OSA pinhole diameter | Zoneplate parameter |
| FL | `FL` | First-order focal length | Calculated, A1 × E (Eq. 1) |
| A0 | `A0` | OSA-to-focus distance with no defocus; OSA-to-sample distance once focused | User: Preferences, or Set A0 to Cursor |
| ΔA0 | `delta_A0` | Extra focus offset on top of A0 | Set Delta A0 to Cursor; reset to 0 whenever A0 changes |
| A0max | `A0Max` | Largest A0 the OSA accepts | Calculated, d<sub>OSA</sub> × FL / D (Eq. 5) |
| s | Defocus spot size (scan tab) | Requested illuminated diameter on the sample | User, per scan |
| Δz | defocus (`zp:dfcus`) | Focus-to-sample distance (Eq. 6) | Calculated from s when s is entered; not updated when the energy changes |
| z<sub>adj</sub> | `zpz_adjust` | Manual zone plate offset | User; normally 0 |
| Focus mode | `zp_focus_mode` | OSA (0) or SAMPLE (1) | Scan type |
| FL change with energy | checkbox | Recompute Z<sub>ZP</sub> whenever the energy changes | User |

# <a id="part-b"></a>Part B. Operating guide

<div class="admonition warning" markdown>
<p class="admonition-title"><mark><strong>NOTE – Use with caution</strong></mark></p>

This guide has been adapted from a number of courses and may not reflect best operating procedures for the ambient STXM with the pySTXM software. Use with caution!

</div>


## <a id="b1"></a>B1. Start-of-shift checks

1. Check that the zone plate and OSA settings in pySTXM (A1, D, CsD, Δr, d<sub>OSA</sub>) match the hardware.
2. Tick “FL change with energy”, so that the zone plate follows the energy.
3. Set the defocus spot size to 0, ΔA0 to 0 and, unless you are doing tomography, z<sub>adj</sub> to 0.
4. Set Detector X to 0 for STXM imaging.
5. [If needed] Calibrate the zone plate z axis (section B2).
6. Make a logbook record of the important variables not captured and/or stored by the pySTXM software and/or HFD5 files(see section B7).

## <a id="b2"></a>B2. Calibrate the zone plate z axis

An OSA focus scan sets the zone plate Z position relative to the OSA plane. With the OSA in the first-order focus, the zone plate is one focal length upstream of it, so pySTXM labels that motor position −FL [4]. Appendices D1 and D2 explain what the calibration does and how to check A1.

**When to calibrate.** At the start of each shift (2011 manual [2]), and after any of these: a zone plate or OSA exchange, anything that may have moved the OSA along z, a zone plate motor homing or power loss, or a focus that no longer appears near the expected Coarse Z.

**Steps. [To be updated based on actual microscope flow]**

1. Choose a calibration energy E<sub>cal</sub> within your working energy range, and set the beamline to this energy.
2. Run an OSA scan and centre the pinhole in X and Y.
3. Run an OSA focus scan. This puts the pySTXM is in OSA-focus mode, so it steps the zone plate in z around Z<sub>ZP</sub> = −FL(E<sub>cal</sub>) while scanning the focused OSA edge.
4. Place the cursor at the sharpest edge and press Set Focus (NOTE: not Set Focus to Cursor, section B4). The zone plate motor position is redefined as −FL(E<sub>cal</sub>), and the OSA X, Y are re-zeroed.
5. Return to sample-focus mode. The zone plate moves downstream by A0 + ΔA0, placing the focus that distance beyond the OSA.

**Record** the date, E<sub>cal</sub>, OSA diameter, the A1 in use and the zone plate offset applied by Set Focus. None of these is written to the HDF5 file.

## <a id="b3"></a>B3. Choose A0

Choose A0 as about 80–90% of A0max (Eq. 5) at the lowest energy you will use. Appendix D3 explains the limits and gives an example.

**Steps.**

1. Find the lowest energy E<sub>min</sub> of the measurement, including the first point of any stack.
2. Set the energy to E<sub>min</sub> and read A0max in pySTXM Preferences; pySTXM shows A0max for the current energy only. Or calculate it without changing energy: A0max(E<sub>min</sub>) = d<sub>OSA</sub> × A1 × E<sub>min</sub> / D (Eq. 5).
3. Set A0 to 0.80–0.90 × A0max(E<sub>min</sub>) in Preferences. Setting A0 also resets ΔA0 to 0, and the zone plate moves by the difference.
4. Check that the zone plate-to-OSA gap at E<sub>min</sub>, FL − A0 − ΔA0, is safe. Ask beamline staff for the minimum gap; this guide does not give one.
5. Focus the sample (section B4), using Set Focus to Cursor so that A0 keeps the value just chosen. If the sample was already in focus before A0 was changed, expect Coarse Z to move by the same amount as A0, because Coarse Z − A0 is fixed for a given mount.

## <a id="b4"></a>B4. Focus the sample

A sample focus scan measures how far the sample is from the focal plane; the three Set buttons (Table 7) then remove that offset by moving either the sample or the focus.

**Table 7.** The three focus buttons after a sample focus scan. δ is the focus offset found by the scan (Appendix D4).

| Button | Use when | What moves | Settings changed | Result |
|---|---|---|---|---|
| Set Focus to Cursor | A0 is already where you want it (section B3) | The sample: Coarse Z moves by −δ. The zone plate returns to its calculated position | None; A0 and ΔA0 keep their values | The sample moves onto the focal plane, so it ends up at the chosen working distance A0 from the OSA |
| Set A0 to Cursor | Small corrections, or you want a new A0 | The zone plate only; the sample stays put | A0 ← A0 + δ; ΔA0 ← 0 | The focal plane moves onto the sample; A0 becomes the sample's actual distance from the OSA |
| Set Delta A0 to Cursor | Temporary or local corrections, such as a thicker or tilted region or slow drift | The zone plate only; the sample stays put | ΔA0 ← δ; A0 unchanged | The focal plane moves onto the sample; the correction is held in ΔA0 until A0 is next set |

Set Focus to Cursor always leaves the sample in focus. Set A0 and Set Delta A0 do so only if ΔA0 was zero beforehand, so reset ΔA0 (button on the focus scan tab) before the focus scan [3, 5].

**Cautions.**

- **Set Focus to Cursor** moves the sample by −δ: if δ is positive, the sample moves towards the OSA, so check the clearance first. Coarse Z is a coarse stage, so the move may shift the field of view slightly; re-centre afterwards.
- **Set A0 to Cursor** keeps the field of view, because only the zone plate moves. A large positive correction can push A0 past A0max and bring the zone plate closer to the OSA.
- **Set Delta A0 to Cursor** is cleared whenever A0 is set. It is not recorded, so it cannot be separated from A0 afterwards.

**Steps.**

1. Set the working energy, set the defocus spot size to 0 and reset ΔA0.
2. If the sample is far out of focus, start with Coarse Z at A0 plus the mount offset (400 µm for Si₃N₄ windows, 200 µm for TEM grids [1]) and approach gradually.
3. Run a coarse sample image to find a sharp feature, then a sample focus scan across it.
4. Place the cursor at the sharpest point and press the appropriate Set button.
5. Repeat the focus scan once to confirm that the best focus now lies at the calculated Z<sub>ZP</sub>.

## <a id="b5"></a>B5. Change energy and run stacks

With "FL change with energy" enabled, both an energy change and a defocus setting move only the zone plate; the sample stays where it was focused.

1. Before lowering the energy, check that A0 is still below A0max and that the zone plate-to-OSA gap is safe (section B3).
2. Change the energy. The zone plate moves by −A1 × ΔE. For the example zone plate, going from 410 to 380 eV moves it 145.6 µm downstream, towards the OSA.
3. If a defocus spot size is set, enter it again (section B6).
4. For a stack, choose A0 for the lowest energy. A0 and ΔA0 stay fixed, and pySTXM recomputes Z<sub>ZP</sub> at every energy.
5. The HDF5 file stores the stage positions for the first energy of a stack only, so write down anything that changes during the stack.

## <a id="b6"></a>B6. Ptychography

**Defocus.** Setting a spot size s moves the zone plate upstream by Δz (Eq. 6). The focus then lies Δz upstream of the sample, and the sample sees an annulus of outer diameter s and inner diameter s × CsD / D (0.40 s for the example zone plate).

**Spot size and energy.** pySTXM calculates Δz once, when the spot size is entered, from the energy at that moment [3]. If the energy then changes, Δz stays the same and the spot size changes in proportion to 1/E. From 380 to 420 eV it shrinks by about 10%. Appendix D7 gives the evidence. For a single scan, enter the spot size after setting the energy. For a stack, the spot size at energy E is s × E<sub>s</sub> / E, where E<sub>s</sub> is the energy at which s was entered; use that value in the reconstruction.

Table 8. Defocus Δz (Eq. 6) for three spot sizes and three energies, for the example zone plate (Δr = 25 nm). Δz depends on Δr, but not on D or CsD.

| Spot size s (µm) | Δz at 380 eV (µm) | Δz at 410 eV (µm) | Δz at 600 eV (µm) |
|---|---|---|---|
| 1.0 | 7.66 | 8.27 | 12.10 |
| 1.6 | 12.26 | 13.23 | 19.36 |
| 2.5 | 19.16 | 20.67 | 30.25 |

The distances in Table 8 are 10–25 times the depth of focus of the example zone plate, so the geometric annulus is a good description of the probe on the sample. At small spot sizes it is not: at s = 0.1 µm, Δz only equals the depth of focus.

**Steps (2026 manual [1]).**

1. Focus the sample with the spot size set to 0 (section B4).
2. Move Detector X to about −83000 µm so the beam reaches the camera, and centre the zone plate pattern on the sensor.
3. In the scan tab, choose point-by-point mode and set the defocus spot size (100 nm to 6 µm) with the beamline already at the scan energy.
4. Set the step size to about 20% of the spot size so neighbouring illuminated areas overlap.
5. Set the dwell time to the camera exposure plus about 10 ms.
6. Check that the camera is recording before you start the scan.
7. After the scan, record a dark/background stack with the shutter closed.
8. Compare the number of frames with the number of points, and check the last frame of each line (section A4).
9. Complete the record sheet (section B7).

## <a id="b7"></a>B7. Record by hand

None of these are in the HDF5 file, and the camera TIFF files carry no metadata:

- ☐ Defocus spot size s for each ptychography scan
- ☐ A0 (and ΔA0, if Set Delta A0 to Cursor was used)
- ☐ A1 for the zone plate in use (the zone plate name, D, CsD and Δr are in the HDF5 file)
- ☐ OSA diameter
- ☐ z<sub>adj</sub>, if not zero (tomography)
- ☐ Date, time and energy of the last OSA focus calibration, and the zone plate offset it applied
- ☐ Sample-to-camera distance
- ☐ Camera exposure time, gain mode and binning
- ☐ Which camera image and dark (background) files belong to which scan
- ☐ Any interrupted or aborted ptychography scan, with the number of camera frames actually saved

# <a id="part-c"></a>Part C. Data file and recommendations

## <a id="c1"></a>C1. What the HDF5 file contains

Table 9 lists what is saved.[^1] The most serious omission is the defocus, because it sets the probe that a ptychographic reconstruction starts from.

Table 9. Values needed to interpret a scan.

| Value | Where it is in the HDF5 file | If it is not there |
|---|---|---|
| Zone plate Z, Coarse Z, energy | `entry0/collection/DNM_ZONEPLATE_Z`, `DNM_COARSE_Z`, `DNM_ENERGY` (readbacks); add `_user_setpoint` for the setpoints | — |
| Zone plate name, D, CsD, Δr | `entry0/instrument/zoneplate`; units are generic lengths (µm for D and CsD, nm for Δr) | — |
| Commanded scan grid | `entry0/control/dnm_sample_x` and `dnm_sample_y` | — |
| Sample position at each point | Not saved | Cannot be recovered |
| A1 | Not saved | Beamline configuration file [6] |
| FL | Not saved | A1 × E |
| A0 + ΔA0 | Not saved | FL + Z<sub>ZP</sub> of an in-focus scan |
| A0 and ΔA0 separately | Not saved | Cannot be recovered |
| Defocus (s, Δz) | Not saved | Record by hand, or see Appendix D6 |
| OSA diameter, z<sub>adj</sub> | Not saved | Record by hand |
| Sample-to-camera distance, camera settings | Not saved | Record by hand |
| Camera frames and dark frames | Not saved (separate TIFF files) | Record which files belong to the scan |

Each value is a single snapshot taken at the start of the scan, so the HDF5 file never records how the zone plate moved during an energy stack.

pySTXM does not compare setpoints with readbacks for the z stages or the energy. In session SM-261104 they differed by up to 2 µm (zone plate Z), 0.3 µm (Coarse Z) and 5 meV (energy) [9].

**Actual sample X/Y positions in ptychography scans.** pySTXM does not record where the sample actually was at each scan point [11].

- The E-712 runs the scan from a stored waveform and triggers the camera directly (section A4). pySTXM records the detectors at each point, but no position.
- The HDF5 sample positions are therefore the commanded grid (`sample_x`, `sample_y`, `dnm_sample_x/y`), plus one readback taken before the scan (`instrument/sample_x/data` repeats that one value at every point).
- `instrument/dnm_sample_x/data` and `dnm_sample_y/data` look like measured positions, but are the commanded grid. The Y values are in the wrong order, and neither list has the right length unless the scan is square.
- In a stack the fine stages return to the start for each energy and repeat the same grid. The readback and the zone plate Z are taken only once, for the first energy.
- The camera frames carry no positions; frame n is matched to a point only by trigger order.

**Consequences of not recording positions, most important first.**

- **Frame-to-position assignment.** One missed or extra camera trigger shifts every later frame by a whole step. Position refinement cannot recover from this, nothing in the files shows it, and the rest of the reconstruction is corrupted.
- **Positions within a scan.** The reconstruction depends on where each point lies relative to the others. Errors blur the image, add grid artifacts and lower the resolution. An error in step size or grid angle also makes lengths wrong. The fine stages are held in position by feedback from the interferometer, so the positions should be good, but without a record this cannot be checked. PyNX can correct small random errors. pyPIE cannot, so its result is only as good as the commanded grid.
- **Registration between energies.** Sample drift between energies is not recorded, so the images must be aligned from the data alone. Residual misalignment mixes the spectra of neighbouring materials and gives false chemical contrast at edges. Alignment is weakest across absorption edges, where the contrast can reverse, and on samples with few features.
- **Position between scans and sessions.** Tomography, mosaics, returning to a region and correlation with other microscopes need absolute positions, which cannot be fully recovered afterwards. For a single image, an absolute offset moves the image and changes nothing else.
- **Reporting.** Position accuracy cannot be stated in a publication or checked against refined positions.

## <a id="c2"></a>C2. Software recommendations for pySTXM

Items 1–5 matter most. The scientific consequence follows each item. Most of the values already exist in pySTXM or EPICS and only need adding to the HDF5 file.

1. **Highest priority**: save the defocus spot size s and the resulting Δz (`DNM_BEAM_DEFOCUS`) in the HDF5 file. Without it, the probe size and propagation distance for the reconstruction are unknown, and a wrong starting probe slows or prevents convergence.
2. **Second highest priority**: save A0 and ΔA0 (`DNM_A0`, `DNM_DELTA_A0`) for every scan in the HDF5 file. Without them, the defocus cannot be checked from Z<sub>ZP</sub>, and OSA clipping of the cone cannot be detected.
3. Save the camera frame number, a trigger count or a timestamp at every point, so that the frame-to-position mapping can be checked. Without it, a missed or extra trigger silently assigns every later frame to the wrong position.
4. Save the sample position (`DNM_SAMPLE_X`, `DNM_SAMPLE_Y`) at every point. This gives the reconstruction its actual starting grid, and lets refined positions be checked.
5. Recalculate Δz whenever the energy changes. At present the spot size, and so the probe, changes through an energy stack, which can appear as false spectral features.
6. Save the position error (readback minus commanded position) at each trigger. This bounds the position error in every diffraction pattern.
7. Save the tabulated A1 for the zone plate in use. The zone plate name, D, CsD and Δr are already in `instrument/zoneplate` (with generic length units), but A1, which sets the focal length, is not. An error in A1 shifts the focus progressively with energy and cannot be detected from the file.
8. Save the OSA diameter and A0max. With A0 and ΔA0 (item 2), they show whether the OSA clipped the first-order cone, which changes the probe.
9. Save z<sub>adj</sub> (`zpz_adjust`) and the focus mode (OSA or sample). An unrecorded z<sub>adj</sub> shifts the focus without a trace.
10. Save the date, energy and zone plate offset of the last OSA focus calibration. The calibration sets the z zero; without it, a calibration drift cannot be told apart from a change in the sample.
11. Save the pySTXM git commit hash with the version string. The `pystxm_version` attribute gives only the release and branch (for example pyStxm 0.2.24, master); the commit field (`APP.COMMIT`) exists but is commented out of the version line in `stxmMain.py`. Without it, a result cannot be tied to the exact code that placed the optics and wrote the file.
12. For energy stacks, save Z<sub>ZP</sub> and Δz at every energy, not only the first. The focus and probe size can then be verified at each energy; an error here changes the probe across the stack and appears as false spectral features.
13. For ptychography scans, save the sample-to-camera distance and the camera settings, and link the camera image and dark files to the scan. The sample-to-camera distance sets the reconstruction pixel size, and so every length in the image; linked dark files let the background subtraction be checked.
14. Take the start/end device readout for every image of a stack, not only the first energy. Drift between energies is then measured rather than inferred from image registration.
15. Fix or remove `instrument/dnm_sample_x/y`: they are the commanded grid, with Y in the wrong order, and software that reads them as measured positions uses wrong values.
16. Make Set A0 to Cursor and Set Delta A0 to Cursor take an existing ΔA0 into account [5]. At present, the focus is then wrong by the old ΔA0.
17. Mark or prevent the frame taken at each row change. The last frame of a line can mix two positions (section A4), which corrupts a reconstruction that uses it.

# <a id="references"></a>References

Bracketed numbers in the text, such as [1], refer to this list. Links to the pySTXM source point to the commit that was read.

1. Jian Wang, CLS ambient STXM & ptychography short operation manual (2026-06-08), <https://sm.lightsource.ca/media/uploads/cls-ambient-stxm&ptychography-operation-manual-20260608.pdf>
2. 10ID-1 CLS SM beamline manual (13 June 2011), sections 5.3, 6.1, 6.4 and Appendix D, <https://sm.lightsource.ca/media/uploads/110613_sm_beamlinemanual-jjd.pdf>
3. pyStxm source, Canadian Light Source, <https://github.com/Canadian-Light-Source/pyStxm> (master, commit c00fd9f1 of 2026-11-06, read 2026-11-07): [`bcm/devices/sim/energy_dev.py`](https://github.com/Canadian-Light-Source/pyStxm/blob/c00fd9f1/bcm/devices/sim/energy_dev.py) and [`cls/appWidgets/focus_class.py`](https://github.com/Canadian-Light-Source/pyStxm/blob/c00fd9f1/cls/appWidgets/focus_class.py) (zone plate equation, FL, defocus, A0max, A0 limits)
4. pyStxm source: [`cls/applications/pyStxm/bl_configs/base_scan_plugins/osa_focus_scan/osa_focus_scan.py`](https://github.com/Canadian-Light-Source/pyStxm/blob/c00fd9f1/cls/applications/pyStxm/bl_configs/base_scan_plugins/osa_focus_scan/osa_focus_scan.py) (OSA focus calibration)
5. pyStxm source: [`cls/applications/pyStxm/bl_configs/base_scan_plugins/focus_scan/focus_scan.py`](https://github.com/Canadian-Light-Source/pyStxm/blob/c00fd9f1/cls/applications/pyStxm/bl_configs/base_scan_plugins/focus_scan/focus_scan.py) (Set Focus, Set A0 and Set Delta A0 to Cursor)
6. pyStxm source: [`cls/applications/pyStxm/bl_configs/amb_bl10ID1/amb_bl10ID1.ini`](https://github.com/Canadian-Light-Source/pyStxm/blob/c00fd9f1/cls/applications/pyStxm/bl_configs/amb_bl10ID1/amb_bl10ID1.ini) (zone plate A1 values, OSA diameters)
7. Russ Berg, pyStxm documentation, Canadian Light Source, <https://canadian-light-source.github.io/pyStxm/>
8. Tucsen Dhyana 95V2 camera specification: Gpixel GSENSE400BSI sensor, 2048 × 2048, 11 µm pixels, <https://www.tucsen.com/uploads/Dhyana-95-V2-Specifications-20260526.pdf>
9. Session SM-261104 data (2026-11-04): HDF5 files A261104117–A261104139 and the A261104121 and A261104131 diffraction TIFFs. No public URL.
10. PyPIE v3.5.1 source, `PyPIE_main.py` (spot size to probe propagation, `d_sd` definition). No public URL.
11. pyStxm source (master, read 2026-11-23): [`cls/applications/pyStxm/bl_configs/base_scan_plugins/fine_image_scans/SampleFineImageWithE712WavegenScan.py`](https://github.com/Canadian-Light-Source/pyStxm/blob/master/cls/applications/pyStxm/bl_configs/base_scan_plugins/fine_image_scans/SampleFineImageWithE712WavegenScan.py), and `e712.py` and `e712_defines.py` in [`bcm/devices/ophyd/e712_wavegen`](https://github.com/Canadian-Light-Source/pyStxm/tree/master/bcm/devices/ophyd/e712_wavegen) (waveform scans and triggers)
12. PyNX documentation, pynx-ptycho-cxi script, <https://pynx.esrf.fr/en/latest/scripts/pynx-ptycho-cxi.html> (read 2026-11-23)
13. Ambient STXM coordinate map (2026-11-13) and its notes, `README.txt` and `bgsub/pypie_notes.txt` in `2611-SiN-standard-ptycho/A261104131_pySTXM2PyNX`. No public URL; to be folded into this guide. The stage directions are from the STXM manual, Fig. B2

# <a id="appendix-d"></a>Appendix D. Reasons behind the steps

## <a id="d1"></a>D1. What the z calibration does

**At E<sub>cal</sub>, the focus** is at the OSA plane, even if the value of A1 is wrong, to within the accuracy of finding the sharpest edge. At other energies, pySTXM uses A1 to work out how far to move the zone plate. If A1 is wrong, the focus drifts from its expected position as the energy changes, and the sample goes out of focus. The error is (A1,true − A1) × (E − E<sub>cal</sub>), where a positive value is downstream. It is zero at E<sub>cal</sub> and grows with the distance in energy from it. If the sample has since been refocused at another energy, use that energy in place of E<sub>cal</sub>.

## <a id="d2"></a>D2. Measuring or checking A1

Keep the sample still, and measure where the zone plate has to be to focus it at several energies. Because the focal length is A1 × E, the in-focus zone plate position plotted against energy is a straight line with slope −A1. Compare this with the A1 that pySTXM is using.

Use at least three energies spread as widely as practical, with the same sharp feature at each. Run a sample focus scan at each energy and read the in-focus Z<sub>ZP</sub> from the cursor. Do not press Set Focus to Cursor between scans, because it moves the sample, and do not repeat the OSA focus calibration, because it redefines the zone plate axis. A1 measured this way depends on the beamline energy calibration.

## <a id="d3"></a>D3. Limits on A0

For the example configuration, A0max ≈ 1.2 × E (µm, with E in eV).

- **Upper: OSA clipping.** Above A0max the first-order cone is wider than the pinhole at the OSA plane, and the OSA clips it. A0max scales with E, so the lowest energy sets the limit. The 2026 manual [1] asks for 80–90% of A0max; the 2011 manual [2] asked for a value within about 100 µm of A0max.
- **Lower: working distance.** A0 is the OSA-to-sample distance once focused. Too small a value brings the sample frame towards the OSA. pySTXM refuses A0 below 100 µm [3].
- **Zone plate clearance.** The zone plate-to-OSA gap is FL − A0 − ΔA0 (plus Δz when defocused). It is smallest at the lowest energy, so check it before stepping down in energy with A0 unchanged.

**Example.** At 410 eV with the example zone plate and a 60 µm OSA, A0max is 497.6 µm (Table 2), so A0 = 440 µm (0.88 × A0max) is a good choice if 410 eV is the lowest energy. The zone plate then sits FL − A0 = 1550.4 µm upstream of the OSA. Increasing A0 moves the zone plate downstream by the same amount, and Set Focus to Cursor then moves Coarse Z by that amount to refocus.

## <a id="d4"></a>D4. The focus scan

pySTXM steps the zone plate through a range of Z<sub>ZP</sub> while scanning a line across the sample, producing an image of position against Z<sub>ZP</sub>. The user adjusts the cursor to mark the sharpest point, Z<sub>best</sub>. pySTXM then computes the focus offset relative to the calculated in-focus position [3, 5]:

$$
\delta = Z_\mathrm{best} - \left[-\left(FL - (A_0 + \Delta A_0)\right)\right] \qquad (11)
$$

A negative δ means the zone plate had to move upstream, so the sample lies upstream of the focal plane. This calculation ignores Δz and z<sub>adj</sub>, so run focus scans with the defocus spot size set to zero. (Here δ is the focus offset, not the spot size of Eq. 3.)

## <a id="d5"></a>D5. Sample thickness and mounting

- **Depth of focus.** For the example zone plate it is 0.8 µm at 410 eV (Eq. 4) and 1.2 µm at 600 eV (Table 5). In a sample thicker than this only one depth is sharp, so focus on the layer or feature of interest.
- **Membrane versus frame.** Si₃N₄ membranes (tens to a few hundred nm) barely move the focal plane. Which face of the window frame the sample sits on matters far more: the frame is a few hundred µm thick, and the in-focus Coarse Z shifts by that much. This is why the manual gives different starting points for windows (A0 + 400 µm) and TEM grids (A0 + 200 µm) [1].
- **Changing samples.** After moving to a sample on a different mount or window, refocus with Set Focus to Cursor so A0 keeps its chosen value. Expect Coarse Z to change by up to the frame thickness.
- **Height variations within one sample.** For tilt, wrinkled membranes or thick particles, correct locally with Set Delta A0 to Cursor, and reset ΔA0 before moving to another region.

## <a id="d6"></a>D6. Working out the defocus afterwards

The defocus cannot be worked out from a single HDF5 file. The recorded zone plate position depends on both A0 and Δz, and neither is saved. A scan defocused by Δz gives the same Z<sub>ZP</sub> as an in-focus scan with A0 smaller by Δz. To recover Δz, and thus the spot size, you need an in-focus scan taken with the same A0 (and ΔA0). Comparing the two, after allowing for any energy difference, gives Δz. Without such a scan, the spot size has to come from the logbook.

With the in-focus scan, Δz = (FL + Z<sub>ZP</sub>)in focus − (FL + Z<sub>ZP</sub>)defocused, and s = 1239.8 × Δz / (Δr × E).

## <a id="d7"></a>D7. Evidence that Δz is not updated with energy

Compared with the in-focus scan 136 (410 eV), scans 137 (390 eV) and 138 (380 eV) both have Δz = 8.26 µm, the value for s = 1 µm at 410 eV [9]. If Δz had been updated, it would be 7.86 µm and 7.66 µm. In the source, Δz is set only when the spot size is entered [3].

# <a id="appendix-e"></a>Appendix E. Evidence for the camera orientation

The evidence so far comes from one scan (A261104131, 500 eV) across the curved edge of a SiN membrane [13]. PyNX reconstructed it (Appendix F) in all eight orientations a frame can have: four rotations, each with or without a mirror. LLK is the misfit reported by PyNX; lower is better.

Table 10. What each part of the camera orientation rests on. Entries E1–E5 are cited in Table 4. Only E4 is documented; all others are inferred from reconstructions of one scan and have not been verified at the microscope.

| | Statement | Evidence | Strength | Test to settle it |
|---|---|---|---|---|
| E1 | Stage x follows the camera row index, and stage y the column index | In the four orientations that keep the axes, the reconstructed phase follows the absorption at the edge; in the four that exchange them, it does not. The edge also scatters in a streak whose direction follows the edge. The fit (LLK) mostly agrees, but one orientation that keeps the axes fits worse than all four that exchange them, so LLK alone does not settle this | Firm; inferred, not verified | Camera mounting (below) |
| E2 | No mirror: row index towards −x and column index towards +y, not one of them reversed | Reversing x alone fits clearly worse (LLK 0.63, against 0.545). Reversing y alone fits only slightly worse (0.58); that difference is smaller than the largest scatter between repeat runs (0.065) | x direction: supported. y direction: marginal. Inferred, not verified | Shadow test (below) |
| E3 | No 180° rotation: not both directions reversed | The two choices fit equally well. In the one adopted, the membrane retards the phase (by about 0.87 rad), the sign expected from the tabulated constants of Si₃N₄. In the other, the sign is reversed | Rests on the phase sign in one sample; inferred, not verified | Shadow test; camera mounting (below) |
| E4 | Positions are the stage coordinates | STXM manual, Fig. B2 | Confirmed (documented) | — |
| E5 | Camera rotation of a few degrees | The streak is at 81°, where about 87° is expected | Open | Camera tilt (below) |
| E6 | Side of the focus | The fits put the focus 8.5 µm from the sample, on either side. pySTXM places it upstream (section B6) | Open in the data | Side of the focus (below) |

**How to settle the open points.** Each test below needs only the camera and the stage, with no reconstruction.

- **Camera mounting.** Note or photograph how the camera is mounted, looking downstream. Find in the Tucsen or Mosaic documentation which corner of the sensor is pixel (0, 0), and whether Mosaic flips the image when it saves it. This predicts the frame orientation in steps of 90°, including any mirror, but not a small tilt.
- **Shadow test (mirror and 180°).** With a defocused probe, the bright disc on the camera holds a shadow of the sample, magnified about d/Δz times (about 16 000 times for d = 130 mm and Δz = 8.3 µm). With the focus upstream of the sample, the shadow is upright: a feature moves across the camera the same way as the holder, left for a +x step and down for a +y step, looking downstream. Move the stage in small steps in +x and then in +y, and note which way a sharp feature moves in the raw frame. Consecutive frames of an existing scan can be used in the same way.
- **Camera tilt.** In the same test, the direction in which the feature moves for a pure x step gives the angle between the camera rows and stage x.
- **Side of the focus.** Repeat the shadow test with a larger spot size. If the focus is upstream of the sample, the shadow shrinks as Δz grows. If it is downstream, the shadow grows and its motion reverses.

# <a id="appendix-f"></a>Appendix F. Reconstruction with PyNX and pyPIE

Part A describes the scan and the camera frame looking downstream (sections A4 and A5). This appendix gives what each reconstruction program needs.

**PyNX.** Flip the rows of each raw frame and then transpose it: `raw[::-1, :].T`. This turns the stored frame 90° clockwise (Figure F1). Set the positions to x = +column × step and y = +row × step. Do not use `--detector_orientation`: in PyNX 2026.2b0 only the last of its operations takes effect, so it cannot produce this orientation. Displayed with row 0 at the top, the object has +x right and +y up, as in pySTXM [13]. For a stack of frames, apply the same operation to the last two axes: `raw[:, ::-1, :].transpose(0, 2, 1)`.

![Figure F1. PyNX input frame](media/figureF1-pynx-frame.png)

Figure F1. The PyNX input frame: the stored frame (Figure 4a) turned 90° clockwise. In Python, `raw[::-1, :].T` reverses the order of the rows, then swaps rows and columns. +qx points right and +qy down; the black square is stored pixel (0, 0).

**pyPIE.** With the Dhyana camera setting, pyPIE rotates the frames itself, so load them as stored. It shows the column centre before the row centre. Use binning 1, because a higher value keeps only the centre of the crop. In the one test so far, the amplitude matched pySTXM but the sign of the phase was reversed [13], so check the phase against a material of known sign.

**Parameters for reconstruction.** Table F1 lists the inputs that pyPIE [10] and PyNX [12] need. pyPIE takes the spot size and calculates Δz from it as in Eq. (6), so enter the spot size at the scan energy; PyNX takes Δz itself. PyNX can refine the scan positions, but its script has no documented input for the central stop. pyPIE has an input for the central stop, but cannot refine positions.

Table F1. Inputs for reconstruction with pyPIE and PyNX (`pynx-ptycho-cxi` script). Units are in brackets.

| Quantity | In the HDF5 file | pyPIE [10] | PyNX [12] |
|---|---|---|---|
| Photon energy | Yes | Energy (eV) | `--nrj` (keV) |
| Zone plate diameter D and focal length FL | D: yes. FL: no (A1 × E) | `d_zp` (µm); FL calculated from D, Δr and E | `--probe focus,D/2,FL` (m) |
| Outermost zone width Δr | Yes | `delta_r` (nm) | Not used |
| Central stop CsD | Yes | `d_zp_in` (µm) | No documented input; use a saved probe (`--load_probe`) |
| Defocus | No | Spot size s at the scan energy (µm) | `--defocus` Δz (m), positive: the sample is downstream of the focus |
| Sample-to-camera distance | No | `d_sd` (mm) | `--detector_distance` (m) |
| Camera pixel size | No (11 µm [8]) | CCD pixel (µm) | `--pixel_size` (m) |
| Scan positions | Commanded grid only | Step size (µm) and number of points | List of x, y in the data file (m); refine with `position=N` |
| Dark frames | No (separate TIFF) | Background files | `--dark` |

**What a reconstruction can check.** A reconstruction tests only whether the scan and the camera agree (Figure F2). Flipping only one of them makes the frames disagree with their positions, and the fit is poor. Flipping both the same way fits well but gives a mirror image (expected; not yet tested). Turning the camera 180° also fits well, because a pattern turned 180° is that of the same object with its phase sign reversed; Appendix E uses the expected phase sign of Si₃N₄ to choose between the two.

![Figure F2. What the reconstruction gives](media/figureF2-reconstruction-outcomes.png)

Figure F2. What the reconstruction gives for each combination of scan direction and camera orientation (schematic, using the object of Figure 5).

[^1]: pyStxm 0.2.24, the version recorded in the `pystxm_version` attribute of the HDF5 file. The source was read at GitHub master, commit c00fd9f of 2026-11-06 [3].
