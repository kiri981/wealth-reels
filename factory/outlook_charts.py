"""Chart-Bilder für den automatischen Gold-Ausblick (4H, 1H, 15m) aus echten 5-Min.-Kerzen, mit Zonen und Liquidität.

python3 outlook_charts.py <kerzen5m.json> <plan.json> <ausgabeordner>
kerzen5m.json: [[t,o,h,l,c], ...] (hub_candles tf '5m', mind. 10 Tage für 4H)
plan.json: {"zones": [{"side": "supply|demand", "label": "4H OB", "lo": 3640, "hi": 3648, "star": true}],
            "liq": [{"dir": "up|down", "label": "PDH", "px": 3651.2}], "bias": "bärisch", "day": "2026-12-23"}
Erzeugt <ordner>/1_4h.jpg, 2_1h.jpg, 3_15m.jpg (1080×1350). Nur echte Kurse; Zonen/Marken kommen aus der Analyse (plan.json).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
GOLD = (232, 181, 74); WHITE = (244, 244, 246); MUTED = (150, 156, 170); RED = (255, 92, 95); GREEN = (43, 214, 123)
FD = "/usr/share/fonts/opentype/inter/"
F = lambda n, s: ImageFont.truetype(FD + n, s)
LOGO = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand", "logo.png")).convert("RGBA")
LOGO = LOGO.resize((190, int(LOGO.height * 190 / LOGO.width)), Image.LANCZOS)


def agg(c5, sec):
    out = {}
    for t, o, h, l, c in c5:
        k = t - t % sec
        if k not in out: out[k] = [k, o, h, l, c]
        else: x = out[k]; x[2] = max(x[2], h); x[3] = min(x[3], l); x[4] = c
    return [out[k] for k in sorted(out)]


def chart(C, plan, title, path):
    im = Image.new("RGB", (W, H), (12, 14, 20)); d = ImageDraw.Draw(im, "RGBA")
    im.paste(LOGO, (40, 34), LOGO)
    d.text((W - 40, 52), title, font=F("Inter-Black.otf", 46), fill=GOLD, anchor="ra")
    d.text((W - 40, 112), f"XAUUSD · Bias {plan.get('bias', '–')}", font=F("Inter-SemiBold.otf", 30), fill=MUTED, anchor="ra")
    top, bot, left, right = 190, 1230, 30, W - 150
    lv = [z["lo"] for z in plan.get("zones", [])] + [z["hi"] for z in plan.get("zones", [])] + [x["px"] for x in plan.get("liq", [])]
    last = C[-1][4]; lv = [p for p in lv if abs(p - last) < last * 0.03]   # nur Marken in Sichtweite
    hi = max([x[2] for x in C] + lv); lo = min([x[3] for x in C] + lv); pad = (hi - lo) * 0.06; hi += pad; lo -= pad
    Y = lambda p: top + (hi - p) / (hi - lo) * (bot - top)
    for k in range(7):
        p = lo + (hi - lo) * k / 6; y = Y(p); d.line((left, y, right, y), fill=(30, 35, 48), width=2)
        d.text((right + 12, y), f"{p:.0f}", font=F("Inter-Medium.otf", 26), fill=MUTED, anchor="lm")
    for z in plan.get("zones", []):
        if z["hi"] < lo or z["lo"] > hi: continue
        col = RED if z["side"] == "supply" else GREEN
        d.rectangle((left, Y(z["hi"]), right, Y(z["lo"])), fill=col + (40 if not z.get("star") else 70,), outline=col + (150,), width=2)
        d.text((left + 14, Y(z["hi"]) + 6), ("TOP · " if z.get("star") else "") + f"{z['label']} {z['lo']:g}–{z['hi']:g}", font=F("Inter-Bold.otf", 26), fill=col)
    n = len(C); cw = (right - left) / n
    for i, (t, o, h, l, c) in enumerate(C):
        x = left + i * cw + cw / 2; col = GREEN if c >= o else RED
        d.line((x, Y(h), x, Y(l)), fill=col, width=max(1, int(cw * 0.12)))
        d.rectangle((x - cw * 0.33, Y(max(o, c)), x + cw * 0.33, max(Y(min(o, c)), Y(max(o, c)) + 2)), fill=col)
    for q in plan.get("liq", []):
        if not lo <= q["px"] <= hi: continue
        y = Y(q["px"])
        for xx in range(int(left), int(right), 20): d.line((xx, y, xx + 10, y), fill=GOLD + (200,), width=2)
        d.rounded_rectangle((right - 210, y - 20, right, y + 20), radius=8, fill=GOLD)
        d.text((right - 105, y), f"{q['label']} {q['px']:g}", font=F("Inter-Bold.otf", 24), fill=(12, 12, 14), anchor="mm")
    y = Y(last); d.line((left, y, right, y), fill=WHITE + (90,), width=1)
    d.rounded_rectangle((right + 4, y - 18, W - 8, y + 18), radius=6, fill=WHITE)
    d.text((right + 4 + (W - 12 - right) / 2, y), f"{last:.1f}", font=F("Inter-Bold.otf", 24), fill=(12, 12, 14), anchor="mm")
    d.text((W / 2, 1300), "Automatische Analyse · Keine Anlageberatung", font=F("Inter-Medium.otf", 26), fill=MUTED, anchor="mm")
    im.save(path, quality=90)


def main():
    c5 = json.load(open(sys.argv[1])); plan = json.load(open(sys.argv[2])); out = sys.argv[3]; os.makedirs(out, exist_ok=True)
    chart(agg(c5, 4 * 3600)[-60:], plan, "4H", os.path.join(out, "1_4h.jpg"))
    chart(agg(c5, 3600)[-72:], plan, "1H", os.path.join(out, "2_1h.jpg"))
    chart(agg(c5, 900)[-80:], plan, "15M", os.path.join(out, "3_15m.jpg"))
    print("ok", out)


if __name__ == "__main__":
    main()
