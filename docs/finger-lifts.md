# Finger lifts: hardware and assembly

Each finger lift slides up and down on the front of its arm. A spring pushes it down onto the detent wear strip, and you pull it up about 3 mm to get past the OFF/IDLE gate.

Each lift needs **ten bought parts**: a spring, two heat-set inserts, three screws, a nut, a washer and two nylon spacers. Nine of them are the parts OpenHornet uses on its own throttle arms.

**The exception is the short spacer at the bottom.** OpenHornet's 7/32" spacer is about 1 mm too short for these arms. Use a **9/32"** one instead (see [the bottom spacer](#the-bottom-spacer)).

> **Status:** worked out from the CAD and the OpenHornet drawing. Not yet built and tested in the cockpit; see the [checks](#checks) at the end.

![Finger lift hardware, exploded](images/finger_lift_exploded.png)

## How it works

- **Top guide.**
  - The lift has two ears that sit either side of two walls on the arm.
  - A #4-40 × 7/8" screw goes through both ears and a 0.469" nylon spacer, with a nut on the far ear.
  - The spacer runs in a slot in each wall, so the lift can slide up and down but not sideways.
- **Spring.**
  - The spring sits in a round hole down the top of the arm, resting on that same spacer.
  - A 1/4-20 cap screw in a heat-set insert closes the top of the hole.
  - The spring pushes the spacer down, and the lift with it.
- **Bottom guide.**
  - Lower down, the lift has a slot.
  - A #4-40 × 1/2" screw goes through a washer and a 9/32" nylon spacer, then through the slot into a 4-40 insert in the arm.
  - The lift slides on the spacer. The washer keeps the lift on.

![Cut through the arm and lift](images/finger_lift_section.png)

The picture is cut in two places: at the spring hole in the top half and at the bottom screw in the bottom half. The hardware is drawn as simple shapes at nominal catalogue sizes.

## Buy list (both lifts)

| Part | Per lift | Total | McMaster # | Where it goes |
|---|---|---|---|---|
| Compression spring, 0.24" OD × 0.20" ID × 1.0" long, 2.7 lb/in, steel | 1 | 2 | 9657K298 (OpenHornet) | Spring hole in the top of the arm |
| 1/4"-20 brass heat-set insert for plastics | 1 | 2 | 93365A160 (OpenHornet) | Top of the spring hole |
| 1/4"-20 × 3/8" socket-head cap screw, black | 1 | 2 | 91251A535 (OpenHornet) | Closes the spring hole |
| #4-40 × 7/8" pan-head screw, black 18-8 | 1 | 2 | 91249A120 (OpenHornet) | Top guide, through both ears |
| Nylon spacer, #4, 3/16" OD × 0.469" long, black | 1 | 2 | 90176A115 (OpenHornet) | Top guide, between the ears |
| #4-40 hex nut, 18-8 | 1 | 2 | 91841A005 (OpenHornet) | Top guide, on the far ear |
| 4-40 brass heat-set insert for plastics | 1 | 2 | 93365A120 (OpenHornet) | Bottom guide, in the arm |
| #4-40 × 1/2" pan-head screw, black 18-8 | 1 | 2 | 91249A111 (OpenHornet) | Bottom guide |
| #6 washer, 0.375" OD, black-oxide 18-8 | 1 | 2 | 96765A115 (OpenHornet) | Bottom guide, under the screw head |
| Nylon spacer, #4, 3/16" OD × **9/32"** long | 1 | 2 | Not picked yet | Bottom guide, through the lift's slot |

"OpenHornet" means it is the same part as on OpenHornet drawing OH4A9-1, sheets 8 and 9.

**Not needed from those sheets:**

- **The spring plunger (1368A15).** It presses into OpenHornet's separate lower finger-lift mount. Our one-piece arm replaces that mount and has no hole for it.
- **The 6-32 inserts and the #6-32 and #8-32 screws.** They hold OpenHornet's multi-piece arm together. Our arms are one printed piece.

### The bottom spacer

The spacer has to be a little longer than the gap from the face of the lift (where the washer sits) to the face of the arm boss. Otherwise the washer clamps the lift and it can't slide.

| | Inboard arm | Outboard arm |
|---|---|---|
| Lift face to arm boss, measured along the screw | 6.57 mm | 6.59 mm |
| OpenHornet's 7/32" spacer (5.56 mm) | 1.0 mm too short | 1.0 mm too short |
| **9/32" spacer (7.14 mm)** | **0.57 mm free play** | **0.55 mm free play** |

- **Buy:** a #4 nylon unthreaded spacer, **3/16" OD, 9/32" long**. McMaster sells nylon spacers in that length. The 3/16" OD matters: the lift's slot is 5.02 mm wide, so a 1/4" OD spacer won't fit.
- **If you can't get 9/32":** sand a 5/16" (7.94 mm) spacer down to 7.0–7.1 mm. A 1/4" (6.35 mm) spacer is still too short.

## Assembly

Fit both heat-set inserts **before the lift goes on**, so the soldering iron never gets near the lift. Do one arm, then the other; they are the same.

1. **Bottom insert.**
   - Heat-set the 4-40 insert into the hole in the arm's lower boss, the one the lift's slot sits over.
   - Set it flush with the boss.
   - The hole is Ø4.06 mm and about 10 mm deep, so the bottom screw can't reach the end.
2. **Top spacer.**
   - Push the 0.469" spacer sideways through the slots in the two walls near the top of the arm.
   - It sticks out about 0.3–0.4 mm past each wall.
3. **Spring.**
   - Drop the spring into the round hole in the top of the arm.
   - It rests on the spacer and stands about 6 mm above the top of the arm.
4. **Top insert and cap screw.** The spring has to be held down while the 1/4-20 insert goes in, because it won't fit through the insert afterwards.
   - OpenHornet's drawing says to hold the spring down with a long thin tool while you fit the insert.
   - **A way to do it on your own (not yet tried on these arms):**
     - Thread the cap screw into the insert first.
     - Push the insert into the hole with the screw. The screw tip pushes the spring down.
     - Heat the insert through the screw head until it sinks flush. This takes longer than heating a bare insert.
     - Keep pressing until it has cooled, because the spring pushes back with about 2 lbf. The screw stays in, and it keeps melted PETG out of the threads.
5. **Fit the lift.**
   - Slide the lift onto the front of the arm, with its ears either side of the arm walls and its lower slot over the bottom insert.
   - Line the ear holes up with the spacer. With no wear strip under it, the spring holds the spacer at the bottom of its slots.
6. **Top screw.**
   - Push the #4-40 × 7/8" screw through the near ear, the spacer and the far ear, then fit the nut.
   - **Tighten only until the ears just touch the ends of the spacer.** They start about 1 mm clear of each end. Pulling them in sets the side play, which leaves about 0.3–0.4 mm between each ear and its wall. Tightening further bends the ears and makes the lift stiff.
   - If the nut works loose, use a #4-40 nylon-insert lock nut instead. Keep liquid thread locker off the PETG, because it can crack it.
7. **Bottom screw.**
   - Put the #6 washer on the #4-40 × 1/2" screw, then the 9/32" spacer.
   - Pass the spacer through the lift's slot and screw it into the insert.
   - Tighten firmly. The spacer clamps to the arm, not to the lift, so the lift still slides. About 4.8 mm of the screw goes past the face of the boss into the insert.
8. Carry on with [build guide step 4](build-guide.md#step-4-arms-and-finger-lifts): bolt the arm to the Gemini.

## Checks

On the bench, before the arm goes on the Gemini:

- [ ] **It slides freely.** Pull the lift up and let go. It should move smoothly and snap back down under the spring, with no sticking at either guide.
- [ ] **No rocking.** The lift shouldn't rock sideways. If it does, the top nut is too loose.

In the cockpit (also in [open items](open-items.md)):

- [ ] **Enough lift for the gate.** The bottom slot lets the lift rise about **3.6 mm** on the inboard arm and **3.4 mm** on the outboard arm before it stops. The OFF/IDLE gate needs about **3 mm** ([travel](travel.md)), so the outboard lift has the least spare. If a lift catches on the gate, look here first.
- [ ] **Spring feel.**
  - Estimate: the spring is about 10 mm long when fitted. That gives about 1.6 lbf at rest and about 2 lbf with the lift raised 3 mm.
  - These figures come from the spring rate and the CAD and haven't been measured. If the lift feels too light or too heavy, that is a reason to try another spring.
- [ ] **Feel at the gate and the AB bump.** Our lifts are 6.3 mm shorter than OpenHornet's.

What was checked in CAD, with the hardware drawn at nominal sizes on the inboard arm (the outboard arm has the same features):

- **No clashes.** No hardware hits the arm or the lift, at rest or with the lift raised 3.6 mm.
- **Cap screw head.** It clears the lift by 1.5 mm.
- **Spacers in their slots.** Both spacers have about 0.12 mm each side in the 5.02 mm slots.
- **Spring.** It has about 0.1 mm each side in its 6.35 mm hole.

## Source

- **Hardware, quantities and the spring note:** OpenHornet drawing OH4A9-1 (Assy, Throttle Quadrant), sheets 8 and 9, and the OpenHornet master parts list, from the [OpenHornet repository](https://github.com/jrsteensen/openhornet). OpenHornet is licensed [CC BY-NC-SA 4.0](http://creativecommons.org/licenses/by-nc-sa/4.0/).
- **Spacer length, travel and clearances:** measured on this repository's print files.
- **The pictures:** made by [`tools/render/finger_lift_images.py`](../tools/render/finger_lift_images.py).
