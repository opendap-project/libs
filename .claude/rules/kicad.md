---
paths:
  - "**/hardware/**"
  - "**/symbols/**"
  - "**/footprints/**"
  - "**/3dmodels/**"
  - "**/design-rules/**"
---

# KiCad (electronics)

- KiCad 10. One KiCad project per PCB in `hardware/<project>/`; the folder's `README.md` describes the layout.
- Parts come from the `kicad/` folder of OpenDAP's `libs`, the release the component's `component.toml` pins (`[consumes] libs`), referenced as `${ODAP_LIBS_DIR}/kicad/…`, never through a copy or a submodule; project-only parts go in `hardware/lib/`, referenced with `${KIPRJMOD}/../lib/…` paths.
- Each project carries the fab rules it targets as `<project>.kicad_dru`, copied from libs `kicad/design-rules/`.
- Symbols need `Manufacturer` and `MPN` fields.
- Never commit generated outputs (`fab/`, Gerbers, drill, pick-and-place). Build them with `odw pcb fab` (`/opendap:electronics-fab-package`).
- ERC and DRC run on every commit through pre-commit; fix violations instead of bypassing them.
