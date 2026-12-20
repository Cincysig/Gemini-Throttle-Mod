# Gemini Throttle Mod for the OpenHornet left console

> **Status: work in progress.** The parts have been printed, but functional testing in the OpenHornet cockpit isn't finished. Expect changes as testing goes on.

![The mod assembled in the OpenHornet left-console bay](docs/images/assembly.png)

This project adapts the [OpenHornet](https://github.com/jrsteensen/OpenHornet) F/A-18C left-console throttle to a **WinWing Gemini throttle base** with **NavyAce metal grips**. The goals are to:

- keep the OpenHornet grip travel, with the OFF, IDLE, MIL and MAX AB detents;
- fit the existing OpenHornet left-console structure;
- bolt down to the existing OpenHornet floor inserts;
- print every part in black PETG and use only standard hardware. The one exception is the slot insert's legend, which is inlaid in white PETG in the same print.

The pictures are drawn from the pilot's side (aft and inboard, looking forward). The grips are left out because the model only has estimated stand-ins for them.

## Start here

| I want to… | Go to |
|---|---|
| Print the parts | [Parts to print](docs/parts.md): pictures, files and print orientation |
| Build it | [Build guide](docs/build-guide.md): step by step, with pictures |
| Buy the hardware | [Hardware](docs/hardware.md), including the planned GX12 grip wiring |
| Finish the finger lifts | [Finger lifts](docs/finger-lifts.md): spring, screws and spacers, order of assembly, checks |
| Edit the design | [CAD files](cad/README.md): Fusion archives (.f3d) and STEP |
| See what changed | [Changelog](CHANGELOG.md) |
| See what's still open | [Open items](docs/open-items.md) |

![All ten printed parts](docs/images/parts_overview.png)

## Status

| Area | State |
|---|---|
| CAD design | Current (Dec 19, 2026); see the [changelog](CHANGELOG.md) |
| CAD clearance and travel checks | Done for the current parts |
| Printing | Done, except slot insert v6 (white legend inlay, Dec 19), which needs printing |
| Finger-lift hardware | Listed with an assembly order (Dec 20); [not yet built or tested](docs/finger-lifts.md#checks) |
| Functional testing in the OpenHornet cockpit | In progress, not finished |
| Aft closeout fixing | Open; see [open items](docs/open-items.md) |

## Travel

| Position | Arm angle | Grip travel from IDLE | OpenHornet |
|---|---|---|---|
| OFF (aft stop) | −29.5° | −53.8 mm | −53.7 mm |
| IDLE | −16.8° | 0 | 0 |
| MIL (start of the AB bump) | +11.45° | +127.4 mm | +127.5 mm |
| MAX AB (forward stop) | +19.74° | +163.5 mm | +163.2 mm |
| **Total** | 49.2° | **217.3 mm** | 216.9 mm |

Measured on the Gemini with an arm fitted, the lever stops at about −30° aft and +57° forward. Details are in [travel](docs/travel.md).

## Repository layout

```
print/                 Current print files (STL, plus a 3MF for the two-colour slot insert)
cad/fusion/            Fusion archives (.f3d), one per modified component
cad/step/              STEP files, one per part, plus the full mod assembly
docs/parts.md          Every printed part with a picture and print orientation
docs/build-guide.md    Step-by-step assembly with pictures
docs/hardware.md       Buy list and where each fastener goes
docs/finger-lifts.md   Finger-lift springs, screws and spacers, and how they go together
docs/travel.md         Detent angles and grip travel
docs/design-notes.md   Key geometry and what was checked in CAD
docs/open-items.md     Open decisions and checks still to finish
docs/images/           Pictures used in the docs
tools/render/          Scripts that make the pictures from the STL files
CHANGELOG.md           Version history of each part
```

## How updates are published

This repository is the home of the project. Every design change is committed here together with:

- the new STL in `print/` (the old one is removed; git history keeps it);
- updated STEP and Fusion files in `cad/`;
- new pictures, made with `tools/render/`;
- a [changelog](CHANGELOG.md) entry saying what changed and why.

The master design is the Fusion cloud document "OH4A1-1 LEFT CONSOLE - Gemini NavyAce v2 (OH shaft)", in the Fusion project "Gemini Throttle Mod". The files in `cad/` are exported from it.

## Licence and credits

Several parts are derived from OpenHornet parts. OpenHornet is licensed CC BY-NC-SA 4.0, so this repository is released under the same licence. See [LICENSE.md](LICENSE.md).

WinWing, Gemini and NavyAce are the names of their owners' products. This project is not affiliated with them or with the OpenHornet project.
