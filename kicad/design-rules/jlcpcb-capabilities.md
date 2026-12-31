# JLCPCB published flex capabilities

JLCPCB's flexible-PCB capability page, recorded as a second flex fab beside [`pcbway-capabilities.md`](pcbway-capabilities.md). The figures are copied from the page and cited by source key ([J1]). The `pcbway-flex` rule set takes its provisional values from them where the prototype fab publishes none (2026-12-31). A figure JLCPCB does not publish on that page is marked **not published**. Arithmetic on published figures is shown as such and is not a JLCPCB statement.

## Flex (FPC)

| Parameter | Value | Source |
|---|---|---|
| Layers | 1, 2 and 4 | J1 |
| Rigid-flex | Not offered | J1 |
| Base | Polyimide, 25 µm and 50 µm dielectric; adhesive and adhesiveless; adhesiveless recommended for flexibility and bend life; transparent PET (36 µm) builds for 1 and 2 layers | J1 |
| Copper | Single-sided 18 or 35 µm; double-sided and four-layer 12, 18 or 35 µm | J1 |
| Finished thickness, without stiffener | 25 µm PI: 1 layer 0.07 / 0.11 mm, 2 layers 0.11 / 0.12 / 0.2 mm; 50 µm PI: 1 layer 0.12 mm, 2 layers 0.19 mm; 4 layers 0.2 to 0.45 mm in 0.05 mm steps | J1 |
| Thickness tolerance | ±0.05 mm (stiffener ≤ 0.3 mm); ±0.1 mm (0.3–1.0 mm); ±10 % (above 1.0 mm); ±0.03 mm in the gold-finger area | J1 |
| Track/space | 3/3 mil on 12 µm (2/2 mil absolute limit); 3.5/3.5 mil on 18 µm; 4/4 mil on 35 µm | J1 |
| Track width tolerance | ±20 % | J1 |
| Pad to trace | Via ring to trace ≥ 0.1 mm; exposed pad to trace ≥ 0.15 mm | J1 |
| Holes | 0.1–6.5 mm, ±0.08 mm | J1 |
| Via hole / land | Regular 0.3 / 0.55 mm; 2 layers 0.10 / 0.3 mm and 4 layers 0.15 / 0.35 mm as an option; land at least 0.2 mm larger than the hole | J1 |
| Annular ring, plated holes | ≥ 0.25 mm recommended; 0.18 mm absolute | J1 |
| NPTH to copper | ≥ 0.20 mm | J1 |
| BGA | Pad ≥ 0.25 mm; pad to trace ≥ 0.2 mm | J1 |
| Coverlay | Yellow, black, white, transparent; 12.5 µm PI + 15 µm adhesive on 12–18 µm copper, 25 µm PI + 25 µm adhesive on 35 µm copper and on 50 µm PI | J1 |
| Coverlay opening | Expansion 0.1 mm per side; opening to trace ≥ 0.15 mm | J1 |
| Minimum coverlay bridge | 0.5 mm; narrower bridges are removed | J1 |
| Solder mask on flex | Not published as its own row ("same requirements as rigid PCBs" for holes, traces, soldermask and silkscreen) | J1 |
| Copper to outline | ≥ 0.3 mm; copper to slots ≥ 0.3 mm | J1 |
| Outline tolerance | ±0.1 mm; ±0.05 mm on request | J1 |
| Gold finger to outline | 0.2 mm | J1 |
| Slots | Plated ≥ 0.50 mm; non-plated not limited, ≥ 0.2 mm to copper | J1 |
| Stiffeners | PI 0.1, 0.15, 0.20, 0.225, 0.25 mm; FR-4 0.1, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.6 mm; stainless steel 0.1, 0.2, 0.3 mm (slightly magnetic) | J1 |
| Tapes | 3M 9077 (0.05 mm, heat-resistant); 3M 468 (0.13 mm, not heat-resistant); tesa 8854 (0.1 mm, heat-resistant) | J1 |
| EMI shielding film | 18 µm, black; coverlay openings let the ground plane reach the film | J1 |
| Bend radius | Single layer ≥ 6 × total thickness; multilayer ≥ 10 ×; dynamic ≥ 10–15 × with 1–2 layers of adhesiveless PI; no vias or pads in the bend area | J1 |
| Impedance | Control and measurement not offered (width control only); core PI εr 3.3 and coverlay εr 2.9 for calculation | J1 |
| Finish | ENIG, 1 or 2 µin gold | J1 |
| Silkscreen | Character height ≥ 1 mm; line ≥ 0.15 mm; to pad ≥ 0.15 mm | J1 |
| Assembly on flex | Offered; no limits published | J1 |
| Panel | 234 × 490 mm maximum (250 × 600 mm with rails); 2 mm between pieces, 3 mm with metal stiffeners | J1 |

## Consequences for rule sets

These follow from the figures above and from the part sheets. They are design-rule facts, not JLCPCB statements.

1. **Controlled impedance.** With no impedance control or measurement offered, a flex whose lines carry an impedance target checked by TDR cannot be built as specified on this process; it suits flexes without controlled-impedance lines.
2. **Fine-pitch coverlay.** The 0.5 mm coverlay bridge removes every bridge between 0.3 mm pads at 0.5 mm pitch (FH12) and between the DF40's 0.23 mm lands at 0.4 mm pitch: one opening per row.

## Not published

Flame rating of the base, coverlay, adhesive and stiffener materials; RoHS and REACH declarations of those materials; flex assembly limits; blind or laser vias on flex beyond the via option above.

## Sources

| Key | Page |
|---|---|
| J1 | Flex PCB capabilities, fetched 2026-12-22: <https://jlcpcb.com/capabilities/flex-pcb-capabilities> |
