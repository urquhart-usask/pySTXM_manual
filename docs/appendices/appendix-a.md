# Appendix A. Reasons behind the steps

## A1. What the z calibration does

**At E_cal, the focus** is at the OSA plane, even if the value of A1 is wrong, to within the accuracy of finding the sharpest edge. At other energies, pySTXM uses A1 to work out how far to move the zone plate. If A1 is wrong, the focus drifts from its expected position as the energy changes, and the sample goes out of focus. The error is (A1,true − A1) × (E − E_cal), where a positive value is downstream. It is zero at E_cal and grows with the distance in energy from it. If the sample has since been refocused at another energy, use that energy in place of E_cal.

## A2. Measuring or checking A1

Keep the sample still, and measure where the zone plate has to be to focus it at several energies. Because the focal length is A1 × E, the in-focus zone plate position plotted against energy is a straight line with slope −A1. Compare this with the A1 that pySTXM is using.

Use at least three energies spread as widely as practical, with the same sharp feature at each. Run a sample focus scan at each energy and read the in-focus Z_ZP from the cursor. Do not press Set Focus to Cursor between scans, because it moves the sample, and do not repeat the OSA focus calibration, because it redefines the zone plate axis. A1 measured this way depends on the beamline energy calibration.

## A3. Limits on A0

For the example configuration, A0max ≈ 1.2 × E (µm, with E in eV).

- **Upper: OSA clipping.** Above A0max the first-order cone is wider than the pinhole at the OSA plane, and the OSA clips it. A0max scales with E, so the lowest energy sets the limit. The 2026 manual [1] asks for 80–90% of A0max; the 2011 manual [2] asked for a value within about 100 µm of A0max.
- **Lower: working distance.** A0 is the OSA-to-sample distance once focused. Too small a value brings the sample frame towards the OSA. pySTXM refuses A0 below 100 µm [3].
- **Zone plate clearance.** The zone plate-to-OSA gap is FL − A0 − ΔA0 (plus Δz when defocused). It is smallest at the lowest energy, so check it before stepping down in energy with A0 unchanged.

**Example.** At 410 eV with the example zone plate and a 60 µm OSA, A0max is 497.6 µm (Table 2), so A0 = 440 µm (0.88 × A0max) is a good choice if 410 eV is the lowest energy. The zone plate then sits FL − A0 = 1550.4 µm upstream of the OSA. Changing A0 from 368.7 µm (Table 2) to 440 µm moves the zone plate 71.3 µm downstream, and Set Focus to Cursor then moves Coarse Z by the same amount to refocus.

## A4. The focus scan

pySTXM steps the zone plate through a range of Z_ZP while scanning a line across the sample, producing an image of position against Z_ZP. The user adjusts the cursor to mark the sharpest point, Z_best. pySTXM then computes the focus offset relative to the calculated in-focus position [3, 5]:

$$δ={Z}_{\mathrm{best}}-\left[ -\left( FL-\left( {A}_{0}+Δ{A}_{0} \right) \right) \right] \tag{11}$$

A negative δ means the zone plate had to move upstream, so the sample lies upstream of the focal plane. This calculation ignores Δz and z_adj, so run focus scans with the defocus spot size set to zero. (Here δ is the focus offset, not the spot size of Eq. 3.)

## A5. Sample thickness and mounting

- **Depth of focus.** For the example zone plate it is 0.8 µm at 410 eV and 1.2 µm at 600 eV (Table 5). In a sample thicker than this only one depth is sharp, so focus on the layer or feature of interest.
- **Membrane versus frame.** Si₃N₄ membranes (tens to a few hundred nm) barely move the focal plane. Which face of the window frame the sample sits on matters far more: the frame is a few hundred µm thick, and the in-focus Coarse Z shifts by that much. This is why the manual gives different starting points for windows (A0 + 400 µm) and TEM grids (A0 + 200 µm) [1].
- **Changing samples.** After moving to a sample on a different mount or window, refocus with Set Focus to Cursor so A0 keeps its chosen value. Expect Coarse Z to change by up to the frame thickness.
- **Height variations within one sample.** For tilt, wrinkled membranes or thick particles, correct locally with Set Delta A0 to Cursor, and reset ΔA0 before moving to another region.

## A6. Working out the defocus afterwards

The defocus cannot be worked out from a single HDF5 file. The recorded zone plate position depends on both A0 and Δz, and neither is saved. A scan defocused by Δz gives the same Z_ZP as an in-focus scan with A0 smaller by Δz. To recover Δz, and thus the spot size, you need an in-focus scan taken with the same A0 (and ΔA0). Comparing the two, after allowing for any energy difference, gives Δz. Without such a scan, the spot size has to come from the logbook.

With the in-focus scan, Δz = (FL + Z_ZP)in focus − (FL + Z_ZP)defocused, and s = 1239.8 × Δz / (Δr × E).

## A7. Evidence that Δz is not updated with energy

Compared with the in-focus scan 136 (410 eV), scans 137 (390 eV) and 138 (380 eV) both have Δz = 8.26 µm, the value for s = 1 µm at 410 eV [9]. If Δz had been updated, it would be 7.86 µm and 7.66 µm. In the source, Δz is set only when the spot size is entered [3].
