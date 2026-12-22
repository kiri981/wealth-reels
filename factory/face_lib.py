"""Neue Gesichts-Clips (vom Bot, Bildunterschrift „clip einstieg|abschluss|geste|chart …“) in die Bibliothek face/ übernehmen.

python3 face_lib.py '<json-liste der clips-Zeilen: [{id, caption, img}]>' [--pid <partner-id> --lang pl]   (WC_CODE für die Spracherkennung)
Partner-Clips (clips.pid gesetzt) landen in face/p_<pid>/ und werden NUR in dessen Partner-Varianten benutzt.
- lädt jeden Clip, erkennt die Sprache (Bot-Relay /stt), setzt Schnitt a/b, ordnet nach Bildunterschrift ein
- Duplikate (gleicher Text wie ein vorhandener Clip) werden übersprungen
- „chart“-Clips kommen NICHT in die Bibliothek (sie sind tagesaktuell und werden direkt aus D1 benutzt)
Gibt JSON {done:[ids], skip:[ids]} aus. Danach: git add face/; commit; push; D1 status='lib' bzw. 'dup' setzen.
"""
import json, os, re, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(os.path.dirname(HERE), "face")
FITS = {"einstieg": ["markt", "lern"], "abschluss": ["markt", "lern", "ausblick", "replay", "woche", "btc", "termin", "replay_verlust"], "geste": []}
KEYS = [("ausblick", r"plan|morgen|ausblick"), ("lern", r"fehler|anfänger|kurs|lern|spar"), ("btc", r"bitcoin|btc"), ("woche", r"woche"),
        ("termin", r"termin|news|daten"), ("replay", r"trade lief (richtig )?gut|ziel erreicht"), ("replay_verlust", r"nicht so gut|verlust"), ("markt", r"gold|markt|heute")]


def stt(path, lang="de"):
    mp3 = path + ".mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", mp3], check=True)
    req = urllib.request.Request(f"https://welcome-bot.kheid645.workers.dev/stt?lang={lang}", data=open(mp3, "rb").read(), method="POST",
                                 headers={"x-code": os.environ["WC_CODE"], "content-type": "audio/mpeg", "User-Agent": "wealth-reels/1.0"})
    return json.loads(urllib.request.urlopen(req, timeout=90).read())


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)


def main():
    rows = json.loads(sys.argv[1])
    a = sys.argv[2:]; pid = a[a.index("--pid") + 1] if "--pid" in a else ""; lang = a[a.index("--lang") + 1] if "--lang" in a else "de"
    lib = os.path.join(LIB, f"p_{pid}") if pid else LIB   # Partner: eigene Bibliothek face/p_<pid>/
    os.makedirs(os.path.join(lib, "clips"), exist_ok=True)
    ip = os.path.join(lib, "index.json"); idx = json.load(open(ip)) if os.path.exists(ip) else {"clips": []}
    have = {re.sub(r"\W", "", c.get("text", "").lower()) for c in idx["clips"]}
    done, skip = [], []
    for r in rows:
        cap = (r.get("caption") or "").lower()
        typ = "abschluss" if re.search(r"abschluss|outro|ende|cta|zako", cap) else "geste" if re.search(r"gest|nick|zeig|broll", cap) else "chart" if "chart" in cap else "einstieg"
        if typ == "chart": continue
        f = os.path.join(lib, "clips", r["id"] + ".mp4")
        subprocess.run(["curl", "-sSfL", "-o", f, r["img"]], check=True)
        d = dur(f); e = {"id": r["id"], "type": typ, "file": os.path.relpath(f, os.path.dirname(LIB)), "dur": round(d, 2)}
        if typ == "geste":
            e.update(a=0.3, b=round(min(d, 2.4), 2), fits=[])   # Gesten: Ton wird nie benutzt
        else:
            w = stt(f, lang); words = [x for x in w.get("words", []) if x["word"].strip()]
            if len(words) < 2: skip.append(r["id"]); os.remove(f); continue
            text = w.get("text", "").strip(); k = re.sub(r"\W", "", text.lower())
            if k in have: skip.append(r["id"]); os.remove(f); continue
            have.add(k)
            fits = [n for n, rx in KEYS if re.search(rx, text.lower())] or FITS[typ]
            if typ == "abschluss": fits = FITS["abschluss"]
            e.update(text=text, words=words, fits=fits, a=round(max(0, words[0]["start"] - 0.15), 2),
                     b=round(min(d, words[-1]["end"] + (0.9 if typ == "abschluss" else 0.35)), 2))
        idx["clips"].append(e); done.append(r["id"])
    json.dump(idx, open(ip, "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"done": done, "skip": skip}))


if __name__ == "__main__":
    main()
