# 7. From the scan to PyNX and pyPIE

**PyNX.** Flip the rows of each raw frame and then transpose it: `raw[::-1, :].T`. Set the positions to x = +column × step and y = +row × step. Do not use `--detector_orientation`: in PyNX 2026.2b0 only the last of its operations takes effect, so it cannot produce this orientation. Displayed with row 0 at the top, the object has +x right and +y up, as in pySTXM [13]. For a stack of frames, apply the same operation to the last two axes: `raw[:, ::-1, :].transpose(0, 2, 1)`.

**pyPIE.** With the Dhyana camera setting, pyPIE rotates the frames itself, so load them as stored. It shows the column centre before the row centre. Use binning 1, because a higher value keeps only the centre of the crop. In the one test so far, the amplitude matched pySTXM but the sign of the phase was reversed [13], so check the phase against a material of known sign.

**Parameters for reconstruction.** Table 4 lists the inputs that pyPIE [10] and PyNX [12] need. pyPIE takes the spot size and calculates Δz from it as in Eq. (6), so enter the spot size at the scan energy; PyNX takes Δz itself. PyNX can refine the scan positions, but its script has no documented input for the central stop. pyPIE has an input for the central stop, but cannot refine positions.

Table 4. Inputs for reconstruction with pyPIE and PyNX (`pynx-ptycho-cxi` script). Units are in brackets.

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
