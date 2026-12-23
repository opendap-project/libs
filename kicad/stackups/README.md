# Flex stack-ups

The prototype fab's standard flexible-circuit (FPC) stack-ups as `odw stackup` files (format v2: coverlay, adhesive, shield and stiffener layers; [stackup method §8](https://github.com/opendap-project/tools/blob/main/electronics/pcb/stackup/docs/stackup-method.md)). A flex project copies the file it builds on into its `hardware/stackup/`, adds its impedance classes, conductors and regions (a stiffened tail, a bend), and checks it with `odw stackup check`. Each file cites the page stack-up it transcribes ([P14], fetched 2026-12-22; sources in [`../design-rules/pcbway-capabilities.md`](../design-rules/pcbway-capabilities.md)).

| File | Page stack-up | Layers | Published total | Build |
|---|---|---|---|---|
| `pcbway-flex-1l-0.084.toml` | C1 | 1 | 83.5 µm | Coverlay 12.5 PI + 15 adhesive; 18 µm copper on 13 µm adhesive and 25 µm PI |
| `pcbway-flex-2l-0.104.toml` | D1 | 2 | 104 µm | Adhesiveless: 12 µm copper (18 finished) both sides of 25 µm PI |
| `pcbway-flex-2l-0.116.toml` | D2 | 2 | 116 µm | Adhesiveless: 18 µm copper (24 finished) both sides of 25 µm PI |
| `pcbway-flex-2l-0.156.toml` | D4 | 2 | 156 µm | 18 µm copper (24 finished), 20 µm adhesive each side of 25 µm PI |
| `pcbway-flex-4l-0.204.toml` | E1 | 4 | 204 µm | Inner pairs adhesiveless; 13 µm bonding sheet between them; 12 µm copper |
| `pcbway-flex-4l-0.216.toml` | E2 | 4 | 216 µm | As E1 with 18 µm outer copper (24 finished) |
| `pcbway-flex-4l-0.268.toml` | E5 | 4 | 268 µm | 13 µm adhesive in every core; 18 µm outer, 12 µm inner copper |

- **Dk.** Polyimide 3.3 (the page gives 3.3 to 3.5, 3.3 without adhesive). The page publishes no Dk for the adhesive or the bonding sheet: 3.5 is assumed, and a coverlay is the thickness-weighted mean of its PI and adhesive (**UNVERIFIED**).
- **Copper.** `base_um` is the page's copper (the total counts it); `thickness_um` is the finished copper where the page states it, the base copper otherwise.
- **Stiffeners.** The page lists no stiffener build. The stiffener materials and thicknesses on the order form are PI 0.05–0.25 mm, FR-4 0.2–1.5 mm and stainless steel 0.1–0.5 mm [P13]; the bonding tape is not published. A project adds its stiffener and tape as `stiffener` and `region_only` layers in a `[[region]]`.
- **Not transcribed.** The air-gap stack-ups (2, 4, 6 and 8 layers, 0.16 to 0.5 mm) are published only as images; the white-coverlay, PET and thin builds and the 6-layer and thicker stack-ups are on the same page.

`python3 stackups/test_stackups.py` (from `kicad/`) checks each file's sum against its published total, its layer count and its format, and reads it with `odw stackup stack` when `odw` is on PATH.
