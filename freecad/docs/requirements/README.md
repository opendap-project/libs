# FreeCAD library requirements

| ID | Requirement | Priority | Status |
|---|---|---|---|
| FLIB-001 | OpenDAP shall maintain its own FreeCAD parts library, shared by every OpenDAP mechanical project. | must | Confirmed |

## Context

- [RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md): the former `freecad-lib` repository is the `freecad/` folder of the `libs` root; mechanical projects consume it through a pinned tag of `libs` (`[consumes] libs`, `$ODAP_LIBS_DIR`), not a submodule.
