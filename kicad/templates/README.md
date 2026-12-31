# Templates

The schematic part of the [PCB craft standard](../docs/specs/pcb-craft-standard.md) (§9) as files a project uses directly. Every file here and in `drawing-sheets/` and `examples/load-switch/` is written by [`generate.py`](generate.py), except `flex/` (written by [`flex_template.py`](flex_template.py)); edit the generator, never the outputs, and run it again:

```sh
python3 templates/generate.py   # needs KiCad 10 for its stock symbols; kicad-cli normalises the output
```

| Path | What it is |
|---|---|
| [`../drawing-sheets/opendap.kicad_wks`](../drawing-sheets/opendap.kicad_wks) | The OpenDAP drawing sheet (CRAFT-80, -100 to -104): frame with zone marks and the title block. Anchored to the page corners, so one file serves A4 and A3 |
| [`../colour-themes/opendap.json`](../colour-themes/opendap.json) | The OpenDAP schematic colour theme (CRAFT-103): graphite on white with one functional accent per drawing role (wires, buses, interface labels, rail labels, DNP). Written by hand, not by the generator; `../colour-themes/check_theme.py` checks contrast, distinctness and reserved colours (`--table` prints the measurements) |
| [`feature-block/feature-block.kicad_sch`](feature-block/feature-block.kicad_sch) | The sheet template for one feature block (RFC 0011): title block fields, interface labels at the edges, titled groups, interface and rail tables, notes. Placeholders in `<angle brackets>` |
| [`../examples/load-switch/`](../examples/load-switch/) | A complete example project, a switched peripheral supply, that passes every check of `odw craft check` at Q4 |
| [`flex/`](flex/) | The flex project template (RFC 0023), written by [`flex_template.py`](flex_template.py) with KiCad's Python: a two-layer board 0.156 mm thick (stack-up [`../stackups/pcbway-flex-2l-0.156.toml`](../stackups/README.md)) with the flex role layers named (CRAFT-201), the 8 mil coverlay bridge as the mask minimum web, fabrication notes naming the CRAFT-212 items, `flex.craft.toml` (`process = "flex"`) and `flex.dru.toml` (pcbway-flex and opendap-craft rules). `test_flex_template.py` checks it |

## Using them in a board project

1. The component pins `libs` by tag in its `component.toml` (`[consumes] libs`) and reaches this library through the KiCad path variable `${ODAP_LIBS_DIR}`, which the electronics tools set from the pin; the project sets the text variable `OPENDAP_KICAD_3DMODELS` to `${ODAP_LIBS_DIR}/kicad/3dmodels`. In Schematic Setup → Page Settings, or in the `.kicad_pro`, set the drawing sheet to `${ODAP_LIBS_DIR}/kicad/drawing-sheets/opendap.kicad_wks` (the example, inside this repository, uses a path relative to itself).
2. In Project Settings → Text Variables, set `OPENDAP_PROJECT`, `OPENDAP_BOARD`, `OPENDAP_LICENCE` (`CERN-OHL-S-2.0` or `CERN-OHL-W-2.0`) and `OPENDAP_SOURCE`.
3. Copy the ERC severities and the field names of the example's `.kicad_pro` (CRAFT-158, §9.4).
4. For each feature block, copy `feature-block/feature-block.kicad_sch` to `<block>.kicad_sch` (the block ID without `blk.`), fill its title block and replace the placeholders.
5. To plot with the OpenDAP colours, copy `colour-themes/opendap.json` into KiCad's `colors` folder (on macOS `~/Library/Preferences/kicad/10.0/colors/`) and pass `--theme OpenDAP` to `kicad-cli sch export pdf`, or select it in Preferences → Colors.
6. Check with `odw craft check hardware/<project>/<project>.kicad_sch` (tools `electronics/`); its configuration is the `[schematic]` table of `<project>.craft.toml`, as in the example.

## Notes

- The drawing sheet uses KiCad's stroke font; why, and the proposal for IBM Plex, are in the standard (§9.1, §12).
- `kicad-cli sch upgrade` drops embedded fonts and files (KiCad 10.0.7); the generator uses it only on files that embed neither.
- The example's part numbers and data-sheet links are illustrative and were not checked against stock.

## Starting a flex project

1. Copy `flex/` to `hardware/<project>/` and rename the four files to `<project>.*`; set the text variables in the `.kicad_pro`.
2. Copy the stack-up file the circuit builds on from `stackups/` to `hardware/stackup/`, add its impedance classes, conductors and regions, and run `odw stackup check`. If it is not the 0.156 mm stack-up, set the board thickness and `thickness_mm` to its thickness.
3. Record the fab's coverlay opening as `coverlay_expansion_mm` in `<project>.craft.toml` and the same value as the solder-mask expansion in Board Setup: the prototype fab does not publish it, so `odw craft check` fails CRAFT-208 until both are set.
4. Add the project's own rules to `<project>.dru.toml` and run `odw dru compose`.
5. Draw stiffeners on their stiffener layer with `t=<mm>`, bend zones as rule areas `BEND<n>_R<mm>_A<deg>_<S|D>` with their bend lines, and complete the fabrication notes.

There is no rigid-flex template yet: no rigid-flex rule set has been written.
