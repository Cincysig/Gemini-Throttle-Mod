# Gemini Throttle Mod for the OpenHornet left console

> **Status: work in progress.** The parts are designed and checked in CAD. They have not yet been printed and assembled as a set, so expect changes after the first test fit.

This project adapts the [OpenHornet](https://github.com/jrsteensen/OpenHornet) F/A-18C left-console throttle to a **WinWing Gemini throttle base** with **NavyAce metal grips**. The goals are to:

- keep the OpenHornet grip travel (OFF, IDLE, MIL and MAX AB detents);
- fit the existing OpenHornet left-console structure;
- bolt down to the existing OpenHornet floor inserts;
- use only black PETG prints plus standard hardware.

## Status

| Area | State |
|---|---|
| CAD design | Current; see [CHANGELOG](CHANGELOG.md) |
| CAD clearance and travel checks | Done for the current parts (Nov 23, 2026) |
| Printing and test fit | Not started |
| Aft closeout fixing | Open; see [open items](docs/open-items.md) |

## Print set

All files are in [`print/`](print). Print in PETG.

| Part | File | Orientation | Notes |
|---|---|---|---|
| Floor cradle | `gemini_floor_cradle_v6_floor_screw_holes.stl` | Upside down, top plate on the bed | No supports |
| Quadrant base | `quadrant_base_v7_csk_strip_screws.stl` | Standing on its feet | 5 walls, ~40% gyroid |
| Detent wear strip | `detent_wear_strip_v9_M3_csk_pilots.stl` | Lying on its flat side | Replaceable wear part |
| Slot insert | `slot_insert_v4_OH_tongue_mounts.stl` | Top face down (legend on the bed) | No supports |
| Inboard arm | `arm_inboard_Body107_v5_gemini_holes_fixed.stl` | On its side | File is in installed orientation; lay it flat in the slicer |
| Outboard arm | `arm_outboard_Body108_v7_voids_filled.stl` | On its side | File is in installed orientation; lay it flat in the slicer |
| Inboard finger-lift slider | `finger_lift_inboard_Body88_v5_tip_gap.stl` | | |
| Outboard finger-lift slider | `finger_lift_outboard_Body84_v5_tip_gap.stl` | | |
| Aft closeout (removable) | `aft_closeout_v2_OH_travel.stl` | Top face down | **Hold:** the fixing method isn't decided yet |
| Sub-console rail (replaces OH4A1A1-20) | `OH4A1A1-20_sub_console_rail_MOD_v2_channel_to_y334.stl` | Same as the OpenHornet part | Adds an outboard brush channel |

All other left-console parts are standard OpenHornet prints, including the throttle cover plate OH4A9A4-10 and its legend plate.

## Travel

Arm angles are measured about the Gemini lever axle; forward is positive. Grip travel is measured from IDLE.

| Position | Arm angle | Grip travel | OpenHornet |
|---|---|---|---|
| OFF (aft stop) | −29.5° | −53.8 mm | −53.7 mm |
| IDLE | −16.8° | 0 | 0 |
| MIL (start of the AB bump) | +11.45° | +127.4 mm | +127.5 mm |
| MAX AB (forward stop) | +19.74° | +163.5 mm | +163.2 mm |
| **Total** | 49.2° | **217.3 mm** | 216.9 mm |

The Gemini's own mechanical limits are about −30° aft and +57° forward with an arm fitted. More detail is in [docs/travel.md](docs/travel.md).

## Hardware

See [docs/hardware.md](docs/hardware.md) for the buy list and where each fastener goes. In summary:

- **Cradle to floor:** #8-32 × 5/8" 82° flat-head screws into the OpenHornet floor inserts.
- **Gemini and quadrant base to cradle:** M6 bolts and nuts.
- **Arms to the Gemini lever blocks:** M4 countersunk screws.
- **Wear strip:** flush M3 countersunk screws.
- **Slot insert:** OpenHornet's own brush-bracket screws and holes.
- **Brush:** 2" nylon strip brush, glued into the grooves.

## Repository layout

```
print/              Current print files (STL)
docs/hardware.md    Buy list and fastener placement
docs/travel.md      Detent angles and grip travel
docs/design-notes.md  Key geometry, how the parts fit, what was checked
docs/open-items.md  Open decisions and checks to do at test fit
CHANGELOG.md        Version history of each part
```

## Source CAD

The design lives in Autodesk Fusion as the cloud document **"OH4A1-1 LEFT CONSOLE - Gemini NavyAce v2 (OH shaft)"**, in the project "Gemini Throttle Mod". It includes the full OpenHornet left console for clearance checking. Editable exports of the modified parts aren't in this repository yet.

## License and credits

Several parts are derived from OpenHornet parts. OpenHornet is licensed CC BY-NC-SA 4.0, so this repository is released under the same license. See [LICENSE.md](LICENSE.md).

WinWing, Gemini and NavyAce are the names of their respective owners' products. This project is not affiliated with them or with the OpenHornet project.
