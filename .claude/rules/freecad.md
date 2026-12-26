---
paths:
  - "**/case/**"
  - "**/core/**"
  - "**/hat-mount/**"
  - "**/freecad/**"
  - "**/assembly/**"
---

# FreeCAD (mechanics)

- FreeCAD 1.1. One folder per part with `<part>.FCStd` and `exports/` (STEP, STL where printed); see the folder's `README.md`.
- Shared parts (screws, inserts, connectors, battery, modules) come from the `freecad/` folder of OpenDAP's `libs` (the release the component's `component.toml` pins, `[consumes] libs`).
- To use another component, import its `export/` STEP as a single body; never copy its sources.
- `.FCStd` is binary: keep one logical change per commit.
