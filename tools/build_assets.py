#!/usr/bin/env python3
"""Regenerate every SVG in assets/profile/.  Needs: pip install fonttools
Run from the repository root:  python3 tools/build_assets.py
Fonts: Barlow, SIL Open Font License 1.1 (see tools/OFL.txt)."""
import cmath, math, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "assets" / "profile"
THEMES = {
    "light": dict(bg="#F3F5F8", ink="#14213D", mute="#4F5D75", rule="#BCC6D6", blue="#1F4FD8", amber="#A8470F", fill="#E3E9F4"),
    "dark":  dict(bg="#0F1A2E", ink="#E8EEF8", mute="#9EACC4", rule="#33425F", blue="#7EA6FF", amber="#F0A25E", fill="#1A2845"),
}
FONTS = {k: TTFont(HERE / f"{v}.ttf") for k, v in
         dict(r="Barlow-Regular", m="Barlow-Medium", h="BarlowSemiCondensed-SemiBold").items()}

def width(s, size, f="r"):
    font = FONTS[f]; cmap = font.getBestCmap()
    return sum(font["hmtx"][cmap[ord(c)]][0] for c in s) * size / font["head"].unitsPerEm

class Svg:
    def __init__(self, w, h, theme, label):
        self.w, self.h, self.c, self.label = w, h, THEMES[theme], label
        self.body, self.glyphs, self.css = [], {}, ""
        self.rect(0, 0, w, h, fill="bg")
        self.rect(6, 6, w - 12, h - 12, stroke="rule")
    def col(self, v): return self.c.get(v, v)
    def rect(self, x, y, w, h, fill="none", stroke="none", sw=1, extra=""):
        self.body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{self.col(fill)}" stroke="{self.col(stroke)}" stroke-width="{sw}" {extra}/>')
    def line(self, x1, y1, x2, y2, stroke="rule", sw=1, extra=""):
        self.body.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{self.col(stroke)}" stroke-width="{sw}" fill="none" {extra}/>')
    def path(self, pts, stroke="blue", sw=2):
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        self.body.append(f'<path d="{d}" stroke="{self.col(stroke)}" stroke-width="{sw}" fill="none" stroke-linejoin="round"/>')
    def text(self, x, y, s, size=18, f="r", fill="ink", anchor="start"):
        font = FONTS[f]; cmap = font.getBestCmap(); gs = font.getGlyphSet()
        k = size / font["head"].unitsPerEm
        x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * width(s, size, f)
        uses, pen_x = [], 0
        for ch in s:
            g = cmap[ord(ch)]; key = f + str(ord(ch))
            if key not in self.glyphs:
                p = SVGPathPen(gs); gs[g].draw(p); self.glyphs[key] = p.getCommands()
            uses.append(f'<use href="#{key}" x="{pen_x}"/>'); pen_x += font["hmtx"][g][0]
        self.body.append(f'<g fill="{self.col(fill)}" transform="translate({x:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})">{"".join(uses)}</g>')
    def save(self, name):
        defs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in self.glyphs.items())
        style = f"<style>{self.css}</style>" if self.css else ""
        (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{self.label}">{style}<defs>{defs}</defs>{"".join(self.body)}</svg>\n')

# ---------- hero: one signal, shown continuous, sampled, then quantised ----------
def signal(t): return math.sin(2*math.pi*3*t) * 0.72 + math.sin(2*math.pi*7*t + 0.6) * 0.28

def hero(theme, narrow):
    W, H = (420, 430) if narrow else (900, 390)
    s = Svg(W, H, theme, "blacfangs (iann), Electronics and Instrumentation Engineering undergraduate")
    x = 30
    s.text(x, 92 if narrow else 112, "blacfangs", 82 if narrow else 112, "h")
    if narrow:
        for i, t in enumerate(["Electronics and Instrumentation", "Engineering undergraduate"]):
            s.text(x, 134 + i*27, t, 22, "m")
        s.text(x, 202, "I like knowing what happens", 22, fill="blue")
        s.text(x, 229, "beneath the interface.", 22, fill="blue")
        top, mid, amp = 250, 325, 55
    else:
        s.text(W - 30, 66, "iann", 30, "m", "mute", "end")
        s.text(x, 158, "Electronics and Instrumentation Engineering undergraduate", 25, "m")
        s.text(x, 194, "I like knowing what happens beneath the interface.", 23, fill="blue")
        top, mid, amp = 220, 287, 50
    x0, x1 = 30, W - 30; span = x1 - x0; a, b = x0 + span/3, x0 + 2*span/3
    at = lambda px: mid - amp * signal((px - x0) / span)
    s.line(x0, mid, x1, mid)
    for div in (a, b): s.line(div, top, div, mid + amp + 12, extra='stroke-dasharray="3 4"')
    s.path([(x0 + i*(a-x0)/140, at(x0 + i*(a-x0)/140)) for i in range(141)], "ink", 2.5)
    step = 7 if narrow else 11
    px = a + step/2
    while px < b:
        s.line(px, mid, px, at(px), "blue", 1.5)
        s.body.append(f'<circle cx="{px:.1f}" cy="{at(px):.1f}" r="{2.4 if narrow else 3}" fill="{s.col("blue")}"/>'); px += step
    pts, px, q = [], b, amp/4
    while px < x1 - 0.1:
        e = min(px + step, x1); y = mid - round((mid - at(px)) / q) * q
        pts += [(px, y), (e, y)]; px = e
    s.path(pts, "amber", 2.5)
    for cx, t in ((x0+span/6, "continuous"), (x0+span/2, "sampled"), (x0+5*span/6, "quantised")):
        s.text(cx, H - 20, t, 17, fill="mute", anchor="middle")
    s.line(x0, top, x0, mid + amp, "blue", 1.5, 'class="cur"')
    s.css = f".cur{{animation:c 9s linear infinite;opacity:.6}}@keyframes c{{to{{transform:translateX({span}px)}}}}@media(prefers-reduced-motion:reduce){{.cur{{display:none}}}}"
    s.save(f"hero-{'narrow' if narrow else 'wide'}-{theme}.svg")

# ---------- layer map ----------
LAYERS = [
    ("Interface and play", ["Parallax Chess", "Midnight Ace", "Minefield"]),
    ("Data and computation", ["NacreDB", "SPECTRA", "LoopForge", "ReverseOCR"]),
    ("Communication", ["Sockets App"]),
    ("Machine", ["BareSnake OS"]),
    ("Circuits", ["LIC notes", "NanoScope (planned)"]),
    ("Physical parts", ["TO-220 heatsink", "NEMA 17 bracket"]),
]
def layers(theme, narrow):
    W = 420 if narrow else 900; size = 18
    left = 30 if narrow else 270
    rows, y = [], 24
    for name, items in LAYERS:
        head = 30 if narrow else 0
        cx, cy, chips = left, y + head, []
        for it in items:
            w = width(it, size, "m") + 28
            if cx + w > W - 24: cx, cy = left, cy + 46
            chips.append((cx, cy, w, it)); cx += w + 10
        rows.append((name, y, cy + 38, chips)); y = cy + 38 + 30
    s = Svg(W, int(y - 6), theme, "Projects grouped by layer, from physical parts at the bottom to interface and play at the top: " + "; ".join(f"{n}: {', '.join(i)}" for n, i in LAYERS))
    for n, (name, y0, y1, chips) in enumerate(rows):
        s.text(30, y0 + 24 if not narrow else y0 + 19, name, 22, "h", "blue" if not narrow else "mute")
        for x, cy, w, it in chips:
            planned = "planned" in it
            s.rect(x, cy, w, 38, fill="none" if planned else "fill", stroke="amber" if planned else "rule", extra='stroke-dasharray="5 4"' if planned else "")
            s.text(x + 14, cy + 25, it, size, "m", "amber" if planned else "ink")
        if n < len(rows) - 1: s.line(30, y1 + 15, W - 30, y1 + 15)
    s.save(f"layers-{'narrow' if narrow else 'wide'}-{theme}.svg")

# ---------- figures ----------
def nacre(s):
    s.text(24, 42, "What COMMIT has to do", 24, "h")
    steps = [("Changed pages", "held in memory"), ("Append to WAL", "page images + record"), ("fsync the log", "commit point"), ("Write database", "synced at checkpoint")]
    for i, (a, b) in enumerate(steps):
        y = 68 + i*56; hot = i == 2
        s.rect(24, y, 592, 44, fill="fill", stroke="amber" if hot else "rule", sw=2 if hot else 1)
        s.text(44, y + 29, a, 21, "m"); s.text(596, y + 29, b, 19, fill="amber" if hot else "mute", anchor="end")
        if i < 3: s.line(320, y + 44, 320, y + 56, "blue", 2)

WINDOWS = [("Rectangular", lambda p: 1, "mute"), ("Hann", lambda p: .5 - .5*math.cos(p), "blue"),
           ("Blackman", lambda p: .42 - .5*math.cos(p) + .08*math.cos(2*p), "amber")]
def spectra(s):
    s.text(24, 42, "Window leakage, N = 64", 24, "h")
    X = lambda b: 70 + b/8*546; Y = lambda d: 70 + (-d)/80*190
    for d in (0, -20, -40, -60, -80):
        s.line(70, Y(d), 616, Y(d)); s.text(60, Y(d)+5, f"{d} dB" if d == 0 else str(d), 15, fill="mute", anchor="end")
    for name, fn, col in WINDOWS:
        w = [fn(2*math.pi*n/64) for n in range(64)]
        pts = []
        for i in range(641):
            b = i/80
            m = abs(sum(v*cmath.exp(-2j*math.pi*b*n/64) for n, v in enumerate(w))) / sum(w)
            pts.append((X(b), Y(max(-80, 20*math.log10(m + 1e-12)))))
        s.path(pts, col, 2)
    for b in range(0, 9, 2): s.text(X(b), 280, str(b), 15, fill="mute", anchor="middle")
    s.text(616, 306, "offset from the tone, in bins", 15, fill="mute", anchor="end")
    for i, (name, _, col) in enumerate(WINDOWS):
        s.line(70 + i*120, 301, 90 + i*120, 301, col, 3); s.text(96 + i*120, 306, name, 15)

def step(kp, ki, kd, T=20.0, dt=0.005):
    tau = kd/(20*kp)
    nc = [kp*tau + kd, kp + ki*tau, ki]                        # s^2, s, 1
    d = [tau, 1 + 3*tau, 3 + 3*tau, 3 + tau, 1, 0]             # s(tau s+1)(s+1)^3
    for i, v in enumerate(nc): d[3+i] += v
    a = [v/d[0] for v in d[1:]]; c = [0, 0] + [v/d[0] for v in nc]
    f = lambda x: [1 - sum(ai*xi for ai, xi in zip(a, x))] + x[:4]
    x, out = [0.0]*5, []
    for i in range(int(T/dt) + 1):
        out.append((i*dt, sum(ci*xi for ci, xi in zip(c, x))))
        k1 = f(x); k2 = f([v+dt/2*k for v, k in zip(x, k1)])
        k3 = f([v+dt/2*k for v, k in zip(x, k2)]); k4 = f([v+dt*k for v, k in zip(x, k3)])
        x = [v+dt/6*(p+2*q+2*r+t) for v, p, q, r, t in zip(x, k1, k2, k3, k4)]
    return out

def loopforge(s):
    s.text(24, 42, "Auto-tuned PID on 1/(s+1)³", 24, "h")
    X = lambda t: 60 + t/20*556; Y = lambda v: 275 - v/1.6*210
    for v in (0, .5, 1, 1.5):
        s.line(60, Y(v), 616, Y(v), extra='stroke-dasharray="4 4"' if v == 1 else "")
        s.text(50, Y(v)+5, str(v), 15, fill="mute", anchor="end")
    res = step(4.80, 2.65, 2.18)
    s.path([(X(t), Y(v)) for t, v in res[::10]], "blue", 3)
    peak = max(res, key=lambda p: p[1])
    print(f"  PID overshoot check: {100*(peak[1]-1):.1f} % (LoopForge README: 41.6 %)")
    s.line(X(peak[0]), Y(peak[1]), 196, Y(peak[1]), "amber")
    s.text(204, Y(peak[1])+6, f"{100*(peak[1]-1):.1f} % overshoot", 19, "m", "amber")
    s.text(616, 304, "time, 0 to 20 s", 15, fill="mute", anchor="end")

def sockets(s):
    s.text(24, 42, "One SKP/1 frame", 24, "h")
    parts = [("magic", "2", 68), ("ver", "1", 52), ("type", "1", 56), ("length", "4", 88), ("session id", "16", 160), ("payload", "n", 168)]
    x = 24
    for i, (n, b, w) in enumerate(parts):
        s.rect(x, 82, w, 70, fill="fill" if i < 5 else "none", stroke="blue" if i < 5 else "amber", sw=1.5)
        s.text(x + w/2, 125, n, 18, "m", anchor="middle"); s.text(x + w/2, 176, b, 18, fill="mute", anchor="middle"); x += w
    s.text(24, 214, "Sizes in bytes. A TCP read can end anywhere in this,", 19)
    s.text(24, 240, "so the receiver buffers until all 24 + n bytes arrive.", 19)
    s.text(24, 282, "Carried inside TLS.", 19, fill="mute")

def baresnake(s):
    s.text(24, 42, "Physical memory map", 24, "h")
    rows = [("0x07C00", "stage 1 boot sector, 512 bytes"), ("0x07E00", "stage 2, including the GDT"),
            ("0x10000", "kernel image, then .bss"), ("0x80000", "linker limit for .bss"),
            ("0x90000", "stack top, grows down"), ("0xB8000", "VGA text buffer")]
    for i, (a, t) in enumerate(rows):
        y = 60 + i*40; hot = a == "0x80000"
        s.rect(150, y, 466, 34, fill="fill", stroke="amber" if hot else "rule")
        s.text(130, y + 23, a, 19, "m", "amber" if hot else "blue", "end"); s.text(166, y + 23, t, 18)
    s.text(616, 318, "not to scale", 15, fill="mute", anchor="end")

def heatsink(s):
    s.text(24, 42, "Cross-section, dimensions in mm", 24, "h")
    k = 17; W, H, base, fin, gap, ch = 19.05, 9.65, 2.5, 1.2, 3.125, 8.0
    x0, y0 = (640 - W*k)/2, 76; yb = y0 + (H - base)*k; y1 = y0 + H*k
    xs = [0, fin, fin+gap, 2*fin+gap, 2*fin+gap+ch, 3*fin+gap+ch, W-fin, W]
    pts = [(0, y1), (0, y0)]
    for i in range(0, 8, 2):
        pts += [(xs[i], y0), (xs[i+1], y0)]
        if i < 6: pts += [(xs[i+1], yb), (xs[i+2], yb)]
    pts += [(W, y1)]
    d = "M" + "L".join(f"{x0+x*k:.1f} {y:.1f}" for x, y in pts) + "Z"
    s.body.append(f'<path d="{d}" fill="{s.col("fill")}" stroke="{s.col("ink")}" stroke-width="2"/>')
    def dim(ax, ay, bx, by): s.line(ax, ay, bx, by, "blue", 1.5)
    dim(x0, y1+22, x0+W*k, y1+22); s.text(320, y1+46, "19.05", 19, "m", "blue", "middle")
    dim(x0-22, y0, x0-22, y1); s.text(x0-32, (y0+y1)/2+6, "9.65", 19, "m", "blue", "end")
    dim(x0+W*k+22, yb, x0+W*k+22, y1); s.text(x0+W*k+32, (yb+y1)/2+6, "2.5 base", 19, "m", "blue")
    s.text(320, yb-16, "8.0 channel", 17, fill="mute", anchor="middle")
    s.text(616, 318, "hole, fillets and chamfers omitted", 15, fill="mute", anchor="end")

FIGS = [
    (nacre, "NacreDB commit path: changed pages, write-ahead log, fsync as the commit point, then the database file"),
    (spectra, "Frequency response of rectangular, Hann and Blackman windows at N = 64"),
    (loopforge, "Closed-loop step response of auto-tuned PID on a third-order lag, about 42 percent overshoot"),
    (sockets, "SKP/1 frame: magic, version, type, length, session id and payload"),
    (baresnake, "BareSnake OS physical memory map"),
    (heatsink, "TO-220 heatsink cross-section: 19.05 mm wide, 9.65 mm high, 2.5 mm base, four fins"),
]
for theme in THEMES:
    for narrow in (False, True):
        hero(theme, narrow); layers(theme, narrow)
    for fn, label in FIGS:
        s = Svg(640, 330, theme, label); fn(s); s.save(f"fig-{fn.__name__}-{theme}.svg")
print("done")
