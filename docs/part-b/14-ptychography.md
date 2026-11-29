# 14. Ptychography

**Defocus.** Setting a spot size s moves the zone plate upstream by Δz (Eq. 6). The focus then lies Δz upstream of the sample, and the sample sees an annulus of outer diameter s and inner diameter s × CsD / D (0.40 s for the example zone plate).

**Spot size and energy.** pySTXM calculates Δz once, when the spot size is entered, from the energy at that moment [3]. If the energy then changes, Δz stays the same and the spot size changes in proportion to 1/E. From 380 to 420 eV it shrinks by about 10%. Appendix A7 gives the evidence. For a single scan, enter the spot size after setting the energy. For a stack, the spot size at energy E is s × E_s / E, where E_s is the energy at which s was entered; use that value in the reconstruction.

Table 8. Defocus Δz (Eq. 6) for three spot sizes and three energies, for the example zone plate (Δr = 25 nm). Δz depends on Δr, but not on D or CsD.

| Spot size s (µm) | Δz at 380 eV (µm) | Δz at 410 eV (µm) | Δz at 600 eV (µm) |
|---|---|---|---|
| 1.0 | 7.66 | 8.27 | 12.10 |
| 1.6 | 12.26 | 13.23 | 19.36 |
| 2.5 | 19.16 | 20.67 | 30.25 |

The distances in Table 8 are 10–25 times the depth of focus of the example zone plate, so the geometric annulus is a good description of the probe on the sample. At small spot sizes it is not: at s = 0.1 µm, Δz only equals the depth of focus.

**Steps (2026 manual [1]).**

1. Focus the sample with the spot size set to 0 (section 12).
2. Move Detector X to about −83000 µm so the beam reaches the camera, and centre the zone plate pattern on the sensor.
3. In the scan tab, choose point-by-point mode and set the defocus spot size (100 nm to 6 µm) with the beamline already at the scan energy.
4. Set the step size to about 20% of the spot size so neighbouring illuminated areas overlap.
5. Set the dwell time to the camera exposure plus about 10 ms.
6. Check that the camera is recording before you start the scan.
7. After the scan, record a dark/background stack with the shutter closed.
8. Compare the number of frames with the number of points, and check the last frame of each line (section 5).
9. Complete the record sheet (section 15).
