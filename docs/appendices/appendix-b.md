# Appendix B. Evidence for the camera orientation

The evidence so far comes from one scan (A261104131, 500 eV) across the curved edge of a SiN membrane [13]. PyNX reconstructed it in all eight orientations a frame can have: four rotations, each with or without a mirror. LLK is the misfit reported by PyNX; lower is better.

Table 10. What each part of the camera orientation rests on.

| Statement | Evidence | Strength |
|---|---|---|
| Stage x follows the camera row index, and stage y the column index | In the four orientations that keep the axes, the reconstructed phase follows the absorption at the edge; in the four that exchange them, it does not. The edge also scatters in a streak whose direction follows the edge. The fit (LLK) mostly agrees, but one orientation that keeps the axes fits worse than all four that exchange them, so LLK alone does not settle this | Firm |
| Mirror (one axis reversed) | Reversing x alone fits clearly worse (LLK 0.63, against 0.545). Reversing y alone fits only slightly worse (0.58); that difference is smaller than the largest scatter between repeat runs (0.065) | Marginal |
| Rotation by 180° | The two choices fit equally well. In the one adopted, the membrane retards the phase (by about 0.87 rad), the sign expected from the tabulated constants of Si₃N₄. In the other, the sign is reversed | Good, but from one sample |
| Positions are the stage coordinates | STXM manual, Fig. B2 | Confirmed |
| Camera rotation of a few degrees | The streak is at 81°, where about 87° is expected | Open |
| Side of the focus | The fits put the focus 8.5 µm from the sample, on either side. pySTXM places it upstream (section 14) | Open in the data |

**How to settle the open points.** Each test below needs only the camera and the stage, with no reconstruction.

- **Camera mounting.** Note or photograph how the camera is mounted, looking downstream. Find in the Tucsen or Mosaic documentation which corner of the sensor is pixel (0, 0), and whether Mosaic flips the image when it saves it. This predicts the frame orientation in steps of 90°, including any mirror, but not a small tilt.
- **Shadow test (mirror and 180°).** With a defocused probe, the bright disc on the camera holds a shadow of the sample, magnified about d/Δz times (about 16 000 times for d = 130 mm and Δz = 8.3 µm). With the focus upstream of the sample, the shadow is upright: a feature moves across the camera the same way as the holder, left for a +x step and down for a +y step, looking downstream. Move the stage in small steps in +x and then in +y, and note which way a sharp feature moves in the raw frame. Consecutive frames of an existing scan can be used in the same way.
- **Camera tilt.** In the same test, the direction in which the feature moves for a pure x step gives the angle between the camera rows and stage x.
- **Side of the focus.** Repeat the shadow test with a larger spot size. If the focus is upstream of the sample, the shadow shrinks as Δz grows. If it is downstream, the shadow grows and its motion reverses.
