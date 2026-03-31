"""
Paleta y utilidades de tema (claro / oscuro) para la UI.
"""
from __future__ import annotations

from typing import Any, Dict, Tuple

# Cada tema: colores alineados con CustomTkinter + acentos tipo neón / editorial
THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "name": "Neon Cyber",
        "accent": "#ff0080",
        "accent_glow": "#ff1493",
        "accent_hover": "#ff69b4",
        "bg_root": "#0a0a0a",
        "bg_panel": "#1a1a1a",
        "bg_card": "#2a2a2a",
        "bg_elevated": "#333333",
        "bg_input": "#1a1a1a",
        "border": "#444444",
        "border_accent": "#ff0080",
        "text_primary": "#ffffff",
        "text_sec": "#cccccc",
        "text_muted": "#888888",
        "success": "#00ff00",
        "warning": "#ffff00",
        "danger": "#ff0000",
        "particle_hue": "#ff0080",
        "particle_alt": "#00ffff",
        "overlay_scrim": "#000000",
    },
    "light": {
        "name": "Crystal Light",
        "accent": "#ff6b6b",
        "accent_glow": "#ff8e8e",
        "accent_hover": "#ff5252",
        "bg_root": "#f8f9fa",
        "bg_panel": "#ffffff",
        "bg_card": "#f1f3f4",
        "bg_elevated": "#e8eaed",
        "bg_input": "#ffffff",
        "border": "#dadce0",
        "border_accent": "#ff6b6b",
        "text_primary": "#202124",
        "text_sec": "#5f6368",
        "text_muted": "#80868b",
        "success": "#34a853",
        "warning": "#fbbc04",
        "danger": "#ea4335",
        "particle_hue": "#ff6b6b",
        "particle_alt": "#4ecdc4",
        "overlay_scrim": "#ffffff",
    },
}

SEGMENT_COLORS_DARK = [
    "#a855f7", "#3b82f6", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6",
]
SEGMENT_COLORS_LIGHT = [
    "#7c3aed", "#2563eb", "#059669", "#d97706", "#dc2626", "#6d28d9",
]


def get_theme(mode: str) -> Dict[str, str]:
    m = mode if mode in THEMES else "dark"
    return dict(THEMES[m])


def segment_colors_for(mode: str) -> list:
    return SEGMENT_COLORS_LIGHT if mode == "light" else SEGMENT_COLORS_DARK


def ctk_appearance_for(mode: str) -> str:
    return "light" if mode == "light" else "dark"


def interpolate_color(c1: str, c2: str, t: float) -> str:
    """Interpola dos hex #RRGGBB (t en 0..1)."""
    t = max(0.0, min(1.0, t))

    def hx(s: str) -> Tuple[int, int, int]:
        s = s.lstrip("#")
        return int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)

    a, b = hx(c1), hx(c2)
    r = int(a[0] + (b[0] - a[0]) * t)
    g = int(a[1] + (b[1] - a[1]) * t)
    b_ = int(a[2] + (b[2] - a[2]) * t)
    return f"#{r:02x}{g:02x}{b_:02x}"
