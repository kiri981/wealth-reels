"""Beste Trade-Idee des Tages als Reel: Hook-Intro (Pips-Zähler | Benachrichtigung | Gold-Blitz) + echter Chart mit Zone/SL/TP + Ergebnis.

python3 best_trade.py <trade.json> <kerzen.json> <out.mp4> <stil: zaehler|benachrichtigung|blitz>
trade.json: {"side":"BUY","lo":3600,"hi":3605,"sl":3595,"tp":3615,"tp_label":"TP2","pips":90,"t_entry":<unix>,"t_exit":<unix>,"time":"17:14"}
kerzen.json: [[t,o,h,l,c], ...] (5-Min.-Kerzen aus hub_candles, Zeitraum um den Trade)
Nur echte Daten: Pips/TP müssen vorher gegen die Kerzen geprüft sein (der Aufrufer). Kein Wort „Signal“.
Danach Kevins echter Abschluss-Clip per face_wrap.py (ohne Einstieg).
"""
import json, math, os, subprocess, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.io import wavfile

W, H, FPS, SR = 1080, 1920, 30, 44100
GOLD = (232, 181, 74); WHITE = (244, 244, 246); MUTED = (150, 156, 170); RED = (255, 92, 95); GREEN = (43, 214, 123); BG = (10, 12, 18)
FD = "/usr/share/fonts/opentype/inter/"
F = lambda n, s: ImageFont.truetype(FD + n, s)
TR = json.load(open(sys.argv[1])); C = json.load(open(sys.argv[2])); OUT = sys.argv[3]; STYLE = sys.argv[4] if len(sys.argv) > 4 else "zaehler"
SIDE = TR["side"].upper(); DIRN = 1 if SIDE == "BUY" else -1
ENTRY = TR.get("entry") or (TR["hi"] if SIDE == "BUY" else TR["lo"]); EXIT = TR["tp"]; PIPS = int(TR["pips"])
ZONE = f"{min(TR['lo'], TR['hi']):g}–{max(TR['lo'], TR['hi']):g}" if TR["lo"] != TR["hi"] else f"{TR['lo']:g}"
LOGO = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand", "logo.png")).convert("RGBA")
LOGO = LOGO.resize((300, int(LOGO.height * 300 / LOGO.width)), Image.LANCZOS)


def ease(t): return 1 - (1 - min(1, max(0, t))) ** 3
def back(t, s=1.7): t = min(1, max(0, t)); t -= 1; return t * t * ((s + 1) * t + s) + 1


# ---------- Screenshot (echte 5-Min.-Kerzen vom 22.12., Trade als BEISPIEL) ----------
def screenshot():
    w, h = 960, 1300
    im = Image.new("RGB", (w, h), (14, 17, 24)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=36, outline=(40, 46, 60), width=3)
    d.text((40, 36), "XAUUSD · 5M", font=F("Inter-Bold.otf", 40), fill=WHITE)
    import datetime as _dt
    d.text((w - 40, 40), _dt.datetime.fromtimestamp(TR["t_entry"], _dt.timezone(_dt.timedelta(hours=2))).strftime("%d.%m. %H:%M"), font=F("Inter-SemiBold.otf", 34), fill=MUTED, anchor="ra")
    top, bot, left, right = 140, 980, 40, w - 140
    hi = max([x[2] for x in C] + [TR["sl"], EXIT]) + 3; lo = min([x[3] for x in C] + [TR["sl"], EXIT]) - 3
    Y = lambda p: top + (hi - p) / (hi - lo) * (bot - top)
    for k in range(6):
        p = lo + (hi - lo) * k / 5; y = Y(p); d.line((left, y, right, y), fill=(30, 35, 48), width=2)
        d.text((right + 14, y), f"{p:.0f}", font=F("Inter-Medium.otf", 26), fill=MUTED, anchor="lm")
    n = len(C); cw = (right - left) / n
    for i, (t, o, hh, ll, c) in enumerate(C):
        x = left + i * cw + cw / 2; col = GREEN if c >= o else RED
        d.line((x, Y(hh), x, Y(ll)), fill=col, width=2)
        d.rectangle((x - cw * 0.32, Y(max(o, c)), x + cw * 0.32, max(Y(min(o, c)), Y(max(o, c)) + 2)), fill=col)
    ei = min(range(n), key=lambda i: abs(C[i][0] - TR["t_entry"]))
    xi = min(range(n), key=lambda i: abs(C[i][0] - TR["t_exit"]))
    zt, zb = Y(max(TR["lo"], TR["hi"])), Y(min(TR["lo"], TR["hi"]))
    d2 = ImageDraw.Draw(im, "RGBA"); d2.rectangle((left + ei * cw, zt, right, max(zb, zt + 6)), fill=GOLD + (45,))
    d.ellipse((left + xi * cw + cw / 2 - 14, Y(EXIT) - 14, left + xi * cw + cw / 2 + 14, Y(EXIT) + 14), outline=GREEN, width=5)
    for p, lab, col in ((ENTRY, f"{SIDE} {ENTRY:g}", GOLD), (EXIT, f"{TR.get('tp_label','TP')} {EXIT:g}", GREEN), (TR["sl"], f"SL {TR['sl']:g}", RED)):
        y = Y(p); x0 = left + ei * cw
        for xx in range(int(x0), right, 22): d.line((xx, y, xx + 12, y), fill=col, width=3)
        d.rounded_rectangle((right - 230, y - 24, right, y + 24), radius=10, fill=col)
        d.text((right - 115, y), lab, font=F("Inter-Bold.otf", 26), fill=(12, 12, 14), anchor="mm")
    d.rounded_rectangle((40, 1030, w - 40, 1250), radius=28, fill=(22, 26, 36))
    d.text((80, 1070), "Ergebnis", font=F("Inter-SemiBold.otf", 34), fill=MUTED)
    d.text((80, 1120), f"+{PIPS} Pips", font=F("InterDisplay-Black.otf", 96), fill=GREEN)
    d.text((w - 80, 1080), SIDE, font=F("Inter-Black.otf", 52), fill=GOLD, anchor="ra")
    d.text((w - 80, 1150), f"{TR.get('tp_label','TP')} erreicht ✓", font=F("Inter-Bold.otf", 38), fill=WHITE, anchor="ra")
    return im


SHOT = screenshot()


def base(t=0, glow=0.35):
    im = Image.new("RGB", (W, H), BG)
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((90, 300, 990, 1300), fill=int(255 * glow))
    im = Image.composite(Image.new("RGB", (W, H), GOLD), im, g.filter(ImageFilter.GaussianBlur(220)).point(lambda v: int(v * 0.5)))
    return im


BASE = base()


def label(im, txt="Ausgewählte Trade-Idee, nicht repräsentativ · Keine Anlageberatung"):
    d = ImageDraw.Draw(im); d.text((W / 2, 1830), txt, font=F("Inter-Medium.otf", 28), fill=MUTED, anchor="mm")
    return im


def reveal(t):
    """gemeinsamer Schluss: Screenshot zoomt rein (0..2.6 s)"""
    im = BASE.copy(); p = back(t / 0.45, 1.2); s = 0.55 + 0.45 * p
    sh = SHOT.resize((int(SHOT.width * s), int(SHOT.height * s)), Image.LANCZOS)
    im.paste(sh, ((W - sh.width) // 2, 300 + int((1 - p) * 120)))
    im.paste(LOGO, ((W - LOGO.width) // 2, 110), LOGO)
    if t < 0.12:   # weißer Restblitz
        im = Image.blend(im, Image.new("RGB", (W, H), (255, 244, 214)), 1 - t / 0.12)
    return label(im)


# ---------- 1) Pips-Zähler ----------
def hook_counter(t):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    d.text((W / 2, 520), f"XAUUSD · {SIDE}", font=F("Inter-Black.otf", 64), fill=GOLD, anchor="mm")
    p = min(1, t / 1.6); v = int(PIPS * (1 - (1 - p) ** 2.2))
    shake = (random.uniform(-6, 6), random.uniform(-6, 6)) if p < 1 else (0, 0)
    f = F("InterDisplay-Black.otf", 250)
    txt = f"+{v}"
    if p < 1:   # Bewegungsunschärfe wie Walzen
        layer = Image.new("RGBA", (W, 400), (0, 0, 0, 0)); ImageDraw.Draw(layer).text((W / 2, 200), txt, font=f, fill=GREEN + (255,), anchor="mm")
        layer = layer.filter(ImageFilter.BoxBlur(3)); im.paste(layer, (int(shake[0]), 750 + int(shake[1])), layer)
    else:
        sc = 1 + 0.12 * max(0, 1 - (t - 1.6) / 0.25)
        f2 = F("InterDisplay-Black.otf", int(250 * sc)); d.text((W / 2, 950), txt, font=f2, fill=GREEN, anchor="mm")
    d.text((W / 2, 1150), "PIPS", font=F("Inter-Black.otf", 90), fill=WHITE, anchor="mm")
    im.paste(LOGO, ((W - LOGO.width) // 2, 110), LOGO)
    return label(im)


# ---------- 2) Benachrichtigung ----------
LOCK = None
def hook_notify(t):
    global LOCK
    if LOCK is None:
        bl = SHOT.resize((W, int(SHOT.height * W / SHOT.width))).filter(ImageFilter.GaussianBlur(28))
        LOCK = Image.new("RGB", (W, H), (6, 7, 10)); LOCK.paste(bl, (0, 300)); LOCK = Image.blend(LOCK, Image.new("RGB", (W, H), (0, 0, 0)), 0.45)
        d = ImageDraw.Draw(LOCK); d.text((W / 2, 330), TR.get("time", "17:14"), font=F("InterDisplay-SemiBold.otf", 210), fill=WHITE, anchor="mm")
        import datetime as _dt
        _d = _dt.datetime.fromtimestamp(TR["t_entry"], _dt.timezone(_dt.timedelta(hours=2)))
        _wd = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"][_d.weekday()]
        _mo = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"][_d.month - 1]
        d.text((W / 2, 200), f"{_wd}, {_d.day}. {_mo}", font=F("Inter-Medium.otf", 44), fill=WHITE, anchor="mm")
    im = LOCK.copy()
    for k, (t0, title, body, col) in enumerate([(0.15, "Wealth Club VIP · Trade-Idee", f"GOLD {SIDE} {ZONE} · SL {TR['sl']:g}", GOLD),
                                                 (0.85, "Wealth Club VIP · Update", f"✓ {TR.get('tp_label','TP')} erreicht  +{PIPS} Pips", GREEN)]):
        if t < t0: continue
        p = back((t - t0) / 0.35, 1.4); y = 620 + k * 230 - int((1 - p) * 260)
        card = Image.new("RGBA", (960, 200), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((0, 0, 959, 199), radius=44, fill=(38, 40, 48, 235))
        lg = LOGO.resize((96, int(LOGO.height * 96 / LOGO.width))); cd.rounded_rectangle((28, 46, 136, 154), radius=24, fill=(12, 12, 16, 255)); card.paste(lg, (34, 100 - lg.height // 2), lg)
        cd.text((166, 52), title, font=F("Inter-Bold.otf", 38), fill=WHITE); cd.text((930, 56), "jetzt", font=F("Inter-Medium.otf", 32), fill=MUTED, anchor="ra")
        cd.text((166, 112), body, font=F("Inter-Bold.otf", 44), fill=col)
        im.paste(card, (60, y), card)
    if t > 1.75:   # Finger tippt auf die Benachrichtigung
        p = min(1, (t - 1.75) / 0.2); d = ImageDraw.Draw(im, "RGBA"); r = 40 + 30 * p
        d.ellipse((540 - r, 950 - r, 540 + r, 950 + r), fill=(255, 255, 255, int(110 * (1 - p * 0.5))))
    return label(im)


# ---------- 3) Gold-Blitz ----------
def hook_flash(t):
    im = Image.new("RGB", (W, H), (4, 4, 6)); d = ImageDraw.Draw(im, "RGBA")
    # Lichtstreifen fegt diagonal durchs Bild
    x = -600 + (t / 0.7) * 2400
    st = Image.new("L", (W, H), 0); ImageDraw.Draw(st).polygon([(x, 0), (x + 220, 0), (x - 380, H), (x - 600, H)], fill=255)
    im = Image.composite(Image.new("RGB", (W, H), (255, 214, 120)), im, st.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.85)))
    if t > 0.75:
        p = back((t - 0.75) / 0.25, 2.2); s = 2.4 - 1.4 * p
        f = F("InterDisplay-Black.otf", max(10, int(300 * s)))
        sh = (random.uniform(-14, 14), random.uniform(-14, 14)) if t < 1.15 else (0, 0)
        d = ImageDraw.Draw(im); d.text((W / 2 + sh[0], 860 + sh[1]), SIDE, font=f, fill=GOLD, anchor="mm")
        if t > 1.05: d.text((W / 2, 1080), "im Ziel.", font=F("Inter-Black.otf", 110), fill=WHITE, anchor="mm")
    if 0.72 < t < 0.9:
        im = Image.blend(im, Image.new("RGB", (W, H), (255, 240, 200)), 1 - (t - 0.72) / 0.18)
    return label(im)


# ---------- Töne ----------
def tone(f, d, a=0.5, dec=8):
    t = np.arange(int(d * SR)) / SR; return a * np.sin(2 * np.pi * f * t) * np.exp(-t * dec)
def noise(d, a=0.4):
    return a * np.random.default_rng(1).standard_normal(int(d * SR))
def whoosh(d=0.5):
    n = noise(d, 0.5); env = np.sin(np.linspace(0, math.pi, len(n))) ** 2
    out = np.zeros_like(n); y = 0
    for i, v in enumerate(n):   # einfacher Tiefpass mit wanderndem Faktor
        k = 0.02 + 0.3 * i / len(n); y += k * (v - y); out[i] = y
    return out * env * 2.2
def boom(d=0.6):
    t = np.arange(int(d * SR)) / SR; f = 50 + 90 * np.exp(-t * 18)
    return 0.9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)
def mix(total, items):
    a = np.zeros(int(total * SR))
    for t0, s in items:
        i = int(t0 * SR); a[i:i + len(s)] += s[: len(a) - i]
    return a


def render(name, hook, hook_d, sounds):
    total = hook_d + 3.4
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", name + ".wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                          "-shortest", "-movflags", "+faststart", name + ".mp4"], stdin=subprocess.PIPE)
    a = mix(total, sounds + [(hook_d - 0.05, boom(0.5) * 0.6)])
    wavfile.write(name + ".wav", SR, (np.clip(a / max(1, np.abs(a).max()) * 0.9, -1, 1) * 32767).astype(np.int16))
    for i in range(int(total * FPS)):
        t = i / FPS
        im = hook(t) if t < hook_d else reveal(t - hook_d)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    print(name, round(total, 1))


random.seed(int(TR["t_entry"]) % 1000)
if STYLE == "benachrichtigung":
    _b = tone(1568, 0.35, 0.5, 9); _c = np.pad(tone(2093, 0.3, 0.4, 9), (2000, 0)); ping = _b + np.pad(_c, (0, max(0, len(_b) - len(_c))))[:len(_b)]
    render(OUT[:-4], hook_notify, 2.1, [(0.15, ping), (0.85, ping), (1.75, tone(400, 0.08, 0.4, 40)), (1.85, whoosh(0.35))])
elif STYLE == "blitz":
    render(OUT[:-4], hook_flash, 1.7, [(0.0, whoosh(0.7)), (0.75, boom(0.6)), (1.05, tone(1200, 0.2, 0.25, 12))])
else:
    ticks = [(0.05 + 1.6 * (1 - (1 - k / 28) ** (1 / 2.2)), tone(2400, 0.03, 0.35, 60)) for k in range(28)]
    render(OUT[:-4], hook_counter, 2.2, ticks + [(1.6, tone(880, 0.5, 0.5, 5) + tone(1320, 0.5, 0.3, 5))])
