# 13. Change energy and run stacks

With "FL change with energy" enabled, both an energy change and a defocus setting move only the zone plate; the sample stays where it was focused.

1. Before lowering the energy, check that A0 is still below A0max and that the zone plate-to-OSA gap is safe (section 11).
2. Change the energy. The zone plate moves by −A1 × ΔE. For the example zone plate, going from 410 to 380 eV moves it 145.6 µm downstream, towards the OSA.
3. If a defocus spot size is set, enter it again (section 14).
4. For a stack, choose A0 for the lowest energy. A0 and ΔA0 stay fixed, and pySTXM recomputes Z_ZP at every energy.
5. The HDF5 file stores the stage positions for the first energy of a stack only, so write down anything that changes during the stack.
