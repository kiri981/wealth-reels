"""Marken für den automatischen Gold-Ausblick aus echten 5-Min.-Kerzen (hub_candles tf '5m').

python3 outlook_levels.py <kerzen5m.json>   -> JSON auf stdout
Liefert: price, pdh/pdl (Vortag, Bukarest-Tag), pwh/pwl (Vorwoche), asia_h/asia_l (01–09 Uhr Bukarest heute),
range1h (letzte 48 1H-Kerzen: hi/lo/mid, premium/discount), structure je TF (4h/1h/15m: auf/ab/seitwärts + letzter CHOCH/BOS),
fvg je TF (unberührte Fair Value Gaps nahe am Kurs), ob je TF (letzte Gegenkerze vor einem Ausbruch), eqh/eql (gleiche Hochs/Tiefs ±0,6 $).
Rein rechnerisch – die Auswahl der Zonen und der Text kommen aus der Analyse in der geplanten Aufgabe.
"""
import json, sys
from datetime import datetime, timedelta, timezone

TZ = timezone(timedelta(hours=2))


def agg(c, sec, off=0):
    out = {}
    for t, o, h, l, cl in c:
        k = (t + off) - (t + off) % sec - off
        if k not in out: out[k] = [k, o, h, l, cl]
        else: x = out[k]; x[2] = max(x[2], h); x[3] = min(x[3], l); x[4] = cl
    return [out[k] for k in sorted(out)]


def swings(C, n=3):
    hs, ls = [], []
    for i in range(n, len(C) - n):
        if C[i][2] == max(x[2] for x in C[i - n:i + n + 1]): hs.append((i, C[i][2]))
        if C[i][3] == min(x[3] for x in C[i - n:i + n + 1]): ls.append((i, C[i][3]))
    return hs, ls


def structure(C):
    hs, ls = swings(C)
    if len(hs) < 2 or len(ls) < 2: return {"trend": "seitwärts"}
    last = C[-1][4]; ev = []
    for i in range(len(C)):
        for (j, p) in hs:
            if j < i and C[i][4] > p and all(C[k][4] <= p for k in range(j + 1, i)): ev.append((i, "up", p))
        for (j, p) in ls:
            if j < i and C[i][4] < p and all(C[k][4] >= p for k in range(j + 1, i)): ev.append((i, "down", p))
    if not ev: return {"trend": "seitwärts"}
    ev.sort(); trend = ev[-1][1]
    choch = None
    for k in range(len(ev) - 1, 0, -1):
        if ev[k][1] != ev[k - 1][1]: choch = ev[k]; break
    return {"trend": "aufwärts" if trend == "up" else "abwärts", "last_break": round(ev[-1][2], 2),
            "choch": round(choch[2], 2) if choch else None, "choch_dir": ("aufwärts" if choch[1] == "up" else "abwärts") if choch else None}


def fvgs(C, price, k=4):
    out = []
    for i in range(2, len(C)):
        a, c = C[i - 2], C[i]
        if c[3] > a[2]: lo, hi, side = a[2], c[3], "demand"
        elif c[2] < a[3]: lo, hi, side = c[2], a[3], "supply"
        else: continue
        later = C[i + 1:]
        filled = any(x[3] <= lo for x in later) if side == "demand" else any(x[2] >= hi for x in later)
        if not filled and abs((lo + hi) / 2 - price) < price * 0.02 and hi - lo > 0.4:
            out.append({"side": side, "lo": round(lo, 2), "hi": round(hi, 2), "t": c[0]})
    out.sort(key=lambda z: abs((z["lo"] + z["hi"]) / 2 - price))
    return out[:k]


def obs(C, price, k=3):
    out = []
    for i in range(1, len(C) - 2):
        o, c = C[i][1], C[i][4]
        nxt = C[i + 1:i + 4]
        if c < o and max(x[4] for x in nxt) > C[i][2]: out.append({"side": "demand", "lo": round(C[i][3], 2), "hi": round(C[i][2], 2), "t": C[i][0]})
        if c > o and min(x[4] for x in nxt) < C[i][3]: out.append({"side": "supply", "lo": round(C[i][3], 2), "hi": round(C[i][2], 2), "t": C[i][0]})
    out = [z for z in out if abs((z["lo"] + z["hi"]) / 2 - price) < price * 0.02]
    out.sort(key=lambda z: -z["t"])
    res = []
    for side in ("supply", "demand"):
        res += [z for z in out if z["side"] == side][:k]
    return res


def main():
    c5 = json.load(open(sys.argv[1])); price = c5[-1][4]
    d1 = agg(c5, 86400, 2 * 3600)   # Bukarest-Tage
    today0 = d1[-1][0]
    prev = [x for x in d1 if x[0] < today0]
    now = datetime.fromtimestamp(c5[-1][0], TZ)
    wk0 = int((now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0).timestamp())
    pw = [x for x in c5 if wk0 - 7 * 86400 <= x[0] < wk0]
    asia = [x for x in c5 if today0 + 3600 <= x[0] < today0 + 9 * 3600]
    h1 = agg(c5, 3600); h4 = agg(c5, 4 * 3600); m15 = agg(c5, 900)
    r = h1[-48:]; rh, rl = max(x[2] for x in r), min(x[3] for x in r); mid = (rh + rl) / 2
    hs, ls = swings(h1[-120:], 2)
    eqh = sorted({round(p, 1) for i, p in hs for j, q in hs if i < j and abs(p - q) <= 0.6 and p > price})[:2]
    eql = sorted({round(p, 1) for i, p in ls for j, q in ls if i < j and abs(p - q) <= 0.6 and p < price}, reverse=True)[:2]
    out = {"price": round(price, 2), "time": now.strftime("%Y-%m-%d %H:%M"),
           "pdh": round(prev[-1][2], 2) if prev else None, "pdl": round(prev[-1][3], 2) if prev else None,
           "pwh": round(max(x[2] for x in pw), 2) if pw else None, "pwl": round(min(x[3] for x in pw), 2) if pw else None,
           "asia_h": round(max(x[2] for x in asia), 2) if asia else None, "asia_l": round(min(x[3] for x in asia), 2) if asia else None,
           "range1h": {"hi": round(rh, 2), "lo": round(rl, 2), "mid": round(mid, 2), "lage": "premium" if price > mid else "discount"},
           "structure": {"4h": structure(h4[-90:]), "1h": structure(h1[-150:]), "15m": structure(m15[-200:])},
           "fvg": {"4h": fvgs(h4[-90:], price), "1h": fvgs(h1[-150:], price), "15m": fvgs(m15[-200:], price)},
           "ob": {"4h": obs(h4[-90:], price), "1h": obs(h1[-150:], price)},
           "eqh": eqh, "eql": eql}
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
