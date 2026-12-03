"""Make the PowerPoint deck optional, so a blocked 'lxml' DLL does not stop the risk analysis.
Run once from the project root:  python scripts/patch_optional_deck.py"""
from pathlib import Path

r = Path("agents/reporter_agent.py"); s = r.read_text(encoding="utf-8")
if "PPTX_OK" not in s:
    s = s.replace("from pptx import Presentation\nfrom pptx.dml.color import RGBColor\nfrom pptx.util import Inches, Pt\n",
"""try:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.util import Inches, Pt
    PPTX_OK = True
except Exception:  # noqa: BLE001  e.g. lxml blocked by an Application Control policy
    PPTX_OK = False
""")
    s = s.replace("NAVY, GREY = RGBColor(0x1F, 0x2A, 0x44), RGBColor(0x55, 0x5B, 0x66)\nBAND_COLOR = {",
                  "if PPTX_OK:\n  NAVY, GREY = RGBColor(0x1F, 0x2A, 0x44), RGBColor(0x55, 0x5B, 0x66)\n  BAND_COLOR = {")
    s = s.replace('"Low": RGBColor(0x2E, 0x8B, 0x57)}', '"Low": RGBColor(0x2E, 0x8B, 0x57)}', 1)
    s = s.replace("def build_deck(slides: list[dict], summary: dict, path: Path) -> None:\n",
                  "def build_deck(slides: list[dict], summary: dict, path: Path) -> None:\n    if not PPTX_OK:\n        raise RuntimeError(\"python-pptx unavailable (blocked library); deck skipped\")\n")
    r.write_text(s, encoding="utf-8", newline="\n")
o = Path("agents/orchestrator.py"); t = o.read_text(encoding="utf-8")
if "deck skipped" not in t:
    t = t.replace('        reporter_agent.build_deck(slides, summary, out / "executive_deck.pptx")',
'''        try:
            reporter_agent.build_deck(slides, summary, out / "executive_deck.pptx")
        except RuntimeError as e:
            print(f"  [warning] {e}")''')
    o.write_text(t, encoding="utf-8", newline="\n")
print("patched")
