# Design rules

KiCad custom design rules (`.kicad_dru`) for the fabs OpenDAP uses, and the fab-independent craft rules every OpenDAP board adds on top.

## OpenDAP rule sets

Written from PCBWay's published capabilities as recorded in [`pcbway-capabilities.md`](pcbway-capabilities.md) (pages fetched 2026-10-22). Each folder holds the rules, a README with the process, the stackup assumed, a rule-to-source table, what DRC cannot check and the values still UNVERIFIED, and a generated test board that triggers every rule.

| Set | Process | Rules | For |
|---|---|---|---|
| [`pcbway-hdi/`](pcbway-hdi/) | Advanced HDI: laser microvias, blind and buried vias, 18 µm base copper | 16 | Main board |
| [`pcbway-multilayer/`](pcbway-multilayer/) | Advanced multilayer, through vias only; 18 µm and 35 µm base copper variants | 13 each | HAT device-side piece, rigid faceplate boards |
| [`pcbway-flex/`](pcbway-flex/) | Flexible PCB (FPC) | 12 | HAT flat cable, faceplate cable |

The values are PCBWay's normal values. Tighter published limits are listed in each README as floors, for a product to apply in its own product rules, in a named area or net class. KiCad checks the solder mask in Board Setup, not in custom rules: each README gives the Board Setup values to set.

A second flex fab's published figures are recorded in [`jlcpcb-capabilities.md`](jlcpcb-capabilities.md) (page fetched 2026-12-22); no rule set is written from them yet.

## Assembly house files

[`pcbway-assembly.toml`](pcbway-assembly.toml): PCBWay's published assembly capabilities (smallest chip, fine pitch, BGA pitch on rigid and flex, processes, packaging, flex limits) as `opendap.assembly-house/v1` data, for the prototype assembly checks of tools' `odw pcb readiness --house`. Every figure carries its source key from `pcbway-capabilities.md`; a figure PCBWay does not publish says UNVERIFIED in its cite.

## Craft rules

Fab-independent: the part of the [PCB craft standard](../docs/specs/pcb-craft-standard.md) that DRC can check, with the same folder layout and test board. Rule names carry the CRAFT ID and the quality level (RFC 0010).

| Set | Scope | Rules | For |
|---|---|---|---|
| [`opendap-craft/`](opendap-craft/) | Silkscreen typeface, sizes, orientations and clearances; 45° geometry, track-width series, via set | 13 | Every OpenDAP board, composed after its fab set |

## Vendored rule sets

`vendor/kicad-druid/`: rules for PCBWay, JLCPCB and a generic set (2, 4 and 6 layers), each with a pass/fail test board, vendored unmodified from [Cimos/kicad-druid](https://github.com/Cimos/kicad-druid) at the commit in `UPSTREAM_COMMIT` (MIT). Checked with KiCad 10.0.7: the PCBWay test board loads the rules and they fire. Use them for simple 2- to 6-layer boards without impedance control.

## Use

List the sets in the board's `<project>.dru.toml` and compose `<project>.kicad_dru` with `odw dru compose` ([tools/electronics](https://github.com/opendap-project/tools/tree/main/electronics)), in this order: the fab set, `opendap-craft`, then the product rules. Or copy one `.kicad_dru` file next to the KiCad project as `<project>.kicad_dru`. Then set the Board Setup values listed in each set's README. `odw craft check <board>.kicad_pcb` checks the rest of the craft standard and reports the board's level.

## Test boards

Each OpenDAP set has a test board, written as data in `test/testboard.toml`: one failing and one passing object per rule, each sized from the rule's own value in the rules file. `odw dru` ([tools/electronics](https://github.com/opendap-project/tools/tree/main/electronics), its `pcb/dru/README.md` holds the format) builds and checks it. `odw dru test` regenerates each board with KiCad's Python (`pcbnew`), checks the committed `.kicad_pcb`, `.kicad_pro` and `.expected.json` are what the data gives, byte for byte, and runs `kicad-cli pcb drc` on the board: it fails unless every rule fires exactly as expected and nothing else does. A rules file that KiCad cannot compile makes `kicad-cli` report a clean board, so the check also proves the file compiled. For a rule whose name carries a quality level (`[Q0]` to `[Q4]`), it also checks the reported severity: error for Q0–Q1, warning for Q2–Q4.

```sh
odw dru board design-rules/*/test/testboard.toml    # after changing a rules file or a testboard.toml: write the boards
odw dru test design-rules/*/test/testboard.toml     # regenerate, compare and run the DRC check (KiCad)
```

`odw dru` finds KiCad in `/Applications/KiCad/KiCad.app` (override with `KICAD_APP`, `KICAD_CLI` or `KICAD_PYTHON`) or `kicad-cli` on `PATH`. Commit the regenerated boards; generation is reproducible, so an unchanged rule set gives unchanged files. The `dru-testboards` hook checks the data without KiCad on every commit that touches a rules file, a `testboard.toml` or an `expected.json`: the schema, every rule name in the rules file and every rule with a row, and the committed `expected.json` as the rows give it.

## New rule sets

New sets go next to these as `<fab>-<process>/` with the same layout. Vendored sets under `vendor/` are never edited.

1. Take every value from the fab's published capability page for the process, and record the URL and the date read. A value the fab does not publish is listed as an open question in the README, never guessed.
2. Write the rules in KiCad 10 custom-rule syntax, one comment per rule citing its source.
3. Write `test/testboard.toml`, with one row per rule (a fixture sized from the rule's value, or drawn shapes), and link `test/<board>.kicad_dru` to the rules file.
4. Write the board with `odw dru board` and run `odw dru test` on it (above): every rule fires by name, only on the failing cases.
5. Add the README: source URLs and date, process, stackup assumed, the rule-to-source table, Board Setup values, floors for product rules, and what DRC cannot check.
