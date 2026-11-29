# 16. What the HDF5 file contains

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
| A0 + ΔA0 | Not saved | FL + Z_ZP of an in-focus scan |
| A0 and ΔA0 separately | Not saved | Cannot be recovered |
| Defocus (s, Δz) | Not saved | Record by hand, or see Appendix A6 |
| OSA diameter, z_adj | Not saved | Record by hand |
| Sample-to-camera distance, camera settings | Not saved | Record by hand |
| Camera frames and dark frames | Not saved (separate TIFF files) | Record which files belong to the scan |

Each value is a single snapshot taken at the start of the scan, so the HDF5 file never records how the zone plate moved during an energy stack.

pySTXM does not compare setpoints with readbacks for the z stages or the energy. In session SM-261104 they differed by up to 2 µm (zone plate Z), 0.3 µm (Coarse Z) and 5 meV (energy) [9].

**Actual sample X/Y positions in ptychography scans.** pySTXM does not record where the sample actually was at each scan point [11].

- The E-712 runs the scan from a stored waveform and triggers the camera directly (section 5). pySTXM records the detectors at each point, but no position.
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

[^1]: pyStxm 0.2.24, the version recorded in the pystxm_version attribute of the HDF5 file. The source was read at GitHub master, commit c00fd9f of 2026-11-06 [3].
