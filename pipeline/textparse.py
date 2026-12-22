from __future__ import annotations

import re

_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def _to_number(raw: str) -> float:
    raw = raw.strip()
    if "," in raw and "." in raw:
        return float(raw.replace(".", "").replace(",", "."))
    if "," in raw:
        parts = raw.split(",")
        if len(parts) == 2 and len(parts[1]) in (1, 2):
            return float(raw.replace(",", "."))   # decimal comma
        return float(raw.replace(",", ""))         # thousands sep
    if "." in raw:
        parts = raw.split(".")
        if len(parts) == 2 and len(parts[1]) in (1, 2):
            return float(raw)                      # decimal point
        return float(raw.replace(".", ""))         # thousands sep
    return float(raw)


def parse_amount(text: str) -> float | None:
    t = text.strip()
    m = re.search(r"(?:Rp|IDR)\s*(\d{1,3}(?:[.,]\d{3})+(?:[.,]\d{1,2})?|\d+(?:[.,]\d{1,2})?)", t, re.I)
    if m:
        return _to_number(m.group(1))
    m = re.search(r"\d{1,3}(?:[.,]\d{3})+", t)      # bare thousands-grouped number
    if m:
        return _to_number(m.group(0))
    return None


def parse_date(text: str) -> str | None:
    t = text.strip()
    m = re.search(r"(\d{1,2})[/-](\d{1,2})[/-](\d{4})", t)
    if m:
        d, mo, y = int(m[1]), int(m[2]), int(m[3])
        if 1 <= d <= 31 and 1 <= mo <= 12:
            return f"{y:04d}-{mo:02d}-{d:02d}"
    m = re.search(r"(?<!\d)(\d{1,2})\s+([A-Za-z]{3,9})(?:\s+(\d{4}))?", t)
    if m:
        d = int(m[1])
        mon = _MONTHS.get(m[2][:3].lower())
        if mon and m[3]:
            return f"{int(m[3]):04d}-{mon:02d}-{d:02d}"
    return None


def parse_time(text: str) -> str | None:
    m = re.search(r"(\d{1,2})[:.](\d{2})(?::\d{2})?", text)
    if not m:
        return None
    h, mi = int(m[1]), int(m[2])
    if 0 <= h <= 23 and 0 <= mi <= 59:
        return f"{h:02d}:{mi:02d}"
    return None
