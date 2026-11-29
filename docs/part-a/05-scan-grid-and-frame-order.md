# 5. Scan grid and frame order

**Raster.** X is the fast axis and Y the slow axis. Every line starts at the lowest x and runs towards +x; each new line is one step towards +y (Figure 3). The HDF5 image is stored as [energy, y, x].

![Figure 3. Scan raster and frame numbering](../media/image3.png)

Figure 3. Scan raster and frame numbering. Frame 0 is at the lowest x and the lowest y.

**How the scan runs.** A ptychography scan in session SM-261104 is a pySTXM sample image scan in point-by-point mode. The E-712 controller moves the fine stages through a stored waveform and triggers the camera directly: one trigger per point, plus one extra trigger at each row change [11]. The camera records in its own software (Mosaic) [13]. pySTXM rounds the X step to 1 nm: for example, a step of 0.2069 µm becomes 0.207 µm.

**Frame numbering.** With N points per line, frame k is at column k mod N and row k div N. A multi-page TIFF set is one sequence: all pages of `_1_1.tif`, then all pages of `_2_1.tif`. The `bg` file holds dark frames, taken with the shutter closed.

**POSSIBLE ERROR:** **last frame of each line.** The last frame of a line can mix the pattern at the end of that line with the pattern at the start of the next, so it does not match its nominal position. To check, compare it with the frame before it and with the first frame of the next line, by total intensity and by a least-squares fit of the last frame as a mix of the two; this works only where those two frames differ clearly. In session SM-261104, one of two scans with the same grid and dwell had this error (about 75% line start) and the other did not [9]. If the frame is mixed, drop it; the other frames may then be one step off in x, which shifts the image by one step and changes nothing else. The cause is not known. The scan code sends an extra trigger at each row change, yet both scans had one frame per point. Counting the camera triggers in a short test scan, and repeating it with a different dwell, would show whether the row-change timing is the cause.
