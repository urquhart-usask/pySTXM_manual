# 6. Detectors

**Detector in the beam.** Detector X = 0 (`DNM_DETECTOR_X`) puts the point detector in the beam for STXM imaging. About −83000 µm moves it out, so that the beam reaches the ptychography camera [1, 9]. `DNM_DETECTOR_Z` moves the point detector along the z axis, but not the camera.

**Camera.** The camera is a Tucsen Dhyana 95V2 with 2048 × 2048 pixels of 11 µm [8]. The TIFF files carry no metadata, and pySTXM does not flip or rotate the frames.

**Raw frame axes (inferred, Figure 4).** Row 0 is at the top of the TIFF. Looking downstream, the row index increases towards −x and the column index towards +y, so pixel (0, 0) is at the +x, −y corner. The raw image is transposed and mirrored relative to the sample.

![Figure 4. Camera frame orientations](../media/image4.png)

Figure 4. One camera frame (a) as stored, (b) as seen looking downstream and (c) as input to PyNX. +qx and +qy are the far-field directions along the stage axes. The black square is raw pixel (0, 0), and the ring is the zone plate cone.

**How certain this is.** Camera rows follow stage x and camera columns follow stage y; this is well established. Whether the image is mirrored is only weakly established, and whether it is also rotated by 180° rests on the expected sign of the phase shift in a SiN membrane. A camera tilt of a few degrees has not been tested. The evidence comes from one scan. Appendix B gives it, with tests at the microscope that would settle each point.

**From pixels to q.** A pixel n rows or columns from the centre is at q = 2π n p / (λ d), where p = 11 µm and d is the sample-to-camera distance. A crop of N pixels gives a reconstruction pixel of λ d / (N p). For example, at 500 eV with d = 130 mm, one camera pixel is 0.214 rad/µm, and a crop of 1280 pixels gives 22.9 nm.
