# FreeCAD Library

OpenDAP's own FreeCAD parts library (screws, inserts, connectors, battery, display modules, …), shared by every OpenDAP mechanical project.

## Layout

- `parts/<category>/<part>/` — `<part>.FCStd` plus `exports/` with STEP (and STL where printed)
- `docs/`

## Use

A consumer pins the `libs` repository by tag in its `component.toml` (`[consumes]`, the [component export contract](https://github.com/opendap-project/tools/blob/main/core/docs/specs/component-export.md)) and reads the workspace's one `libs` checkout at that tag, `$ODAP_LIBS_DIR`; it keeps no copy and no git submodule ([RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md)). Mechanical projects link parts from `$ODAP_LIBS_DIR/freecad/parts/`.

## License

This folder follows the [REUSE](https://reuse.software) layout: license texts live in the root's `LICENSES/` and the root's `REUSE.toml` maps each path to its license.

- Default: **CERN Open Hardware Licence v2 – Weakly Reciprocal** (`CERN-OHL-W-2.0`)
- Markdown files: **Creative Commons Attribution-ShareAlike 4.0** (`CC-BY-SA-4.0`)

Copyright © 2026 The OpenDAP Project.
