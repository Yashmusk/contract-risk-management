import re
from pathlib import Path

try:
    import pymupdf  # fast; compiled library
except Exception:  # noqa: BLE001  e.g. blocked by an Application Control policy
    pymupdf = None


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\u200b", "")).strip()


def read_pages(pdf: Path) -> list[str]:
    if pymupdf is not None:
        try:
            return [p.get_text() for p in pymupdf.open(pdf)]
        except Exception:  # noqa: BLE001
            pass
    from pypdf import PdfReader  # pure-Python fallback, needs no compiled DLL
    return [(pg.extract_text() or "") for pg in PdfReader(str(pdf)).pages]


def tagged(pages: list[str]) -> str:
    return "\n".join(f"[page {i}]\n{t.strip()}" for i, t in enumerate(pages, 1))


def locate(quote: str, pages: list[str], claimed_page: int | None = None):
    """Return the page number where the quote appears verbatim, else None.
    Prefer the claimed page; fall back to any page."""
    q = norm(quote)
    if not q:
        return None
    try:  # the model sometimes returns the page as text ("2") or null
        claimed_page = int(claimed_page) if claimed_page is not None else None
    except (TypeError, ValueError):
        claimed_page = None
    normed = [norm(p) for p in pages]
    if claimed_page and 1 <= claimed_page <= len(pages) and q in normed[claimed_page - 1]:
        return claimed_page
    for i, t in enumerate(normed, 1):
        if q in t:
            return i
    return None
