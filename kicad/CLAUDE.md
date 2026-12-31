# KiCad Library

OpenDAP's own KiCad library: symbols, footprints, 3D models and fab design rules, shared by every OpenDAP hardware project.

## Working here

- Write everything in English: code, docs, commit messages.
- Record only information the maintainers confirmed. Do not infer specs, numbers or wording.
- Context is in `docs/requirements/`. Update it with `/opendap:docs-requirement`; write an ADR (`/opendap:docs-adr`) only for decisions taken.
- Requirements are edited in `docs/requirements/requirements.toml`; `docs/requirements/README.md` is rendered from it with `odw req render` and never edited by hand.
- Consumers pin this library by tag. Never change a published part in a way that breaks existing designs; add a new part instead.
- Licensing follows REUSE (the root's `REUSE.toml` and `LICENSES/`). After adding files or folders, run the `/opendap:licensing-check` skill.
