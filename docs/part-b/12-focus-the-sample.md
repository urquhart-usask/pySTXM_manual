# 12. Focus the sample

A sample focus scan measures how far the sample is from the focal plane; the three Set buttons (Table 7) then remove that offset by moving either the sample or the focus.

**Table 7.** The three focus buttons after a sample focus scan. δ is the focus offset (Appendix A4).

| Button | What moves | What changes | Result |
|---|---|---|---|
| Set Focus to Cursor | Sample: Coarse Z moves by −δ; zone plate returns to its calculated position | Nothing in the settings | The sample moves onto the focal plane; A0 keeps its value and meaning |
| Set A0 to Cursor | Zone plate only | A0 ← A0 + δ; ΔA0 ← 0 | The focal plane moves onto the sample |
| Set Delta A0 to Cursor | Zone plate only | ΔA0 ← δ | The focal plane moves onto the sample; A0 is untouched |

Set Focus to Cursor always leaves the sample in focus. Set A0 and Set Delta A0 do so only if ΔA0 was zero beforehand, so reset ΔA0 (button on the focus scan tab) before the focus scan [3, 5].

**Which to use.**

- **Set Focus to Cursor** when A0 is already where you want it (section 11). It keeps A0, so the sample ends up at the working distance you chose. It moves the sample by −δ: if δ is positive, the sample moves towards the OSA, so check the clearance first. Coarse Z is a coarse stage, so the move may shift the field of view slightly; re-centre afterwards.
- **Set A0 to Cursor** for small corrections, or when you deliberately want a new A0. Only the zone plate moves, so the field of view stays put. A large positive correction can push A0 past A0max and bring the zone plate closer to the OSA.
- **Set Delta A0 to Cursor** for temporary or local corrections, such as a thicker or tilted region or slow drift. It keeps the baseline A0 intact and is cleared whenever A0 is set. It is not recorded, so it cannot be separated from A0 afterwards.

**Steps.**

1. Set the working energy, set the defocus spot size to 0 and reset ΔA0.
2. If the sample is far out of focus, start with Coarse Z at A0 plus the mount offset (400 µm for Si₃N₄ windows, 200 µm for TEM grids [1]) and approach gradually.
3. Run a coarse sample image to find a sharp feature, then a sample focus scan across it.
4. Place the cursor at the sharpest point and press the appropriate Set button.
5. Repeat the focus scan once to confirm that the best focus now lies at the calculated Z_ZP.
