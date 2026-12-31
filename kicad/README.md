# KiCad Library

OpenDAP's own KiCad library: symbols, footprints, 3D models and fab design rules, shared by every OpenDAP hardware project.

## Layout

- `symbols/` — symbol libraries (`*.kicad_sym`): one per manufacturer, plus `opendap-generic` for generic symbols drawn to the craft standard where KiCad's stock one fails it (crystals)
- `footprints/` — footprint libraries (`<name>.pretty/`)
- `3dmodels/` — 3D models. STEP is the source for each part; other formats are generated from it.
- `design-rules/` — fab design rules and the craft rules (`.kicad_dru`) with their test boards
- `drawing-sheets/` — the OpenDAP drawing sheet (`.kicad_wks`)
- `colour-themes/` — the OpenDAP schematic colour theme
- `stackups/` — the prototype fab's standard flex stack-ups as `odw stackup` format v2 files ([README](stackups/README.md))
- `templates/` — the feature-block sheet template, the generator of the schematic files and the flex project template ([README](templates/README.md))
- `examples/` — an example project that passes every schematic check
- `docs/` — requirements, decisions and the [PCB craft standard](docs/specs/pcb-craft-standard.md) (layout, schematics and symbols)

## Use

A consumer pins the `libs` repository by tag in its `component.toml` (`[consumes]`, the [component export contract](https://github.com/opendap-project/tools/blob/main/core/docs/specs/component-export.md)) and reads the workspace's one `libs` checkout at that tag, `$ODAP_LIBS_DIR`; it keeps no copy and no git submodule ([RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md)). Library tables reference this folder through the KiCad path variable `${ODAP_LIBS_DIR}` (`${ODAP_LIBS_DIR}/kicad/…`), which the electronics tools set from the pin before KiCad runs. Footprints find their 3D models through the project text variable `OPENDAP_KICAD_3DMODELS`, which a consumer sets in its `.kicad_pro` (`text_variables`) to `${ODAP_LIBS_DIR}/kicad/3dmodels`.

## License

This folder follows the [REUSE](https://reuse.software) layout: license texts live in the root's `LICENSES/` and the root's `REUSE.toml` maps each path to its license.

- Default: **CERN Open Hardware Licence v2 – Weakly Reciprocal** (`CERN-OHL-W-2.0`)
- Markdown files: **Creative Commons Attribution-ShareAlike 4.0** (`CC-BY-SA-4.0`)
- Python scripts (design-rule test tooling): **GNU General Public License v3.0 or later** (`GPL-3.0-or-later`)
- `design-rules/vendor/kicad-druid/`: **MIT** (`MIT`), © 2023 Cimos, vendored unmodified

Copyright © 2026 The OpenDAP Project.
