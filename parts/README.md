# Parts Library

The manifest of every external file of the parts OpenDAP designs with: datasheets, manufacturer 3D models, IBIS, SPICE, Touchstone and thermal models. The files themselves live in a local cache and are fetched and verified from the manifest ([ADR 0001](docs/adr/0001-part-data-in-repo-and-local-cache.md), [ADR 0002](docs/adr/0002-public-form-of-a-part.md)).

## Layout

- `manifest.toml` — the part record (`opendap.part/v1`, [spec](https://github.com/opendap-project/tools/blob/main/parts/docs/specs/part-record.md)): every external file with its permanent `id`, official URL, revision, date and sha256; fetch them into `~/.cache/opendap/parts/` with `odw parts sync`, which installs only what matches its sha256. A new entry takes its id from `odw parts manifest ids parts/manifest.toml --write`; the pre-commit hook `part-record` checks the schema, that no two entries share an id and that each id starts with its maker's library key
- `docs/`

A part's public form is its manifest entries, its KiCad generator data (each value citing the datasheet page, with the datasheet's pin table beside it for the pin check) and the generated symbol, footprint and 3D model, all in [`kicad/`](../kicad/README.md) ([ADR 0002](docs/adr/0002-public-form-of-a-part.md)); mechanical parts are in [`freecad/`](../freecad/README.md).

## License

This folder follows the [REUSE](https://reuse.software) layout: license texts live in the root's `LICENSES/` and the root's `REUSE.toml` maps each path to its license.

- Default (manifest, docs): **Creative Commons Attribution-ShareAlike 4.0** (`CC-BY-SA-4.0`)

Copyright © 2026 The OpenDAP Project.
