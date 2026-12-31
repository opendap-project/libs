# Parts Library

The manifest of external part files (datasheets, manufacturer models) for every part OpenDAP designs with.

## Working here

- Write everything in English.
- Never commit manufacturer files (PDF, STEP, IBIS, SPICE, Touchstone) unless their licence allows it; list them in `manifest.toml` with URL, revision, date and sha256, and fetch them with `odw parts sync`.
- `manifest.toml` is the part record (`opendap.part/v1`). Give a new entry its id with `odw parts manifest ids parts/manifest.toml --write`; ids are permanent, never edited or reused, and other records cite them.
- No spec sheets or datasheet transcriptions here ([ADR 0002](docs/adr/0002-public-form-of-a-part.md)): a part's values go into its KiCad generator data, each citing the datasheet page.
- Requirements are edited in `docs/requirements/requirements.toml`; `docs/requirements/README.md` is rendered from it with `odw req render` and never edited by hand.
- Licensing follows REUSE (the root's `REUSE.toml` and `LICENSES/`). After adding files or folders, run the `/opendap:licensing-check` skill.
