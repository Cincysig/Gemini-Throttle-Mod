# Open items

## Decisions still open

- [ ] **Aft closeout fixing.** Neither screw position on `aft_closeout_v2` has anything to thread into yet.
  - On the inboard lip, a 4-40 heat-set insert won't fit: the wall under the lip screw is too thin.
  - On the rail side, the screw sits on the rail's inboard edge.

- [ ] **Grip wiring.** GX12 3-pin and 6-pin cordsets are planned between the Gemini base and the NavyAce grips ([hardware](hardware.md#grip-wiring-planned)). Still to decide:
  - the pin-out of each cable;
  - how many of each are needed;
  - where the panel-mount sockets go (a CAD change to one of the printed parts).

## Functional checks still to finish in the cockpit

The parts have been printed, but not every check below has been done in the OpenHornet cockpit yet. Tick each one as it passes.

- [ ] **OFF stop vs the Gemini's aft stop.** The printed OFF stop is at −29.5° and the Gemini stops at about −30°. Confirm that the strip's stop engages first.
- [ ] **Arm screw holes.** The arm root holes were mirrored front to back to match the Gemini lever blocks. Confirm that both arms bolt on squarely.
- [ ] **Gemini housing clearance.** Check the arms against the real Gemini housing at full forward travel.
- [ ] **NavyAce grips.** The grips in the model are estimated stand-ins seated on the M4 tongue. Measure the real grips and recheck their clearance to the slot insert, closeout and rail through full travel, including with the throttles split.
- [ ] **Finger lifts.** The printed sliders are 6.3 mm shorter than the kit part. Check the feel at the OFF/IDLE gate and the AB bump.
- [ ] **Finger-lift travel and spring.** The bottom slot allows about 3.6 mm (inboard) and 3.4 mm (outboard) of lift; the gate needs about 3 mm. Check that both lifts clear the gate and that the spring force feels right. See [finger lifts](finger-lifts.md#checks).
- [ ] **Slot insert fit.** Check how the front foot sits on the aux spacer top and the aft seat on the cover plate bar, then the alignment of both tongue holes with OpenHornet's bracket holes.
- [ ] **Brush.** Glue the backings in and check the bristle drag on the arms.
- [ ] **Slot insert v6 legend.** Print the two-colour slot insert and check that the white letters come out clean on the first layers and read well from the seat.

## Parts to pick

- [ ] **Finger-lift bottom spacer.** Pick a part number for a #4 nylon spacer, 3/16" OD × 9/32" long ([finger lifts](finger-lifts.md#the-bottom-spacer)).

## Repository to-dos

- [ ] Add STEP exports of the modified parts so they can be edited without Fusion.
- [ ] Add photos of the printed parts and the build.
