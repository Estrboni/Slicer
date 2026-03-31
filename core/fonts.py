"""
Descubrimiento de fuentes TrueType en el sistema (Windows).
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import List, Optional, Tuple

# Fuentes populares para títulos (si existen); Anton se resuelve aparte
FONT_CANDIDATES = [
    "Anton-Regular.ttf",
    "Anton.ttf",
    "BebasNeue-Regular.ttf",
    "Oswald-Bold.ttf",
    "Oswald-Regular.ttf",
    "Montserrat-Bold.ttf",
    "Montserrat-ExtraBold.ttf",
    "Roboto-Bold.ttf",
    "Roboto-Black.ttf",
    "Impact.ttf",
    "Arial Black.ttf",
    "Bahnschrift.ttf",
    "Segoe UI Bold.ttf",
    "LeagueGothic-Regular.otf",
    "Barlow-Bold.ttf",
    "Poppins-Bold.ttf",
    "Raleway-Bold.ttf",
    "OpenSans-Bold.ttf",
    "LilitaOne-Regular.ttf",
    "Bangers-Regular.ttf",
    "PermanentMarker.ttf",
]


def _font_dirs() -> List[Path]:
    out: List[Path] = []
    windir = os.environ.get("WINDIR", r"C:\Windows")
    out.append(Path(windir) / "Fonts")
    local = os.environ.get("LOCALAPPDATA", "")
    if local:
        out.append(Path(local) / "Microsoft" / "Windows" / "Fonts")
    return out


def find_font_file(filename: str) -> Optional[str]:
    for d in _font_dirs():
        p = d / filename
        if p.is_file():
            return str(p)
    return None


def list_available_fonts() -> List[Tuple[str, str]]:
    """
    Retorna [(nombre_mostrar, ruta_absoluta), ...] ordenado por nombre.
    Solo archivos que existen en disco.
    """
    seen: set = set()
    pairs: List[Tuple[str, str]] = []
    for name in FONT_CANDIDATES:
        path = find_font_file(name)
        if path and path not in seen:
            seen.add(path)
            display = name.replace("-", " ").rsplit(".", 1)[0]
            pairs.append((display, path))
    pairs.sort(key=lambda x: x[0].lower())
    return pairs


def default_font_path(fallback_anton: Optional[str]) -> str:
    if fallback_anton and os.path.isfile(fallback_anton):
        return fallback_anton
    for name in ("Anton-Regular.ttf", "Anton.ttf"):
        p = find_font_file(name)
        if p:
            return p
    avail = list_available_fonts()
    return avail[0][1] if avail else ""
