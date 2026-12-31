# Blender assets requirements

| ID | Requirement | Priority | Status |
|---|---|---|---|
| BLIB-001 | OpenDAP shall maintain its own Blender asset library, shared by every OpenDAP render. | must | Confirmed |
| BLIB-002 | Assets that belong to the OpenDAP project shall be CC-BY-SA-4.0; generic assets that enable others to innovate shall be CC-BY-4.0. | must | Confirmed |

## Context

- [RFC 0005](https://github.com/opendap-project/rfcs/blob/main/text/0005-blackbird-ui.md): renders follow the Engineered Matter design system of Blackbird UI; the `blackbird-ui` repository has since become the `ui/` folder of the `blackbird` repository, where the links point.
- [RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md): the former `blender-lib` repository is the `blender/` folder of the `libs` root; renders consume it through a pinned tag of `libs` (`[consumes] libs`, `$ODAP_LIBS_DIR`), not a submodule.
