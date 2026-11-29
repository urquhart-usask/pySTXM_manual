# 17. Software recommendations for pySTXM

Items 1–5 matter most. The scientific consequence follows each item. Most of the values already exist in pySTXM or EPICS and only need adding to the HDF5 file.

1. **Highest priority**: save the defocus spot size s and the resulting Δz (`DNM_BEAM_DEFOCUS`) in the HDF5 file. Without it, the probe size and propagation distance for the reconstruction are unknown, and a wrong starting probe slows or prevents convergence.
2. **Second highest priority**: save A0 and ΔA0 (`DNM_A0`, `DNM_DELTA_A0`) for every scan in the HDF5 file. Without them, the defocus cannot be checked from Z_ZP, and OSA clipping of the cone cannot be detected.
3. Save the camera frame number, a trigger count or a timestamp at every point, so that the frame-to-position mapping can be checked. Without it, a missed or extra trigger silently assigns every later frame to the wrong position.
4. Save the sample position (`DNM_SAMPLE_X`, `DNM_SAMPLE_Y`) at every point. This gives the reconstruction its actual starting grid, and lets refined positions be checked.
5. Recalculate Δz whenever the energy changes. At present the spot size, and so the probe, changes through an energy stack, which can appear as false spectral features.
6. Save the position error (readback minus commanded position) at each trigger. This bounds the position error in every diffraction pattern.
7. Save the tabulated A1 for the zone plate in use. The zone plate name, D, CsD and Δr are already in `instrument/zoneplate` (with generic length units), but A1, which sets the focal length, is not. An error in A1 shifts the focus progressively with energy and cannot be detected from the file.
8. Save the OSA diameter and A0max. With A0 and ΔA0 (item 2), they show whether the OSA clipped the first-order cone, which changes the probe.
9. Save z_adj (`zpz_adjust`) and the focus mode (OSA or sample). An unrecorded z_adj shifts the focus without a trace.
10. Save the date, energy and zone plate offset of the last OSA focus calibration. The calibration sets the z zero; without it, a calibration drift cannot be told apart from a change in the sample.
11. Save the pySTXM git commit hash with the version string. The `pystxm_version` attribute gives only the release and branch (for example pyStxm 0.2.24, master); the commit field (`APP.COMMIT`) exists but is commented out of the version line in `stxmMain.py`. Without it, a result cannot be tied to the exact code that placed the optics and wrote the file.
12. For energy stacks, save Z_ZP and Δz at every energy, not only the first. The focus and probe size can then be verified at each energy; an error here changes the probe across the stack and appears as false spectral features.
13. For ptychography scans, save the sample-to-camera distance and the camera settings, and link the camera image and dark files to the scan. The sample-to-camera distance sets the reconstruction pixel size, and so every length in the image; linked dark files let the background subtraction be checked.
14. Take the start/end device readout for every image of a stack, not only the first energy. Drift between energies is then measured rather than inferred from image registration.
15. Fix or remove `instrument/dnm_sample_x/y`: they are the commanded grid, with Y in the wrong order, and software that reads them as measured positions uses wrong values.
16. Make Set A0 to Cursor and Set Delta A0 to Cursor take an existing ΔA0 into account [5]. At present, the focus is then wrong by the old ΔA0.
17. Mark or prevent the frame taken at each row change. The last frame of a line can mix two positions (section 5), which corrupts a reconstruction that uses it.
