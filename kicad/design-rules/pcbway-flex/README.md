# pcbway-flex

KiCad 10 design rules for PCBWay's flexible PCB (FPC) process. For any OpenDAP flex circuit built at PCBWay, such as flat cables between boards.

- Rules: [`pcbway-flex.kicad_dru`](pcbway-flex.kicad_dru), 12 rules, 8 of them **provisional** (below).
- Test board: [`test/`](test/), one failing and one passing object per rule.

## Process and stackup assumptions

- PCBWay FPC, adhesiveless polyimide, ENIG, coverlay, 1–12 layers on the capability page (16 on the order form) [P5, P13].
- Starting point: 2 layers for the faceplate cable (FH35C tail 0.2 mm with a PI stiffener) and 4 layers for the HAT flat cable (0.2–0.33 mm, air-gap stack-up as an option) [P14]. These layer counts are proposals. The standard stack-ups are `odw stackup` files in [`../../stackups/`](../../stackups/README.md).
- Finished copper: outer 9–88 µm, inner 12, 18 or 35 µm [P13]. PCBWay publishes one track/space figure for every flex layer and copper, so every rule applies to all copper layers.
- Coverlay is drawn on the solder-mask layers.

## Source

Published values come from PCBWay's capability pages, fetched on 2026-10-22 and recorded with their source keys in [`pcbway-capabilities.md`](../pcbway-capabilities.md) (flex table). Where PCBWay gives a normal value and a tighter limit, the rule uses this set's default; the limit is listed under [Floors](#floors-for-product-rules).

**Provisional values (2026-12-31).** PCBWay does not publish several figures a flex order depends on (see [Not published](#not-published)). Until its DFM review states them, each such rule takes the strictest of JLCPCB's published flex figure ([`jlcpcb-capabilities.md`](../jlcpcb-capabilities.md), J1) and PCBWay's rigid one. Those rules carry `PROVISIONAL` in their names; the DFM review at order time confirms or replaces each value, and a confirmed value drops the word.

| Key | Page |
|---|---|
| P1 | <https://www.pcbway.com/capabilities.html> |
| P5 | <https://www.pcbway.com/fpc-rigid-flex-pcb/flex-pcb.html> |
| P13 | <https://www.pcbway.com/flexible.aspx> |
| P14 | <https://www.pcbway.com/pcb_prototype/Stack_up_for_FPC.html> |
| J1 | <https://jlcpcb.com/capabilities/flex-pcb-capabilities>, fetched 2026-12-22 |

## Rules

| Rule | Applies to | Value | Source |
|---|---|---|---|
| Copper clearance | all copper, all layers | 3 mil | P5, P13 (set default) |
| Track width | tracks, all layers | 3 mil | P5, P13 (set default) |
| SMD pad to track (PROVISIONAL) | SMD pads and tracks | 0.15 mm | J1 (exposed pad to trace, coverlay opening to trace) |
| Through vias only (PROVISIONAL) | vias | no blind, buried or micro vias | J1, P5 (neither publishes any on flex) |
| Drill | pads and vias | ≥ 0.15 mm | P13 (hole/pad 0.15/0.35 mm) |
| Via pad diameter | vias | ≥ 0.35 mm | P13 |
| Plated hole annular ring (PROVISIONAL) | through-hole pads | ≥ 0.25 mm | J1 (recommended; 0.18 mm absolute). Replaces PCBWay's plated-hole pad ≥ 0.35 mm, which it exceeds |
| Hole to copper (PROVISIONAL) | every hole | ≥ 0.20 mm | J1 (NPTH to copper; via ring to trace ≥ 0.1 mm) |
| Via hole to hole (PROVISIONAL) | vias | ≥ 11 mil | P1 (rigid, vias ≤ 0.45 mm): no flex figure from either fab |
| Copper to outline (PROVISIONAL) | all copper | 0.30 mm | J1 (PCBWay publishes only its rigid 0.20 mm, P1). J1 allows 0.20 mm for gold fingers: a connector tail whose maker drawing needs less overrides the rule in its product rules, in a named tail area |
| Silkscreen line width (PROVISIONAL) | silk text | ≥ 0.15 mm | J1, P1 |
| Silkscreen text height (PROVISIONAL) | silk text | ≥ 1.0 mm | J1 (PCBWay rigid 0.8 mm, P1) |

Silk to pad (0.15 mm, J1) is the craft set's CRAFT-07, so it is not repeated here.

## Board Setup values

KiCad checks the solder mask (here, the coverlay) in Board Setup, not through custom rules. Set this in **Board Setup > Board Stackup > Solder Mask/Paste**:

| Setting | Value | Source |
|---|---|---|
| Solder mask minimum web width (coverlay bridge), PROVISIONAL | 0.5 mm; narrower bridges merge into one opening | J1 (PCBWay: 8 mil, P5) |
| Solder mask expansion (coverlay opening), PROVISIONAL | 0.10 mm per side; a flex project records it as `coverlay_expansion_mm = 0.10` in its `<project>.craft.toml` (CRAFT-208 and the fab package require it) | J1 (PCBWay publishes none) |

KiCad reports a web below the minimum as `solder_mask_bridge`; the test board checks this too. The DF40 receptacles (0.4 mm pitch, 0.20 mm lands, 0.20 mm gap) and the FH12 lands (0.5 mm pitch) sit below the 0.5 mm bridge, so each row gets one coverlay opening.

Also keep the Board Setup minimums (Constraints page) at or below the rule values: KiCad applies them on top of the custom rules.

## Not checkable by KiCad DRC

| Capability | Value | Source | How to check |
|---|---|---|---|
| Bend radius | Single layer 3–6 × thickness; two layers 7–10 ×; multilayer 10–15 × | P5 | `odw craft check` (craft standard §14): bend zones `BEND*` with their radius against the flex thickness (CRAFT-206), nothing that stiffens inside them (CRAFT-205) |
| Stiffeners | PI 0.05–0.25 mm; FR-4 0.2–1.5 mm; stainless steel 0.1–0.5 mm; aluminium 0.2–1.5 mm | P13 | Drawn on the stiffener layers with their thickness (CRAFT-201, CRAFT-202), parts only on them (CRAFT-203); the fab package exports one Gerber per stiffener layer and the flex table |
| Thickness tolerance | ±1.2 mil for two layers ≤ 12 mil; ±8 % for 12–32 mil (J1: ±0.03 mm in the gold-finger area) | P5, J1 | Mechanical drawing (the FH35C tail needs 0.2 ± 0.03 mm) |
| Outline tolerance | ±2 mil laser; ±2–6 mil punching | P5 | Mechanical drawing (FH35C outline 15.6 ± 0.05 mm) |
| Impedance | ±4 Ω (≤ 50 Ω); ±7 % (> 50 Ω) | P5 | Stack-up and PCBWay's impedance calculator; the rules are geometry only |
| Size | 0.0788 × 0.1576 in to 8.668 × 27.5 in | P5 | Outline |

## Floors for product rules

| Capability | Floor | Source |
|---|---|---|
| Track/space | 2/2 mil (page); 0.06 mm (order form) | P5, P13 |
| Mechanical hole | 4 mil | P5 |

## Not published

The flex page does not state these, and a flex order depends on them. Each is **UNVERIFIED** at PCBWay until its DFM review answers; the provisional value the rules or Board Setup use is in brackets, from J1 unless stated.

- Copper to the laser-cut outline, and contact finger to outline at a connector tail [0.30 mm; fingers 0.20 mm].
- Coverlay opening per side, its registration tolerance, and opening to adjacent trace [0.10 mm per side; 0.15 mm to a trace].
- Whether 8 mil is the coverlay web for both polyimide coverlay and LPI mask on flex, and what happens below it [0.5 mm, openings merged].
- Thickness tolerance at a ZIF tail with a polyimide stiffener (0.20 ± 0.03 mm and 0.30 ± 0.05 mm targets), and the stiffener and adhesive build that reaches it [±0.03 mm in the finger area].
- Stiffener adhesive: material, thickness, and whether it survives reflow after bonding [a heat-resistant tape, 0.05 mm].
- Stiffener position tolerance against the outline, and stiffener edge to outline.
- Hole to hole, hole to copper and annular ring on flex, for two and four layers [11 mil (P1, rigid); 0.20 mm; 0.25 mm].
- Blind, buried or laser vias on flex, and their sizes [through vias only].
- Silkscreen line width and text height on coverlay [0.15 mm; 1.0 mm].
- Impedance control and test on a two-layer adhesive flex, with the DK of adhesive and coverlay and the tolerance [P5: ±7 % above 50 Ω; Dk polyimide 3.3, coverlay 2.9 from J1].
- Selective hard gold on tail fingers beside ENIG lands, and gold thickness on flex [ENIG everywhere, 2 µin].
- Assembly on flex: 0.4 mm board-to-board and 0.5 mm FPC connectors on FR-4 or steel stiffeners; carrier, rails, fiducials, panel spacing [3 mm between pieces with metal stiffeners, 2 mm without].
- Flying-probe test of flex, and how the flex is held (PCBWay lists a 4-wire flying probe tester among its flex equipment, P5).
- The file set for stiffeners, bend lines and coverlay (per-layer Gerbers and a drawing).
- Flame class (UL 94), RoHS and REACH declarations of base, coverlay, adhesives, stiffeners and tapes (for release).

## Test board

`test/pcbway-flex-test.kicad_pcb` (2 copper layers) is generated from data, not drawn: `odw dru board` reads [`test/testboard.toml`](test/testboard.toml) and each rule's value from the rules file and places one object just past the limit (FAIL column) and one just inside it (PASS column), 0.01 mm either side, with the rule name on `Cmts.User`. `test/pcbway-flex-test.kicad_dru` is a symbolic link to the rules file, as KiCad needs `<project>.kicad_dru` next to the project. It also writes the project file and `pcbway-flex-test.expected.json`, the violations the check expects.

```sh
odw dru board design-rules/pcbway-flex/test/testboard.toml   # write the board
odw dru test design-rules/pcbway-flex/test/testboard.toml    # regenerate, compare, run the DRC check
```

Result with KiCad 10.0.7: 12 of 12 rules fired, 12 rule violations and 1 Board Setup violation (coverlay bridge), all in the FAIL column.

The test board fails DRC by design, so the `kicad-drc` pre-commit hook skips `design-rules/*/test/`.
