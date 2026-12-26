"""Where KiCad is, for libs/kicad's tools and tests: kicad-cli is $KICAD_CLI when set, else KiCad.app's
($KICAD_APP, default /Applications/KiCad/KiCad.app), else the first kicad-cli on PATH. The same order as the
Developer Toolkit's locator (tools core/kicad/kicadcli.py). Python 3.9, standard library only."""
import os
import shutil

DEFAULT_APP = "/Applications/KiCad/KiCad.app"


def app():
    """KiCad.app: $KICAD_APP, else the default install."""
    return os.environ.get("KICAD_APP") or DEFAULT_APP


def cli():
    """The kicad-cli to run, or None when there is none."""
    if os.environ.get("KICAD_CLI"):
        return os.environ["KICAD_CLI"]
    for c in (os.path.join(app(), "Contents", "MacOS", "kicad-cli"), shutil.which("kicad-cli")):
        if c and os.path.isfile(c) and os.access(c, os.X_OK):
            return c
    return None
