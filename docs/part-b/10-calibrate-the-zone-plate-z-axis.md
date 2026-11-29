# 10. Calibrate the zone plate z axis

The OSA focus scan sets the zone plate Z relative to the OSA plane. With the OSA in the first-order focus, the zone plate is one focal length upstream of it, so pySTXM labels that motor position −FL [4]. Appendices A1 and A2 explain what the calibration does and how to check A1.

**When to calibrate.** At the start of each shift (2011 manual [2]), and after any of these: a zone plate or OSA exchange, anything that may have moved the OSA along z, a zone plate motor homing or power loss, or a focus that no longer appears near the expected Coarse Z.

**Steps. [To be updated based on actual microscope flow]**

1. Choose a calibration energy E_cal within your working energy range, and set the beamline to it.
2. Run an OSA scan and centre the pinhole in X and Y.
3. Run an OSA focus scan. pySTXM is in OSA-focus mode, so it steps the zone plate around Z_ZP = −FL(E_cal) while scanning the OSA edge.
4. Place the cursor at the sharpest edge and press Set Focus (not Set Focus to Cursor, section 12). The zone plate moves there, the motor position is redefined as −FL(E_cal), and the OSA X, Y are re-zeroed.
5. Return to sample-focus mode. The zone plate moves downstream by A0 + ΔA0, placing the focus that distance beyond the OSA.

**Record** the date, E_cal, OSA diameter, the A1 in use and the zone plate offset applied by Set Focus. None of these is written to the HDF5 file.
