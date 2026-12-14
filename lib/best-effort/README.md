# Best-effort parts

Symbols and footprints for chips that have no maker datasheet (or, for R00671467, a maker part under a Roland/BOSS
number), compiled by us from circuit diagrams, manuals and photos. They are not vendor files: each folder was written
by a generator in the TechDocs Sega Super Prologue 21 research tools (`make_custom_ds.py` for the harmony board,
`make_mb87837_ds.py` and `make_r00671467_ds.py` for the DSP board), together with a best-effort datasheet whose public
edition is in `docs/datasheets/`. Regenerate there rather than editing here; `tools/gen_lib.py` copies them into
`lib/tbd.kicad_sym` and `lib/tbd.pretty/` unchanged apart from the footprint, datasheet and 3D model fields.

| Folder | Chip | Status |
|---|---|---|
| `RF5C332/` | Roland RSP2 (R00785101), Ricoh RF5C332, 100-pin QFP | pin numbers and names KNOWN; package size and pin types INFERRED |
| `TC170C140AF-003/` | Roland ESP2 (R00892556), Toshiba TC170C140AF-003, 144-pin QFP | pin numbers and names KNOWN (two drawings); package size and pin types INFERRED |
| `MB87837/` | Roland/BOSS LSP (R15239206), Fujitsu MB87837, 80-pin QFP 14 x 20 | pin names KNOWN (SC-8820 and SC-88Pro drawings agree); body and pitch measured on a photo; pin types INFERRED |
| `R00671467/` | BOSS mask-ROM H8/336, Hitachi HD6433368L07F, FP-80A | pin names and package KNOWN (Hitachi H8/338 series manual); board wiring INFERRED |
| `MBCS30109/` | Roland XP tone generator (15239239), Fujitsu MBCS30109B, 160-pin QFP | pin names KNOWN (SC-88 service notes, settled by the G-800 service notes); body size INFERRED |
| `uPD65622GF-138/` | Roland gate array (00349690), NEC uPD65622GF-138-3B9, 80-pin QFP | pin names KNOWN (SC-88 service notes); types INFERRED; package NEC P80GF-80-3B9 |
| `R00677245/` | Roland XP second source 'RHR-2342' = Fujitsu MB87B105PF (02-SE IC5), 160-pin QFP | XP pinout KNOWN (G-800 service notes); package and land as the XP's |

The datasheets are general editions: each has a "Where it is used" section listing the Roland and BOSS products
that carry the chip, from a search of Roland and BOSS service notes (other products may use it too), next to the
Sega Super Prologue 21 board it was first documented from. In brief:

- RF5C332 (RSP2): Roland VS-880, VS-880EX.
- TC170C140AF-003 (ESP2): Roland VS-880, VS-880EX, VS-840, VS-1680, SP-808, SP-808EX, SRV-3030, JP-8000, JP-8080, E-600;
  BOSS GT-3, GT-5, GX-700, SX-700, ME-8, AD-5.
- MB87837 (LSP): BOSS ME-X; Roland SC-88Pro, SK-88Pro, SC-8820, SC-8850, EM-2000.
- R00671467: found on no Roland or BOSS service note so far.
- MBCS30109 (XP): Roland SC-88, JV-1080, XP-50, G-800.
- uPD65622GF-138: Roland SC-88, SC-88VL, SC-88Pro, SK-88Pro, A-70, A-90, G-800.
- R00677245 (XP2, RHR-2342): Roland SC-88VL, XP-80, G-800.

The PDFs come in English, Japanese (`_ja`), French (`_fr`) and Spanish (`_es`); the translations are machine
translations and the English prevails.

Each folder holds the `.kicad_sym`, the `.kicad_mod` (KiCad's standard PQFP pads renamed) and the `<chip>_pinout.csv`
the symbol was built from. The RSP2 and ESP2 footprints link KiCad's generic PQFP body; the others link bodies built
by `tools/build_models.py` with their package markings. Same licence as the rest of the library. The 01-SE packs
(`MBCS30109/`, `uPD65622GF-138/`) come from `make_01se_custom_ds.py` and `R00677245/` from `make_02se_custom_ds.py`; their footprint files keep the pack's
`QFP_<chip>` names, and `gen_lib.py` writes them to `lib/tbd.pretty/` under the library's package-style names.
