"""Reel mit Kevins echtem Gesicht: Einstieg + Gesten (ohne Ton) + Abschluss um den automatisch erzeugten Inhalt.

python3 face_reel.py <spec.json> <out.mp4> <art> [--chart <clip-url-oder-datei>] [--words <stt.json>] [--trial]
  art: markt | lern | ausblick | replay | replay_verlust | woche | btc | termin

Erzeugt:
  <out>.mp4         Feed-Fassung (Instagram, TikTok, Threads, Bluesky, Discord, Telegram) – mit Gesicht
  <out>_yt.mp4      YouTube-Shorts-Fassung (dasselbe + goldene Titelleiste)
  <out>_cover.jpg   Titelbild (wie bisher aus spec "cover")
  <out>_trial.mp4   (nur mit --trial) zweite Fassung fürs Instagram-Testreel: anderer Einstieg/Abschluss/Gesten/Musik/Ausschnitt
  <out>_trial_cover.jpg  Titelbild dazu (Kevins Gesicht)
  <out>_lib.mp4     Bibliotheks-Fassung OHNE Gesicht (Bootcamp-Bibliothek; Partner bekommen ohnehin eigene Varianten aus der Spec)
Kein Gesichts-Clip passend/vorhanden -> normales Reel wie bisher (factory2), nichts geht verloren.

Bibliothek: face/index.json + face/clips/*.mp4 (Einstiege, Abschlüsse, Gesten). Rotation über face/usage.json
(der am längsten nicht benutzte passende Clip kommt dran). Gesten-Clips immer OHNE eigenen Ton.
--chart: Kevins aktueller Zeige-Clip zum Chart (≤ 24 Std. alt, vom Aufrufer geprüft) -> erster Zwischenschnitt,
mit seinem Ton, wenn er dabei spricht (--words = Wortzeiten), sonst stumm.
"""
import json, os, random, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
LIB = os.path.join(REPO, "face")
COVER_DUR, ENDCARD = 1.0, 2.6


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())


def pick(clips, typ, art, usage, skip=()):
    c = [x for x in clips if x["type"] == typ and x["id"] not in skip and (art in x.get("fits", []) or typ == "geste")]
    if not c and typ != "geste":
        base = art.split("_")[0]
        c = [x for x in clips if x["type"] == typ and x["id"] not in skip and base in x.get("fits", [])]
    if not c: return None
    c.sort(key=lambda x: (usage.get(x["id"], 0), random.random()))
    return c[0]


def main():
    a = sys.argv[1:]
    spec_p, out, art = a[0], a[1], a[2]
    chart = a[a.index("--chart") + 1] if "--chart" in a else None
    chart_words = json.load(open(a[a.index("--words") + 1])).get("words", []) if "--words" in a else []
    spec = json.load(open(spec_p, encoding="utf-8"))
    idx = json.load(open(os.path.join(LIB, "index.json")))["clips"]
    up = os.path.join(LIB, "usage.json"); usage = json.load(open(up)) if os.path.exists(up) else {}
    intro, outro = pick(idx, "einstieg", art, usage), pick(idx, "abschluss", art, usage)
    base = os.path.splitext(out)[0]
    env = dict(os.environ)
    if not (intro and outro):
        print("Keine passenden Gesichts-Clips – normales Reel")
        subprocess.run([sys.executable, os.path.join(HERE, "factory2.py"), spec_p, out], check=True, env=env); return
    tmp = tempfile.mkdtemp()
    # 1) Inhalt ohne CTA-Szene rendern (der echte Abschluss ersetzt sie); factory2 hängt dann eine 2,6-s-Endkarte an
    s2 = dict(spec); s2["scenes"] = [x for x in spec["scenes"] if x.get("type") != "cta"]
    sp2 = os.path.join(tmp, "spec.json"); json.dump(s2, open(sp2, "w"), ensure_ascii=False)
    body = os.path.join(tmp, "reels", "body.mp4"); os.makedirs(os.path.dirname(body))
    env["NO_YT"] = "1"
    subprocess.run([sys.executable, os.path.join(HERE, "factory2.py"), sp2, body], check=True, env=env)
    for suf in ("_cover.jpg", ".vtt"):
        if os.path.exists(os.path.splitext(body)[0] + suf): shutil.copy(os.path.splitext(body)[0] + suf, base + suf)
    shutil.copy(body, base + "_lib.mp4")   # Bootcamp-/Partner-Fassung ohne Gesicht (mit neutraler Endkarte)
    d = dur(body)
    ba = COVER_DUR if spec.get("cover") else 0.0
    bb = d - ENDCARD
    # 2) Zwischenschnitte: Chart-Zeige-Clip (falls aktuell) + 1–2 Gesten, gleichmäßig verteilt, nie in den ersten/letzten 3 s
    L = bb - ba; cuts = []
    gest = [x for x in idx if x["type"] == "geste"]; gest.sort(key=lambda x: (usage.get(x["id"], 0), random.random()))
    slots = [0.30, 0.68] if L > 20 else [0.5]
    if chart:
        cl = min(dur(chart) - 0.2, 5.0)
        cuts.append({"src": chart, "a": 0.2, "len": round(cl, 2), "at": round(L * 0.22, 2), "audio": bool(chart_words)})
        slots = [0.68] if L > 20 else []
    for s, g in zip(slots, gest):
        cuts.append({"src": os.path.join(REPO, g["file"]), "a": g.get("a", 0.3), "len": 1.8, "at": round(L * s, 2)})
        usage[g["id"]] = int(time.time())
    V = lambda: dict(zoom=round(random.uniform(1.0, 1.1), 3), ox=round(random.uniform(0.3, 0.7), 2), oy=round(random.uniform(0.2, 0.5), 2))
    W = lambda c: dict(src=os.path.join(REPO, c["file"]), words=c["words"], a=c["a"], b=c["b"], **V())
    J = {"intro": W(intro), "outro": {**W(outro), "button": "Kommentiere GOLD"}, "body_a": ba, "body_b": bb, "body_audio": True,
         "music": spec.get("music") or random.choice(["chill", "lofi", "drive"]), "gold": ["gold", "kostenlosen", "kostenlos", "kommentare", "bitcoin"], "cutaways": cuts}
    subprocess.run([sys.executable, os.path.join(HERE, "face_wrap.py"), body, out, json.dumps(J)], check=True)
    # 3) YouTube-Fassung: goldene Titelleiste über das ganze Video
    if spec.get("cover"):
        sys.path.insert(0, HERE); import yt_variant
        yt_variant.make(out, base + "_yt.mp4", spec["cover"]["title"], spec["cover"].get("kicker", ""), start=0.0)
    usage[intro["id"]] = usage[outro["id"]] = int(time.time())
    json.dump(usage, open(up, "w"), indent=1)
    print(f"Gesicht: {intro['text']!r} … {outro['text']!r} · Zwischenschnitte {len(cuts)}" + (" (inkl. Chart-Clip)" if chart else ""))
    # 4) --trial: zweite, echt andere Fassung fürs Instagram-Testreel (Nicht-Follower): anderer Einstieg, anderer Abschluss
    #    (falls vorhanden), andere Gesten, andere Musik, anderer Bildausschnitt, eigenes Titelbild (Kevins Gesicht statt Grafik).
    if "--trial" in a:
        i2 = pick(idx, "einstieg", art, usage, skip=(intro["id"],))
        o2 = pick(idx, "abschluss", art, usage, skip=(outro["id"],)) or outro
        if not i2:
            print("Testreel: kein zweiter passender Einstieg – keine Testreel-Fassung")
        else:
            used = {c["src"] for c in cuts}
            g2 = [x for x in gest if os.path.join(REPO, x["file"]) not in used] or gest
            cuts2 = [c for c in cuts if c["src"] == chart] + [{"src": os.path.join(REPO, g["file"]), "a": g.get("a", 0.3), "len": 1.8, "at": round(L * s_, 2)}
                                                              for s_, g in zip(slots, g2)]
            m2 = random.choice([m for m in ["chill", "lofi", "drive"] if m != J["music"]])
            J2 = {**J, "intro": W(i2), "outro": {**W(o2), "button": "Kommentiere GOLD"}, "music": m2, "cutaways": cuts2}
            subprocess.run([sys.executable, os.path.join(HERE, "face_wrap.py"), body, base + "_trial.mp4", json.dumps(J2)], check=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.9", "-i", base + "_trial.mp4", "-frames:v", "1", "-q:v", "3", base + "_trial_cover.jpg"], check=True)
            usage[i2["id"]] = usage[o2["id"]] = int(time.time()); json.dump(usage, open(up, "w"), indent=1)
            print(f"Testreel: {i2['text']!r} … {o2['text']!r} · Musik {m2}")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
