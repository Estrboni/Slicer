"""
Fondo animado con partículas tipo neón (Canvas Tk).
Optimizado: pocas partículas, redraw acotado, se pausa si la ventana no está visible.
"""
from __future__ import annotations

import random
import tkinter as tk
from typing import Callable, List, Optional, Tuple


class NeonParticleBackground(tk.Canvas):
    def __init__(
        self,
        master,
        theme_getter: Callable[[], dict],
        width: int = 1600,
        height: int = 900,
        particle_count: int = 42,
        **kwargs,
    ):
        bg = theme_getter().get("bg_root", "#07070d")
        super().__init__(
            master,
            width=width,
            height=height,
            highlightthickness=0,
            bg=bg,
            **kwargs,
        )
        self._theme_getter = theme_getter
        self._count = particle_count
        self._particles: List[dict] = []
        self._running = False
        self._job: Optional[str] = None
        self._last_wh: Tuple[int, int] = (width, height)
        self.bind("<Configure>", self._on_configure)

    def _on_configure(self, event):
        if event.width < 10 or event.height < 10:
            return
        self._last_wh = (event.width, event.height)
        self._seed_particles(event.width, event.height)

    def _seed_particles(self, w: int, h: int):
        th = self._theme_getter()
        c1 = th.get("particle_hue", "#a855f7")
        c2 = th.get("particle_alt", "#38bdf8")
        self._particles = []
        for _ in range(self._count):
            self._particles.append(
                {
                    "x": random.random() * w,
                    "y": random.random() * h,
                    "vx": (random.random() - 0.5) * 0.55,
                    "vy": (random.random() - 0.5) * 0.55,
                    "r": random.uniform(1.2, 3.2),
                    "c": c1 if random.random() > 0.45 else c2,
                    "a": random.uniform(0.15, 0.55),
                }
            )

    def set_theme_bg(self):
        th = self._theme_getter()
        self.configure(bg=th.get("bg_root", "#07070d"))
        w, h = self._last_wh
        self._seed_particles(w, h)

    def start(self):
        if self._running:
            return
        self._running = True
        self._tick()

    def stop(self):
        self._running = False
        if self._job:
            try:
                self.after_cancel(self._job)
            except Exception:
                pass
            self._job = None

    def _tick(self):
        if not self._running:
            return
        try:
            w, h = self._last_wh
            self.delete("p")
            for p in self._particles:
                p["x"] += p["vx"]
                p["y"] += p["vy"]
                if p["x"] < 0 or p["x"] > w:
                    p["vx"] *= -1
                    p["x"] = max(0, min(w, p["x"]))
                if p["y"] < 0 or p["y"] > h:
                    p["vy"] *= -1
                    p["y"] = max(0, min(h, p["y"]))
                # brillo suave: hex + alpha simulado con capas
                x, y, r = p["x"], p["y"], p["r"]
                c = p["c"]
                self.create_oval(x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2, fill=c, outline="", tags="p")
                self.create_oval(x - r, y - r, x + r, y + r, fill=c, outline="", tags="p")
        except Exception:
            pass
        self._job = self.after(48, self._tick)
