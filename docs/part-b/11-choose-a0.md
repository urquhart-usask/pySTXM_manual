# 11. Choose A0

Choose A0 as about 80–90% of A0max (Eq. 5) at the lowest energy you will use. Appendix A3 explains the limits and gives an example.

**Steps.**

1. Find the lowest energy E_min of the measurement, including the first point of any stack.
2. Compute A0max(E_min) = d_OSA × A1 × E_min / D, or set the energy to E_min and read it in pySTXM Preferences.
3. Set A0 to 0.80–0.90 × A0max(E_min) in Preferences. Setting A0 also resets ΔA0 to 0, and the zone plate moves by the difference.
4. Check that the zone plate-to-OSA gap at E_min, FL − A0 − ΔA0, is safe. Ask beamline staff for the minimum gap; this guide does not give one.
5. Refocus the sample (section 12). If nothing else changed, Coarse Z must move by the same amount as A0, because Coarse Z − A0 is fixed for a given mount.
