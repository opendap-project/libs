# FreeCAD Library

OpenDAP's own FreeCAD parts library (screws, inserts, connectors, battery, display modules, …), shared by every OpenDAP mechanical project.

## Working here

- Context is in `docs/requirements/`. Update it with `/opendap:docs-requirement`; write an ADR (`/opendap:docs-adr`) only for decisions taken.
- Requirements are edited in `docs/requirements/requirements.toml`; `docs/requirements/README.md` is rendered from it with `odw req render` and never edited by hand.
- Consumers pin this library by tag. Never change a published part in a way that breaks existing designs; add a new part instead.
