# 3. The z axis and the example configuration

The OSA plane is the origin of the optical z axis: the zone plate sits at negative z and the sample at positive z. The OSA cannot move in z, so this origin is fixed; the zone plate z scale is set relative to it. The pySTXM documentation [7] uses the sample as the zero in its examples; this guide follows the zone plate motor.

Table 2. An example configuration: zone plate #5 and a 60 µm OSA at 410 eV. All examples in this guide use this zone plate and OSA. Where another energy is used, it is stated.

| Quantity | Symbol and formula | Example value |
|---|---|---|
| Photon energy | E | 410 eV (λ = 3.024 nm) |
| Zone plate diameter | D | 240 µm |
| Outermost zone width | Δr | 25 nm |
| Central stop diameter | CsD | 95 µm |
| Focal-length constant | A1 | 4.85471 µm/eV |
| OSA diameter | d_OSA | 60 µm |
| Focal length | FL = A1 × E | 1990.4 µm |
| Largest usable A0 | A0max = d_OSA × FL / D | 497.6 µm |
| A0 in session SM-261104 | 0.74 × A0max (0.80 × A0max at 380 eV) | 368.67 µm |
| Zone plate-to-OSA distance | FL − A0 = −Z_ZP | 1621.8 µm |

![Figure 1. In-focus geometry of the example configuration along the beam](../media/image2.png)

Figure 2. In-focus geometry of the example configuration along the beam

When the microscope is in focus (Figure 2):

- The zone plate sits upstream, at Z_ZP. The OSA focus calibration sets the Z_ZP scale (section 10). The focus lies FL downstream of the zone plate.
- An in-focus sample sits at the focus, a distance A0 downstream of the OSA.

The defocus geometry is described in section 8.
