# Design notes

## Coordinates

All dimensions are in mm, in the OpenHornet left-console model frame. **y** increases toward the aft end and **z** is up.

## Key geometry

| Item | Value |
|---|---|
| Gemini lever axle (pivot) | y 216.5, z 220.0 |
| Mechanism shift from the first layout | 32 mm aft (Gemini, quadrant base, arms and grips together) |
| OpenHornet floor inserts (unchanged) | x 19.1 / 130.2; y 129.0 / 187.5 / 246.0 |
| Floor cradle length | 202 mm |
| Arm root holes | Ø4.5 with 82° countersinks to Ø9, two per arm, mirrored about the lever block centre (y 216.05) |
| Gap from each arm to the quadrant base faces | 1.8 mm, so wear-strip fasteners must be flush |
| Wear-strip screw axes (y, z) | (166.9, 297.5), (205.7, 311.4), (246.8, 306.9) |

## How the parts fit together

1. The **floor cradle** bolts to the six existing OpenHornet floor inserts. It carries the Gemini flange on six M6 bolts, with the nuts in pockets in the cradle.
2. The **quadrant base** sits on the Gemini flange and shares the same six M6 bolts. Its wide feet and gussets stop it rocking.
3. The **detent wear strip** keys into the quadrant base with a tongue and groove. Three flush M3 screws hold it, and it can be reprinted on its own when it wears.
4. The **arms** bolt to the Gemini lever blocks. Each arm carries:
   - a finger-lift slider that rides the strip's crest;
   - a NavyAce grip.
5. The **slot insert** fills the inboard side of the cover-plate slot and carries the brush grooves and the OFF/IDLE/MIL/MAX legend. It rests on the aux spacer top (OH4A1A1-18) at the front and on the cover plate's aft bar (OH4A9A4-10) at the back. It bolts through two tongues into OpenHornet's existing brush-bracket holes.
6. The **sub-console rail** replaces OH4A1A1-20 and adds an outboard brush channel.
7. The **aft closeout** covers the aft end of the slot.

## What was checked in CAD (Nov 23, 2026)

- All Fusion timeline features are healthy.
- Every STL is watertight and matches its CAD body by volume.
- The cradle's floor holes are concentric with the six OpenHornet floor inserts.
- The six M6 holes line up through the cradle, Gemini flange and quadrant base.
- Bolt lengths were checked against the stack heights. This led to the M6 × 25 centre bolts and the #8-32 × 5/8" floor screws.
- The arms, finger lifts and grip stand-ins were swept through full travel against the surrounding console parts:
  - the only contacts are the intended finger-lift contacts at the gate, the AB bump and the stops;
  - making the wear-strip screws flush removed the last unintended contact.
- The current strip brush is McMaster 7900T5.
- The slot insert clears the fire-test panel backplate (OH4A4A1-11), the cover plate, the rail and all moving parts.
