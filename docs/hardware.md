# Hardware

McMaster-Carr part numbers are given where one was chosen. The OpenHornet bill of materials already includes the parts marked "OpenHornet".

## Buy list

| Item | Qty | McMaster # | Used for |
|---|---|---|---|
| Strip brush, nylon, 2" overall, 1/8" backing, easy-cut, 5 ft | 1 | 7900T5 | Slot insert grooves and rail channel |
| #8-32 × 5/8" 82° flat-head screw | 6 | 90275A196 (OpenHornet) | Cradle to floor |
| M6 × 20 socket-head cap screw | 4 | | Gemini and quadrant feet to cradle (outer four) |
| M6 × 25 socket-head cap screw | 2 | | Centre two, through the quadrant posts |
| M6 hex nut | 6 | | Cradle nut pockets |
| M4 × 12 countersunk socket screw (ISO 10642 / DIN 7991) | 4 | | Arms to Gemini lever blocks |
| M3 × 10 countersunk socket screw (ISO 10642 / DIN 7991) | 3 | | Wear strip to quadrant base |
| #4-40 × 1/2" pan-head screw, black 18-8 | 5 | 91249A111 (OpenHornet) | Slot insert front tongue (1); finger lifts (2); aft closeout, pending (2) |
| #4-40 × 7/8" pan-head screw, black 18-8 | 3 | 91249A120 (OpenHornet) | Slot insert aft tongue (1); finger lifts (2) |
| #4-40 hex nut, 18-8 | 4 | 91841A005 (OpenHornet) | Slot insert tongues (2); finger lifts (2) |
| 4-40 brass heat-set insert for plastics | 5 | 93365A120 (OpenHornet) | Finger lifts (2); aft closeout, pending (3) |
| Compression spring, 0.24" OD × 1.0" long, 2.7 lb/in | 2 | 9657K298 (OpenHornet) | Finger lifts |
| 1/4"-20 brass heat-set insert for plastics | 2 | 93365A160 (OpenHornet) | Finger lifts, top of the spring hole |
| 1/4"-20 × 3/8" socket-head cap screw, black | 2 | 91251A535 (OpenHornet) | Finger lifts, closes the spring hole |
| Nylon spacer, #4, 3/16" OD × 0.469" long, black | 2 | 90176A115 (OpenHornet) | Finger lifts, top guide |
| #6 washer, 0.375" OD, black-oxide 18-8 | 2 | 96765A115 (OpenHornet) | Finger lifts, bottom guide |
| Nylon spacer, #4, 3/16" OD × **9/32"** long | 2 | Not picked yet | Finger lifts, bottom guide. **Not** OpenHornet's 7/32" (90176A105), which is 1 mm too short here |
| #4-40 × 1/4" pan-head screw | 1 | 90272A106 | Aft closeout, pending |

## Grip wiring (planned)

The plan is to connect the NavyAce grips to the Gemini base with GX12 aviation-connector cordsets. These are male-to-female extension cables with a panel-mount end. They are not fitted or tested yet.

| Item | Listing | Specs (from the listing title) | Qty |
|---|---|---|---|
| GX12 3-pin male-to-female cordset, 1 m (3.28 ft) | [Amazon B0F1C9158D](https://www.amazon.com/dp/B0F1C9158D) (Fupiomeef) | 3 pins, 20 AWG, 5 A / 125 V, panel mount, metal shell | To confirm |
| GX12 6-pin male-to-female cordset, 1 m (3.28 ft) | [Amazon B0F1C41H9F](https://www.amazon.com/dp/B0F1C41H9F) | 6 pins, 24 AWG, 5 A / 125 V, panel mount, metal shell | To confirm |

Still to decide (also in [open items](open-items.md)):

- Which grip signals go on the 3-pin and which on the 6-pin cable, and the pin-out of each.
- How many of each are needed: one set per grip, or one in total.
- Where the panel-mount sockets go. None of the printed parts has a hole for them yet.

## Where it goes

| Where | Hardware | Qty | Notes |
|---|---|---|---|
| Cradle to floor | #8-32 × 5/8" 82° flat-head | 6 | Into the existing OpenHornet floor inserts. The flat heads centre in the cradle's 90° cone seats. A 3/4" screw would run about 2 mm past the bottom of the 10 mm inserts. |
| Gemini and quadrant base to cradle | M6 × 20 (4), M6 × 25 (2), M6 nut (6) | 6 | The nuts go in the cradle pockets. The centre two bolts pass through the quadrant posts and need 25 mm; at 20 mm they stop short of the nut's far face. |
| Arms to the Gemini lever blocks | M4 × 12 countersunk socket | 4 | Two per arm, into the tapped blocks. The Ø4.5 holes are 82° countersunk to Ø9, so a cap-screw head would sit only on the countersink edge. |
| Wear strip to quadrant base | M3 × 10 countersunk socket | 3 | From the inboard face, through the base and threaded into the strip's Ø2.6 pilot holes. The heads sit flush. **Nothing may stand proud on either face of the base: the arms pass 1.8 mm away.** |
| Finger lifts | Spring, 1/4-20 insert and cap screw, two #4-40 screws, nut, washer, 4-40 insert, two nylon spacers | Per lift | See [finger lifts](finger-lifts.md) for the order and the checks. |
| Slot insert | Front: #4-40 × 1/2" + nut. Aft: #4-40 × 7/8" + nut | 2 | These are OpenHornet's front and aft brush-bracket screws, nuts and holes (-15 and -14); use the hole at x ≈ 49 of each pair. The front screw goes through the tongue into the aux spacer's back face, with the nut inside the spacer. The aft screw goes through the tongue and the rail, with the nut behind the rail. Drive both horizontally through the open slot, with the throttles at OFF for the front screw and at MAX for the aft one. |
| Aft closeout | Pending | | See [open items](open-items.md). |
| Slot brush | 2" nylon strip brush | 1 × 5 ft | Cut 194 mm (main insert groove), 32 mm (front insert groove) and 156 mm (rail channel). The grooves have no retaining lip, so run a thin bead of CA or hot glue along the backing. |
| Quadrant base cross-holes | None | | The eight Ø3.5 holes across the base centre are unused OpenHornet holes. Leave them empty, because anything in them would hit the arms. |
