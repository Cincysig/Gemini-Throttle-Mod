# Parts to print

Print all ten parts in **black PETG**. The slot insert also needs a little **white PETG** for its legend, printed in the same job on a multi-colour printer. The pictures show each part the way it is installed. The "Print it" line says how to put it on the bed.

![All ten printed parts](images/parts_overview.png)

The quadrant base settings below come from the design notes. Where no setting is given, use your usual PETG settings.

---

### 1. Floor cradle

![Floor cradle](images/parts/cradle.png)

- **File:** [`gemini_floor_cradle_v6_floor_screw_holes.stl`](../print/gemini_floor_cradle_v6_floor_screw_holes.stl)
- **Print it:** upside down, with the top plate on the bed. No supports.
- **Job:** holds the Gemini at the right height on the six OpenHornet floor inserts.

### 2. Quadrant base

![Quadrant base](images/parts/quadrant.png)

- **File:** [`quadrant_base_v7_csk_strip_screws.stl`](../print/quadrant_base_v7_csk_strip_screws.stl)
- **Print it:** standing on its feet. 5 walls, about 40% gyroid infill.
- **Job:** the centre plate between the two arms. It carries the detent wear strip.
- **Already printed v6?** Countersink its three strip-screw holes by hand to Ø6 (90°) on the inboard face.

### 3. Detent wear strip

![Detent wear strip](images/parts/strip.png)

- **File:** [`detent_wear_strip_v9_M3_csk_pilots.stl`](../print/detent_wear_strip_v9_M3_csk_pilots.stl)
- **Print it:** lying on its flat side, so the layers run along the surface the finger lifts slide on.
- **Job:** the bumps and stops the finger lifts ride over: OFF, the OFF/IDLE gate, IDLE, the AB bump and MAX. Reprint it when it wears.

### 4 and 5. Arms (inboard and outboard)

| Inboard | Outboard |
|---|---|
| ![Inboard arm](images/parts/arm_in.png) | ![Outboard arm](images/parts/arm_out.png) |

- **Files:**
  - [`arm_inboard_Body107_v5_gemini_holes_fixed.stl`](../print/arm_inboard_Body107_v5_gemini_holes_fixed.stl)
  - [`arm_outboard_Body108_v7_voids_filled.stl`](../print/arm_outboard_Body108_v7_voids_filled.stl)
- **Print them:** on their sides. The files are in the installed orientation, so lay each one flat in the slicer.
- **Job:** each arm bolts to one Gemini lever and carries a grip and a finger lift.

### 6 and 7. Finger lifts (inboard and outboard)

| Inboard | Outboard |
|---|---|
| ![Inboard finger lift](images/parts/lift_in.png) | ![Outboard finger lift](images/parts/lift_out.png) |

- **Files:**
  - [`finger_lift_inboard_Body88_v5_tip_gap.stl`](../print/finger_lift_inboard_Body88_v5_tip_gap.stl)
  - [`finger_lift_outboard_Body84_v5_tip_gap.stl`](../print/finger_lift_outboard_Body84_v5_tip_gap.stl)
- **Print them:** no orientation is set yet. Pick a flat face in the slicer.
- **Job:** you lift them to get past the OFF/IDLE gate. Each tip is trimmed 0.9 mm so the two lifts can't touch. They are 6.3 mm shorter than the kit part.
- **Hardware:** a spring, two heat-set inserts, screws and nylon spacers per lift. See [finger lifts](finger-lifts.md).

### 8. Slot insert

![Slot insert](images/parts/insert.png)

- **Files:** two parts of one print, in the same coordinates so they line up when loaded together:
  - [`slot_insert_v6_black_PETG.stl`](../print/slot_insert_v6_black_PETG.stl): the body, in black PETG.
  - [`slot_insert_v6_white_PETG_inlay.stl`](../print/slot_insert_v6_white_PETG_inlay.stl): the legend letters and ticks, in white PETG.
  - [`slot_insert_v6_two_colour.3mf`](../print/slot_insert_v6_two_colour.3mf): both parts as one object, already turned legend-down and centred on a 256 × 256 mm bed.
- **Print it:** top face down, with the legend on the bed. No supports. Only the first 1 mm (about 5 layers at 0.2 mm) has both colours; everything above it is black.
- **Load it:** open the 3MF. It comes in as one object with two parts. In the object list, set the inlay part to your white PETG slot and the body to black. If you load the two STLs instead, select both and load them together, then answer **Yes** when the slicer asks whether to load them as one object with multiple parts.
- **Job:** fills the inboard side of the throttle slot. It holds the slot brush and carries the OFF / IDLE / MIL / MAX legend.
- **Legend:** white PETG letters (Arial Bold, 3 mm tall, strokes about 0.55 mm) and pointer ticks, inlaid 1 mm deep and flush with the top face. The ticks step to 0.6 mm deep next to the slot to clear the brush groove. The words read from the seat, the same way as OpenHornet's FRICTION legend beside it. Earlier versions had thinner letters cut into the black body only.

![Slot insert legend seen from the seat](images/slot_insert_legend.png)

### 9. Aft closeout

![Aft closeout](images/parts/closeout.png)

- **File:** [`aft_closeout_v2_OH_travel.stl`](../print/aft_closeout_v2_OH_travel.stl)
- **Print it:** top face down.
- **On hold:** how it is fixed in place isn't decided yet. See [open items](open-items.md).

### 10. Sub-console rail (replaces OH4A1A1-20)

![Sub-console rail](images/parts/rail.png)

- **File:** [`OH4A1A1-20_sub_console_rail_MOD_v2_channel_to_y334.stl`](../print/OH4A1A1-20_sub_console_rail_MOD_v2_channel_to_y334.stl)
- **Print it:** the same way as the OpenHornet OH4A1A1-20.
- **Job:** a drop-in replacement for the OpenHornet rail, with an extra brush channel on the outboard side of the slot.

---

**Not printed here:**

- The WinWing Gemini base and the NavyAce grips, which you buy.
- The OpenHornet parts that stay as they are, such as the throttle cover plate OH4A9A4-10 and its legend plate. Print those from the OpenHornet repository.
