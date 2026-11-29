# 2. Microscope axes

Table 1. Axes used in this guide. Figure 1 shows the directions.

| Axis | Zero | Positive direction | Status |
|---|---|---|---|
| Zone plate z (`DNM_ZONEPLATE_Z`) | OSA plane, set by the OSA focus calibration | Downstream; the zone plate is at negative z | Confirmed [3, 4] |
| Coarse Z (`DNM_COARSE_Z`) | Arbitrary | Downstream | Confirmed [5, 9] |
| Sample x (`DNM_SAMPLE_X`) | Set by the stage | Right, looking downstream | Confirmed [13] |
| Sample y (`DNM_SAMPLE_Y`) | Set by the stage | Up | Confirmed [13] |
| Scan column, scan row | First point of the scan | Column: +x. Row: +y | Confirmed [9, 11] |
| Detector X (`DNM_DETECTOR_X`) | Point detector in the beam | Displacement in x; about −83000 µm for the camera | Confirmed [1, 9] |

With +x right, +y up and +z downstream (into the page), the axes are left-handed.

![Figure 1. Axes of the microscope: side view, and sample X/Y looking downstream](../media/image1.png)

Figure 1. Axes of the microscope: (a) side view, with the sample defocused for ptychography; (b) sample X/Y
