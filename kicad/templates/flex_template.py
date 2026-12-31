#!/usr/bin/env python3
"""Generate the flex project template, templates/flex/: a KiCad 10 project for a flexible circuit that the
flex rules of the PCB craft standard (§14, RFC 0023) and the pcbway-flex rule set apply to from the start.

Run with KiCad's Python (it writes the board through pcbnew), then commit the files:
  /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 \\
      templates/flex_template.py [--check]

With --check nothing is written; the exit status is 1 if a file differs from the committed one.

What the template carries:
- flex.kicad_pcb: a two-layer board 0.156 mm thick (stack-up D4 of stackups/pcbway-flex-2l-0.156.toml) with
  the flex role layers enabled and named (CRAFT-201), the coverlay bridge as the solder-mask minimum web
  (8 mil, pcbway-flex README "Board Setup values"), a placeholder outline and the fabrication notes naming
  every CRAFT-212 term;
- flex.kicad_pro: the project, with the OpenDAP text variables;
- flex.craft.toml: process = "flex", the bend-zone thickness, the coverlay bridge; coverlay_expansion_mm is
  left for the fab's figure (not published);
- flex.dru.toml: the rule sources in composition order (fab flex rules, craft rules), for `odw dru compose`.
"""

import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "flex")
NAME = "flex"
THICKNESS_MM = 0.156       # stackups/pcbway-flex-2l-0.156.toml (P14 stack-up D4)
BRIDGE_MM = 0.2032         # 8 mil coverlay bridge (design-rules/pcbway-flex/README.md, P5, P13)
ROLES = {"User.11": "F.Stiffener.PI", "User.12": "B.Stiffener.PI", "User.13": "F.Stiffener.FR4",
         "User.14": "B.Stiffener.FR4", "User.15": "F.Stiffener.Steel", "User.16": "B.Stiffener.Steel",
         "User.17": "Bend.Lines", "User.18": "F.Shield", "User.19": "B.Shield"}   # CRAFT-201
NOTES = ("Fabrication notes (edit before ordering): flexible circuit, polyimide base, adhesive or adhesiveless "
         "build as the stack-up file; coverlay colour; stiffener material, side and thickness as drawn on the "
         "stiffener layers (t=); finished thickness 0.156 mm in the flex areas; bend zones as named rule areas "
         "BEND<n>_R<mm>_A<deg>_<S|D>.")

CRAFT = f"""# Craft check configuration of a flex project (odw craft check; craft standard §14, RFC 0023).
version = 1
target = "Q1"
process = "flex"
thickness_mm = {THICKNESS_MM}            # the flex in the bend zones: the stack-up's thickness (CRAFT-206)
coverlay_bridge_mm = {BRIDGE_MM}       # the fab's minimum coverlay bridge, 8 mil (CRAFT-208)
# coverlay_expansion_mm = ?      # the fab's coverlay opening per side: not published; record the fab's figure
#                                # here before the fab package (CRAFT-208)
"""

DRU = """# Rule sources of a flex project, in composition order: fab flex rules, craft rules, then the
# project's own rules (add hardware/rules/<project>.kicad_dru when it has them). "${ODAP_LIBS_DIR}/..."
# is the libs release the component pins (its component.toml, [consumes] libs); other paths are relative
# to the component folder. `odw dru compose` writes <project>.kicad_dru from this file; `odw dru check`
# fails when that file is stale.
version = 1
sources = [
  "${ODAP_LIBS_DIR}/kicad/design-rules/pcbway-flex/pcbway-flex.kicad_dru",
  "${ODAP_LIBS_DIR}/kicad/design-rules/opendap-craft/opendap-craft.kicad_dru",
]
"""


def project():
    pro = {"meta": {"filename": NAME + ".kicad_pro", "version": 3},
           "text_variables": {"OPENDAP_PROJECT": "<project>", "OPENDAP_BOARD": "<flex circuit>",
                              "OPENDAP_LICENCE": "CERN-OHL-S-2.0",
                              "OPENDAP_SOURCE": "github.com/opendap-project/<repository>"},
           "sheets": [], "libraries": {"pinned_footprint_libs": [], "pinned_symbol_libs": []}}
    return json.dumps(pro, indent=2) + "\n"


def board(path):
    import pcbnew
    pcbnew.KIID.SeedGenerator(23)
    b = pcbnew.NewBoard(path)
    mm = pcbnew.FromMM
    ls = b.GetEnabledLayers()
    for k in ROLES:
        ls.AddLayer(getattr(pcbnew, k.replace(".", "_")))
    b.SetEnabledLayers(ls)
    for k, name in ROLES.items():
        b.SetLayerName(getattr(pcbnew, k.replace(".", "_")), name)
    ds = b.GetDesignSettings()
    ds.SetBoardThickness(mm(THICKNESS_MM))
    ds.m_SolderMaskMinWidth = mm(BRIDGE_MM)
    ds.m_SolderMaskExpansion = 0
    s = pcbnew.PCB_SHAPE(b)
    s.SetShape(pcbnew.SHAPE_T_RECT)
    s.SetStart(pcbnew.VECTOR2I(mm(100), mm(80)))
    s.SetEnd(pcbnew.VECTOR2I(mm(140), mm(100)))
    s.SetWidth(mm(0.05))
    s.SetLayer(pcbnew.Edge_Cuts)
    b.Add(s)
    t = pcbnew.PCB_TEXT(b)
    t.SetText(NOTES)
    t.SetLayer(pcbnew.Cmts_User)
    t.SetPosition(pcbnew.VECTOR2I(mm(100), mm(110)))
    t.SetTextSize(pcbnew.VECTOR2I(mm(1.0), mm(1.0)))
    t.SetTextThickness(mm(0.15))
    t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    b.Add(t)
    pcbnew.SaveBoard(path, b)
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def files(tmp):
    return {NAME + ".kicad_pcb": board(os.path.join(tmp, NAME + ".kicad_pcb")),
            NAME + ".kicad_pro": project(), NAME + ".craft.toml": CRAFT, NAME + ".dru.toml": DRU}


def main(argv):
    check = "--check" in argv
    with tempfile.TemporaryDirectory() as tmp:
        out = files(tmp)
    stale = []
    for name, body in out.items():
        target = os.path.join(OUT, name)
        if check:
            if not os.path.exists(target) or open(target, encoding="utf-8").read() != body:
                stale.append(target)
        else:
            os.makedirs(OUT, exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(body)
    for s in stale:
        print("flex_template: stale: %s (run templates/flex_template.py)" % s, file=sys.stderr)
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
