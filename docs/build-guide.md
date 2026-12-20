# Build guide

> **Work in progress.** The parts have been printed, but the full build hasn't been functionally tested in the OpenHornet cockpit yet. The steps come from the CAD model, so treat each one as a plan and check each fit as you go. Steps marked **Check** are things the model can't prove. Collect what you find in [open items](open-items.md).

![Exploded view](images/exploded.png)

## Before you start

1. **Print the ten parts.** See [parts to print](parts.md) for each file and how to lay it on the bed.
2. **Buy the hardware** on the [hardware list](hardware.md).
3. **Cut the brush.** Cut the 2" nylon strip brush (McMaster 7900T5) into three pieces:
   - 194 mm for the main groove of the slot insert;
   - 32 mm for the front groove of the slot insert;
   - 156 mm for the channel in the sub-console rail.
4. **Glue the brush in.** The grooves have no lip to hold the brush, so run a thin bead of CA or hot glue along each backing.
5. **Clear the bay.** The cradle uses the six floor inserts that the OpenHornet throttle quadrant normally uses, so that quadrant can't be fitted at the same time.

## Step 1: Floor cradle

![Step 1](images/step1_cradle.png)

1. Set the cradle over the six OpenHornet floor inserts.
2. Screw it down with six **#8-32 × 5/8" 82° flat-head screws** (McMaster 90275A196).
   - The heads sit in the cradle's 90° cone seats.
   - Reach them through the Ø10 holes in the top plate.
   - Don't use 3/4" screws: they run about 2 mm past the bottom of the 10 mm inserts.
3. Put the six **M6 hex nuts** in the nut pockets in the cradle.

## Step 2: Gemini and quadrant base

![Step 2](images/step2_gemini.png)

1. Set the WinWing Gemini on the cradle, with its flange on the cradle top.
2. Set the quadrant base on the Gemini flange, with its feet over the flange bolt holes.
3. Bolt the Gemini and the base down through all three layers into the nuts:
   - **M6 × 20 socket-head** in the four outer holes;
   - **M6 × 25 socket-head** in the two centre holes, which pass through the quadrant base posts. 20 mm is too short there.

## Step 3: Detent wear strip

![Step 3](images/step3_strip.png)

1. Seat the strip on top of the quadrant base. Its tongue fits the base's groove.
2. From the **inboard** face of the base, fit three **M3 × 10 countersunk screws** (ISO 10642). They go through the base and thread into the strip's Ø2.6 pilot holes.
3. **Check:** all three heads must sit flush or below the surface. The arms pass only 1.8 mm from both faces of the base.

> To swap a worn strip later, you will probably have to take the inboard arm off first: the screw heads are behind it.

## Step 4: Arms and finger lifts

![Step 4](images/step4_arms.png)

1. Fit each finger lift to its arm, with its spring, guide screws and spacers. [Finger lifts](finger-lifts.md) has the parts, the order and the checks.
   - **Use a 9/32" spacer at the bottom guide, not OpenHornet's 7/32" one.** The 7/32" spacer is 1 mm too short for these arms and clamps the lift.
2. Bolt each arm to its Gemini lever block with two **M4 × 12 countersunk screws** (ISO 10642).
   - The inboard arm goes on the inboard side of the quadrant base, and the outboard arm on the outboard side.
   - The arm holes are 82° countersunk, so cap screws won't seat properly.
3. **Check:** the arm should sit square on the lever block. If it doesn't, stop and note it in [open items](open-items.md) before going further.
4. Fit the NavyAce grips to the arms.

## Step 5: Sub-console rail, slot insert and aft closeout

![Step 5](images/step5_top.png)

1. **Rail.** Fit the modified sub-console rail where OpenHornet's OH4A1A1-20 goes, with its brush glued in. Its extra channel carries the outboard slot brush.
2. **Slot insert.** Set it in the inboard side of the slot. Its front foot rests on the aux spacer (OH4A1A1-18) and its aft end on the cover plate's aft bar. Fix it with OpenHornet's own front and aft brush-bracket screws and holes, using the hole at x ≈ 49 of each pair:

   | Tongue | Screw | Goes through | Nut | Throttles at |
   |---|---|---|---|---|
   | Front | #4-40 × 1/2" pan-head (91249A111) | the tongue into the aux spacer's back face | inside the spacer | OFF |
   | Aft | #4-40 × 7/8" pan-head (91249A120) | the tongue and the rail | behind the rail | MAX |

   Drive each screw horizontally through the open slot, with the throttles moved out of the way as shown in the table.
3. **Cover plate.** Fit the OpenHornet throttle cover plate (OH4A9A4-10) and its legend plate as normal. In the CAD model, the cover plate is fitted without its outboard brush strip, because the rail's new channel takes that brush.
4. **Aft closeout:** not yet. How it is fixed in place is still open (see [open items](open-items.md)).

## Step 6: Check the travel

![Arm travel](images/travel.png)

Move each throttle through its full range and check these points:

| Check | What you should see |
|---|---|
| OFF | The finger lift stops on the strip at about −29.5°. The Gemini's own stop is at about −30°, so **the strip must stop the lever first.** If the Gemini bottoms out first, the OFF stop needs moving forward. |
| OFF → IDLE | You have to lift the finger lift about 3 mm to get past the gate. |
| IDLE → MIL | Free travel of 127 mm at the grip. |
| AB bump | You feel a 1.7 mm bump that you push over. |
| MAX AB | The arm stops on the strip at about +19.7°, 163.5 mm from IDLE. |
| Clearances | Nothing rubs the arms or the slot brush through the full travel, including with the two throttles split apart. |

The full numbers are in [travel](travel.md). Note anything that doesn't match in [open items](open-items.md).
