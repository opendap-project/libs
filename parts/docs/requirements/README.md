# Parts library requirements

| ID | Requirement | Priority | Status |
|---|---|---|---|
| PLIB-001 | Every part in an OpenDAP BOM shall have its external files (datasheet, models) listed in the manifest, and, where the libraries draw it, generator data citing the datasheet page for every value (ADR 0002). | must | Confirmed |
| PLIB-002 | Manufacturer files shall not be committed unless their licence allows redistribution; they are fetched into the local cache and verified by sha256. | must | Confirmed |
| PLIB-003 | Every part in an OpenDAP BOM shall record its lifecycle status as its manufacturer states it (active, NRND, last time buy, obsolete), with the source and the date it was read, and shall name its second sources (form-, fit- and function-compatible parts on the same land) where they exist, as fields of its generator data (ADR 0002). Stock, prices, distributors and quotes are not recorded in the parts library. | must | Confirmed |
| PLIB-004 | Every rule and check the parts library applies shall carry the lowest quality level at which it is mandatory, written `[Qn]` next to its ID; an item without one is Q1 ([RFC 0010](https://github.com/opendap-project/rfcs/blob/main/text/0010-quality-levels.md) §2). | must | Confirmed (open: not yet met) |

## Context

- PLIB-003 (2026-10-25): reworded by the maintainers; it previously asked for distributor stock and price.
- PLIB-001 and PLIB-003 (2026-10-27): spec sheets are no longer published (ADR 0002). PLIB-001 now asks for the manifest entries and the generator data; PLIB-003 keeps its facts, now as fields of the generator data, and a second source a design uses is also named in the symbol's `Second_Source` field.
- PLIB-003 (2026-10-29): the libraries carry no product content. The alternative a design chooses is a BOM choice: the design names it in the `Second_Source` field of its placed part, and the library symbol no longer carries one; the generator data keeps the part's own `second_sources`.
- PLIB-003 (2026-12-31): a part a design places with a generic symbol on a land or a stock footprint has no generator data to carry the fields; it keeps them in a part record, `kicad/generator/records/<key>/<part>.toml`, one `[part]` table with the same fields.
- [RFC 0003](https://github.com/opendap-project/rfcs/blob/main/text/0003-blackbird-os.md): the parts folder names no operating system, so no former name of Blackbird OS remains in it.
- [RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md): the former `parts-lib` repository is the `parts/` folder of the `libs` root; consumers pin `libs` by tag.
- [RFC 0018](https://github.com/opendap-project/rfcs/blob/main/text/0018-digital-thread.md): the part record is `manifest.toml` as `opendap.part/v1` (the spec sheets were withdrawn by ADR 0002), checked by the `part-record` hook, and every id starts with its maker's one key.
