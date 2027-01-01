# Library generator data

This folder holds the data the library is generated from; the generators are the Developer Toolkit's [`odw library`](https://github.com/opendap-project/tools/tree/main/electronics/library) (tools `electronics/library/`), run at the tools release this repository pins. `odw library kigen` generates symbols, footprints and 3D envelope models from one data file per part, `parts/<key>/<MPN>.toml`. (BGA parts have their own generator, `odw library bga`, from `bga/`; generic symbols that are not one orderable part, such as the crystals of `symbols/opendap-generic.kicad_sym`, come from `odw library generic`.) The data file is the reviewed source: every dimension in it cites the manufacturer document, revision and page it was transcribed from, and anything a primary source does not give is marked **UNVERIFIED**. Never edit the generated files by hand.

One library may hold parts of both generators (the RK809-5 from `kigen` and the RK3566 from `bga` share their maker's library): both write the same file, every symbol of the library sorted by name, so neither generator overwrites the other's symbols.

## Use

From the repository root:

```sh
odw library kigen   --data kicad/generator --out kicad   # symbols/, footprints/ and generator/models/
odw library bga     --data kicad/generator --out kicad   # the BGA parts of bga/
odw library generic --data kicad/generator --out kicad   # symbols/opendap-generic.kicad_sym
odw library fpctail --data kicad/generator --out kicad   # footprints/fpc-tail.pretty/
odw library models  --out kicad                          # 3dmodels/<key>.3dshapes/<footprint>.step (FreeCAD)
odw library test    --data kicad/generator --out kicad   # the checks below
```

`--check` on a generator writes nothing and names each stale file. The shared hooks `kigen-current` (which also checks `parts/manifest.toml` for product content, `--manifest`), `bga-current`, `generic-current` and `fpctail-current` run these checks on every commit at the pinned tools release. Python 3.11 or later; KiCad 10 (`kicad-cli`) for the load and plot checks; FreeCAD for the STEP models.

The CRAFT limits the generators draw with (silk stroke and clearances, the reference text size, the symbol pin grid and lengths, the body stroke, the pins per unit) are those of the pinned tools release: the generators read them from its craft rules data (tools `electronics/craft/rules.toml`), each value stated in its rule's row of the [craft standard](../docs/specs/pcb-craft-standard.md), and stop on a missing rule or limit; this folder keeps no copy. `craft-rules-current` keeps the standard's marked rule tables rendered from the same rules.

## What the generator produces

- **Symbols** (`symbols/<key>.kicad_sym`): one per part, named after the MPN, with the `Manufacturer`, `MPN`, `Datasheet`, `Description` and `Footprint` fields. A design's chosen alternative (`Second_Source`) is a BOM choice and is set by the design on its placed part, not by the library. Pin ends on the 2.54 mm grid (CRAFT-122; a side with an even pin count leaves its centre empty rather than landing on ±1.27 mm); inputs and control left, outputs right, supplies top, grounds bottom; no hidden pins. Large parts are split into units by function (`[[units]]`; the RK809-5 by rail group), at most 64 pins per unit (CRAFT-126; a connector by contact group, the DF40C in two units of 50).
- **Footprints** (`footprints/<key>.pretty/`): pads as the data gives them; the anchor at the body centroid for SMD parts and at pin 1 for through-hole parts (CRAFT-15); silk outline 0.15 mm, inside the courtyard before the pin-1 mark grows it, clipped 0.15 mm clear of every pad, paste-only apertures included, as KiCad measures silk clearance to every pad (CRAFT-05, CRAFT-07); on an edge connector, no silk on the mating face and none within 0.5 mm of it (`mating_side`, CRAFT-08); reference 1.0 × 0.15 mm on the silk (CRAFT-02); a filled pin-1 triangle without stroke, outside the body and next to pin 1, on the side that grows the courtyard least, none on a part with one land (CRAFT-13); where pin 1's land is enclosed by another (the MP34DT06JTR's signal pads inside its ground bars) no mark can be next to it by the rule, so the mark takes the nearest body side and the footprint carries a `Craft_Exempt` field saying why; fab body outline with the pin-1 chamfer at the body corner on pin 1's side (a pin 1 in the middle of a side takes the top or left end of it) and `${REFERENCE}` (KLC F5.2, CRAFT-11); courtyard 0.05 mm on a 0.01 mm grid at the KLC F5.3 clearance of the part's class, grown to cover the pin-1 mark, so a neighbour placed courtyard to courtyard never meets the mark with its silk.
- **3D models** (`3dmodels/<key>.3dshapes/`): envelope boxes from the datasheet body dimensions, OpenDAP's own (parts ADR 0001). Manufacturer STEP files are never committed unless their licence allows it; they are listed in the parts/manifest.toml and fetched into the local cache.
- **Envelope models for lands the library does not draw** (`envelopes.toml`): KiCad stock footprints whose KiCad 10 library ships no model (the Littelfuse NANO2 fuse, the TI DPY0002A, SOT-523, the Coilcraft XxL4020 land by height) and project lands of OpenDAP boards (shield-can frames), and the lands below that reuse an envelope. Each entry names its key and STEP name, the land it fits, the document it cites and its boxes; `odw library kigen` writes them to `generator/models/` and `odw library models` builds them with the rest. A consumer's footprint references `${OPENDAP_KICAD_3DMODELS}/<key>.3dshapes/<name>.step`.

- **Lands** (`lands/<key>/<name>.toml`): footprints only, for parts a design places with a generic symbol (KiCad's `Device:L`, `Device:R`, `Switch:SW_Push`, a test point) and the orderable part number on the placed part: the Murata DFE252012F and DFE201610E, Abracon AOTA-B201610 and Coilcraft XFL3012 inductor lands, the C&K PTS815 and Panasonic EVQ-P7 (side-operational) switches, the Vishay WSL shunt lands (doc 30100 pad table, by model and resistance range), a 0.8 mm test pad and a 1.2 mm square contact pad. A land's data is a part's `[footprint]` and `[[checks]]` without a symbol or pin table, plus `[land]`: `datasheet` (the document of the land drawing), `polarised` (`true` draws the pin-1 mark, CRAFT-13; `false` for an inductor, a shunt or a switch with no polarity), and its 3D model, either an `envelopes.toml` entry of the same key (`envelope = "<name>"`) or none (`model = false`, a bare pad); `silk_outline = false` leaves out the silk body outline of a land meant to stand against a board edge (the PTS815 as a side key, the EVQ-P7 with its knob past the edge). `odw library kigen` writes them with the same footprint rules; the library tests run the footprint checks on them and refuse a malformed land.

Footprints reference their model as `${OPENDAP_KICAD_3DMODELS}/…`, a project text variable, so the library assumes nothing about where a consumer keeps it.

## FPC tails

`odw library fpctail` writes `footprints/fpc-tail.pretty/`: the flex side of a connector, from one data file per tail, `tails/<key>/<name>.toml`, each dimension citing the catalogue page. A tail footprint carries the contact fingers (copper and mask, no paste), the tail outline on Edge.Cuts as an open path the flex outline continues, the coverlay opening on F.Mask, the stiffener as a closed shape on its stiffener layer with the text `<material> t=${Stiffener_t}` (the board sets the footprint field `Stiffener_t`), and a B.Cu keep-out named `TAIL-NO-BACK-COPPER` where the catalogue forbids back copper. Layers follow the flex role layers of the craft standard (§14). Tails today: Hirose FH35C-51S and FH35C-9S (two staggered rows) and FH12-6S and FH12-20S (bottom contact). The library tests check that the files are current, the data's `[[checks]]` and the layer roles, and load and plot the library with the others.

## Checks (`odw library test`)

- the generated files are up to date with the data, and every footprint and every envelope (with its citation) has its STEP model; a malformed envelope entry is refused;
- symbol pin numbers and names match the datasheet's pin table, transcribed separately in `parts/<key>/pins/<part>.toml` (see below); `sheet_name` and `sheet_number` record where the symbol deliberately differs from the table's text, and `sheet_pins = "none: <reason>"` marks a part whose datasheet has no pin table;
- symbol pins match the footprint's numbered copper pads; the symbol fields are filled;
- the pads read back from each `.kicad_mod` match the drawing values transcribed in `[[checks]]` (pitch, offsets, pad sizes, pad count, a copper ring's radii and offset: `ring`, `ring_dy`; and `drill`, the drill of every plated hole of a pad, such as the vias in an exposed pad); fixtures check the ring, ring-sector and polygon pads;
- the footprint rules of the craft standard listed above;
- every symbol library, including the BGA and generic ones, passes the symbol rules a library carries: pin ends on the 2.54 mm grid (1.27 mm for two-pin discretes, CRAFT-122), no hidden pins (CRAFT-125), at most 64 pins per unit (CRAFT-126), a KLC reference prefix (CRAFT-130); a bad symbol fixture proves each rule fails;
- `kicad-cli` loads, upgrades and plots every library.

## Data file

Top-level tables: `[part]` (MPN, manufacturer, library, datasheet and its revision, notes), `[[pins]]` (number, name, electrical type, side, unit), `[[units]]`, `[footprint]` with `body` (and `datasheet` where several parts share one land, so the footprint file is the same whichever part writes it), `[[footprint.pads]]`, `[[footprint.rows]]`, `[[footprint.paste]]`, `[[footprint.vias]]`, `[[footprint.rings]]` and `[[footprint.paste_sectors]]` (custom pads: a copper ring around a bottom-port microphone's acoustic port, its paste split into parallel-gap sectors; the port itself is an `np_thru_hole` pad), `[[footprint.polys]]` (polygon pads: `smd` for a non-solder-mask-defined land, or a `copper` pad plus an `aperture` pad with the same number for a solder-mask-defined one, as TI's RXS0016A pads 6, 7 and 8), optional `[[footprint.model]]` boxes and `[footprint.pin1_mark]`, `mating_side` in `[footprint]` (`left`, `right`, `top` or `bottom` in the data frame: the side of an edge connector that faces out of the board), `side = "back"` on an SMD pad (drawn on B.Cu, B.Mask and B.Paste: the back legs of an edge-mount connector that straddles the board, such as the Samtec SMA-J-P-H-ST-EM1), and `[[checks]]`. Coordinates are in millimetres, top view, +y down. `land_pattern` records where the pads come from: `manufacturer` (the recommended land pattern as given), `drawing` (a connector's recommended PCB layout) or `ipc7351b` (derived, with the derivation in comments).

### Lifecycle and second sources (`[part]`, PLIB-003)

Required in `[part]` of every part here and in `bga/` (P-58, 2026-12-31): `odw library kigen --check` refuses a part without either and checks their shape. The status is the manufacturer's own word, read on its product page or in a notice and cited with the date; `"Not stated"` when the page gives none, `"Not read"` with the URL and the date when the maker's site refused automated access:

```toml
lifecycle = { status = "Active", source = "TI product page", read = "2026-10-24" }   # as the manufacturer states it; note = "..." optional
second_sources = [{ part = "TPS628691ARQYR", note = "on the same land" }]           # [] when none was found
```

`status = "Not stated"` may leave out `source` and `read`. The part data carries no `second_source` string: the alternative a BOM chooses belongs to that BOM (the library tests reject it, with the rest of the product content: BOM lines, product ADRs, a product's use of a part).

### Part records (`records/<key>/<part>.toml`, PLIB-003)

A part a design places with a generic symbol on a land or a stock footprint (an inductor, a Schottky, a fuse, a switch) has no generator data, so its lifecycle and second sources live in a part record: one `[part]` table with `mpn`, `manufacturer`, `datasheet` and `datasheet_rev` (as the part record of `parts/manifest.toml` gives them), `lifecycle` and `second_sources` (both required, the shape above), optional `orderable` (the full ordering codes a design's BOM orders the part by, when they are more than the `mpn`: a crystal's frequency, tolerance and load option, for example; a design's MPN matches a record by its `mpn` or one of these codes exactly) and optional `notes`, and nothing else. A part that has generator data keeps the fields there, and a record of it is refused. `odw library kigen --check` checks the records with the other data. Generic capacitors and resistors chosen by value are not records.

### Series records (`series/<key>/<series>.toml`)

Generic capacitors and resistors chosen by value have no part record. A series record names a maker's series by its ordering-code prefixes, so a design's MPN finds the series datasheet and lifecycle: one `[series]` table with `name`, `manufacturer`, `codes` (prefixes of four characters or more, each ending in one `*`; two series of one maker never overlap), `datasheet` (the `parts/manifest.toml` file id of the series datasheet), optional `lifecycle` (the shape above; `Not stated` when the maker states none for the series) and optional `notes`. `odw pcb readiness` uses it for an MPN of the same manufacturer that starts with a prefix and has no part record; `odw library kigen --check` checks the schema. Series today: Yageo RC_L (the 0201 to 0805 codes the boards order).

### Pin table (`parts/<key>/pins/<part>.toml`)

A second reading of the datasheet for the pin check, kept apart from the data that builds the symbol (the same split as the BGA parts' `<Part>-pins.csv`). The file has the part's file name and three keys, and the test rejects any other shape:

```toml
datasheet_rev = "BAT54 v.6 (1 July 2022)"   # equal to the part's [part] datasheet_rev
cite = "Pinning (Table 2, p. 2)"            # the page, table or drawing sheet of the pin table
[pins]                                      # pin number = name, as the datasheet prints them
"1" = "A"
"2" = "n.c."
"3" = "K"
```
