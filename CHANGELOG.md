# Changelog

Superseded print files aren't kept in this repository.

## 2026-12-20: finger-lift hardware and assembly

- New page: [finger lifts](docs/finger-lifts.md). It covers the spring, inserts, screws and spacers for each lift, the order of assembly, and the checks, with two new pictures.
- **The bottom guide needs a 9/32" nylon spacer, not OpenHornet's 7/32" one.** On these arms the lift face is 6.6 mm from the arm boss, so the 7/32" (5.56 mm) spacer would let the washer clamp the lift.
- OpenHornet's spring plunger (1368A15) is not used: our one-piece arms have no hole for it.
- Added the finger-lift hardware to the [hardware](docs/hardware.md) buy list, and the travel and spring checks to [open items](docs/open-items.md).
- No printed part changed.

## 2026-12-19: slot insert v6 (white PETG legend inlay)

- **Slot insert v6:** the OFF / IDLE / MIL / MAX legend and its pointer ticks are now white PETG, inlaid flush in the black body.
  - The letters are now **Arial Bold**, still 3 mm tall and in the same places. The white strokes are about 0.55 mm wide; v5's Arial strokes were 0.36–0.40 mm, a single 0.4 mm nozzle line.
  - The inlay is 1 mm deep. Next to the slot the ticks step to 0.6 mm deep, as before, to clear the brush groove.
  - The part prints legend-down in one job on a multi-colour printer: only the first 1 mm has both colours. Nothing else on the part changed.
  - **Reprint the slot insert** if you printed v5.
- New print files: black body STL, white inlay STL and a two-part 3MF ready to load. The v5 STL has been removed.
- Updated the STEP files (slot insert and full assembly), the Fusion archive, the render scripts and the pictures.

## 2026-12-17: grip wiring plan

- Added the planned grip-to-base wiring to the [hardware list](docs/hardware.md#grip-wiring-planned): GX12 3-pin (20 AWG) and 6-pin (24 AWG) male-to-female cordsets, each 1 m long.
- Added the open questions (pin-out, how many, where the sockets mount) to [open items](docs/open-items.md).

## 2026-12-17: slot insert v5 (legend reads from the seat)

- **Slot insert v5:** the OFF / IDLE / MIL / MAX words on v4 were upside down when seen from the seat.
  - Each word is now turned 180° in the same place, so it reads like OpenHornet's FRICTION legend.
  - The ticks, detent positions, 3 mm Arial lettering and 1 mm depth are unchanged. Each tick now stops 0.6 mm short of its word.
  - Nothing else on the part changed. **Reprint the slot insert** if you printed v4.
- Updated the print file, STEP, Fusion archive and pictures. Added a seat-view picture of the legend.

## 2026-12-17: status update

The parts have been printed. Functional testing in the OpenHornet cockpit is in progress and not yet finished.

## 2026-12-17: documentation and CAD source

No geometry changes. Added:

- pictures and a step-by-step [build guide](docs/build-guide.md);
- a [parts page](docs/parts.md);
- the scripts that make the pictures (`tools/render/`);
- the design source in [`cad/`](cad/README.md): Fusion archives (.f3d) for each modified component, and STEP files for each part and for the whole mod.

## 2026-11-23: double-check fixes (current print set)

- **Quadrant base v7:**
  - 90° countersinks (Ø6) on the inboard face for flush wear-strip screws.
  - Closed a hairline internal gap that made the STL non-manifold.
- **Detent wear strip v9:** the screw holes are now Ø2.6 pilot holes, and M3 countersunk screws thread straight into the strip. The previous bolt heads and nyloc nuts sat in the arms' path, which pass 1.8 mm from the base.
- **Slot insert v4:** v3.1 had nothing under its front hole and a 4.5–5 mm gap at the aft end. v4:
  - sits on the aux spacer top at the front and the cover plate's aft bar at the back;
  - bolts through two tongues into OpenHornet's existing front and aft brush-bracket holes;
  - moves the OFF tick 5.6 mm aft;
  - removes the three old vertical screw holes.
- **Outboard arm v7:** filled two sealed internal voids (about 0.9 cm³ in total).
- **Hardware changes:**
  - M4 countersunk screws for the arms, because the arm holes are 82° countersinks;
  - M6 × 25 for the two centre bolts;
  - #8-32 × 5/8" flat-head screws to the floor;
  - M3 × 10 countersunk screws for the strip.

## 2026-11-21

- **Floor cradle v6:**
  - added floor-screw through-holes, with 90° cone seats and Ø10 access holes (v4 and v5 had no through-holes);
  - re-centred the outboard seats on the floor inserts.
- **Finger-lift sliders v5:** trimmed each tip 0.9 mm so the two lifts can't touch (0.8 mm gap).

## Earlier versions

- **Floor cradle v4 → v5:** the whole mechanism moved 32 mm aft (cradle 170 → 202 mm long) to get full OpenHornet grip travel inside the Gemini's aft limit.
- **Detent wear strip v8:** stop positions re-spaced for OpenHornet travel.
- **Inboard arm v5 / outboard arm v6:** root holes mirrored front to back to match the Gemini lever blocks.
- **Quadrant base v6:** wide feet, 45° gussets, and the detent crest split out as a bolt-on wear strip.
- **Aft closeout v2** and **sub-console rail v2:** updated for OpenHornet travel; the rail's brush channel now runs to y 334.
