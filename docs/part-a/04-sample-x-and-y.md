# 4. Sample X and Y

- A stage coordinate is the position of the beam on the sample, seen looking downstream. The beam is fixed, so the holder moves the opposite way: left to reach +x, down to reach +y (Figure 1b) [13].
- The pySTXM image is drawn with +x to the right and +y up, so it shows the sample as seen looking downstream [13].
- Probe positions for ptychography are the stage coordinates, with no change of sign [13].
- The fine stages are held in position by feedback from the interferometer.

Table 3. Sample X/Y positioners in pySTXM.

| Positioner | pySTXM name | EPICS name | What it is |
|---|---|---|---|
| Combined | `DNM_SAMPLE_X`, `DNM_SAMPLE_Y` | PSMTR1610-3-I12-00, -01 | The sample position used for scans and images; it combines the two below |
| Fine | `DNM_SAMPLE_FINE_X`, `DNM_SAMPLE_FINE_Y` | PZAC1610-3-I12-40, -41 | Piezo stages run by the PI E-712 controller |
| Coarse | `DNM_COARSE_X`, `DNM_COARSE_Y` | SMTR1610-3-I12-45, -46 | Motors for large moves |
