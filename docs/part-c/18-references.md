# 18. References

Bracketed numbers in the text, such as [1], refer to this list.

1. CLS ambient STXM & ptychography short operation manual (2026-06-08)
2. 10ID-1 CLS SM beamline manual (13 June 2011), sections 5.3, 6.1, 6.4 and Appendix D
3. pyStxm source, Canadian Light Source (https://github.com/Canadian-Light-Source/pyStxm, master, commit c00fd9f1 of 2026-11-06, read 2026-11-07): `bcm/devices/sim/energy_dev.py` and `cls/appWidgets/focus_class.py` (zone plate equation, FL, defocus, A0max, A0 limits)
4. pyStxm source: `cls/applications/pyStxm/bl_configs/base_scan_plugins/osa_focus_scan/osa_focus_scan.py` (OSA focus calibration)
5. pyStxm source: `cls/applications/pyStxm/bl_configs/base_scan_plugins/focus_scan/focus_scan.py` (Set Focus, Set A0 and Set Delta A0 to Cursor)
6. pyStxm source: `cls/applications/pyStxm/bl_configs/amb_bl10ID1/amb_bl10ID1.ini` (zone plate A1 values, OSA diameters)
7. pyStxm documentation, https://canadian-light-source.github.io/pyStxm/
8. Tucsen Dhyana 95V2 camera specification: Gpixel GSENSE400BSI sensor, 2048 × 2048, 11 µm pixels, https://www.tucsen.com/uploads/Dhyana-95-V2-Specifications-20260526.pdf
9. Session SM-261104 data (2026-11-04): HDF5 files A261104117–A261104139 and the A261104121 and A261104131 diffraction TIFFs
10. PyPIE v3.5.1 source, `PyPIE_main.py` (spot size to probe propagation, d_sd definition)
11. pyStxm source: cls/applications/pyStxm/bl_configs/base_scan_plugins/fine_image_scans/SampleFineImageWithE712WavegenScan.py, and e712.py and e712_defines.py in bcm/devices/ophyd/e712_wavegen (waveform scans and triggers; read 2026-11-23)
12. PyNX documentation, pynx-ptycho-cxi script, https://pynx.esrf.fr/en/latest/scripts/pynx-ptycho-cxi.html (read 2026-11-23)
13. Ambient STXM coordinate map (https://claude.ai/artifact/Ee6GN5d4bhGLc6i5MdVQNE, 2026-11-13; private link) and its notes, README.txt and bgsub/pypie_notes.txt in 2611-SiN-standard-ptycho/A261104131_pySTXM2PyNX. The stage directions are from the STXM manual, Fig. B2
