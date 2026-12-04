# Best-effort parts

Symbols and footprints for chips that have no maker datasheet, compiled by us from circuit diagrams and photos.
They are not vendor files: each folder was written by `make_custom_ds.py` in the TechDocs harmony-board research
tools (Sega Super Prologue 21 project) from the Roland VS-880EX service notes, together with a best-effort datasheet
whose public edition is in `docs/datasheets/`. Regenerate there rather than editing here; `tools/gen_lib.py` copies
them into `lib/tbd.kicad_sym` and `lib/tbd.pretty/` unchanged apart from the footprint and datasheet fields.

| Folder | Chip | Status |
|---|---|---|
| `RF5C332/` | Roland RSP2 (R00785101), Ricoh RF5C332, 100-pin QFP | pin numbers and names KNOWN; package size and pin types INFERRED |
| `TC170C140AF-003/` | Roland ESP2 (R00892556), Toshiba TC170C140AF-003, 144-pin QFP | pin numbers and names KNOWN (two drawings); package size and pin types INFERRED |

Each folder holds the `.kicad_sym`, the `.kicad_mod` (KiCad's standard PQFP pads renamed; the 3D link is KiCad's
generic PQFP body) and the `<chip>_pinout.csv` the symbol was built from. Same licence as the rest of the library.
