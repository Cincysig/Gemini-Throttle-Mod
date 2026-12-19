# CAD files

The design source, for anyone who wants to change a part instead of just printing it.

The design lives in Autodesk Fusion. The files here were exported from it on 2026-12-17 (the slot insert files and the assembly on 2026-12-19) and match the current print set in [`print/`](../print).

## What's here

### `fusion/`: Fusion archives (.f3d), one per modified component

| File | Contains |
|---|---|
| `floor_cradle.f3d` | Floor cradle v6 |
| `quadrant_base_and_wear_strip.f3d` | Quadrant base v7 and detent wear strip v9 |
| `slot_insert.f3d` | Slot insert v6: black body and white legend inlay, as two bodies |
| `arm_inboard_with_finger_lift.f3d` | Inboard arm v5 and inboard finger lift v5 |
| `arm_outboard_with_finger_lift.f3d` | Outboard arm v7 and outboard finger lift v5 |
| `aft_closeout.f3d` | Aft closeout v2 |
| `sub_console_rail_OH4A1A1-20_mod.f3d` | Modified sub-console rail v2 |
| `reference_winwing_gemini_envelope.f3d` | **Reference only.** The WinWing Gemini, modelled as measured boxes plus the lever axle. It is not WinWing's own CAD. |
| `reference_grip_standin_inboard.f3d`, `reference_grip_standin_outboard.f3d` | **Reference only.** Estimated stand-ins for the NavyAce grips. They have not been measured from real grips. |

To use them, open Fusion and choose **File > Open > Open from my computer**, or upload them to a Fusion project.

Some components still contain **hidden superseded bodies**, kept for history. They are named `SUPERSEDED …` or `zz SUPERSEDED …`. Only the visible bodies are current.

`slot_insert.f3d` opens with the correct bodies, but its legend text cuts show errors in the timeline, because the sketch text doesn't come through the archive export cleanly. If you need to edit the legend, rebuild those cuts, or start from `step/slot_insert_v6.step`.

### `step/`: STEP files for any CAD program

- One STEP file per printed part, with the version number in the file name. These hold only the current bodies. `slot_insert_v6.step` holds the black body and the white inlay, which comes in as 17 separate pieces (13 letters and 4 ticks).
- `reference_winwing_gemini_envelope.step` and `reference_grip_standins.step`: the same reference geometry as above.
- `gemini_throttle_mod_assembly.step`: everything above in one file.

## Coordinates

Every file is placed in the **OpenHornet left-console model frame**: y increases toward the aft end, z is up, and the floor top is at z 19.05 mm. Import several files at the origin and they line up in their installed positions, around the Gemini lever axle at y 216.5, z 220.0.

The arms and finger lifts are shown at the modelled pose, which is 0° in the [travel table](../docs/travel.md).

The STEP files declare their units as centimetres, as Fusion writes them, so any importer that reads units places them correctly.

## Why there's no full-console archive

The master design is the whole OpenHornet left console with the mod fitted. Of its 179 top-level components, 160 are linked OpenHornet sub-assemblies, so an archive of the whole design isn't practical to share here.

To see the mod in context, open the OpenHornet left-console model from the [OpenHornet project](https://github.com/jrsteensen/OpenHornet) and insert these components at the origin.

## Licence

These files are under the same terms as the rest of the repository: CC BY-NC-SA 4.0, with attribution to OpenHornet for the derived parts. See [LICENSE.md](../LICENSE.md).
