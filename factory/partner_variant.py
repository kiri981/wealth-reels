"""Individuelle Partner-Variante eines Reels: eigene Hook, eigenes Titelbild, eigene Musik, Handle im Bild.

python3 partner_variant.py ../specs/<day>.json ../reels/partner/<day>_<pid>.mp4 '{"handle": "@tom.trades", "hook": "Warum dein Einstieg zu früh ist", "accent": "…", "cover_title": "Dein Einstieg ist *zu früh*", "music": "lofi", "seed": 7}'
Andere Sprache: vorher eine übersetzte Kopie der Spec schreiben und diese übergeben, dazu {"lang": "en|pl|fr", "kicker": "LEARN"}.

- Ersetzt Text (und Sprechtext) der ersten Hook-Szene, setzt Titelbild-Titel und Musik.
- Rendert mit factory2.py und blendet danach den Handle klein unten rechts ein (ab Sekunde 1, nach dem Titelbild).
- Inhaltlich bleibt alles gleich – es geht um echte, sichtbare Unterschiede (Hook, Cover, Musik, Absender), nicht um technische Tricks.
- Erzeugt auch <out>_cover.jpg.
- Hat der Partner eine eigene Gesichts-Clip-Bibliothek (face/p_<pid>/index.json mit Einstieg + Abschluss) und opts "pid" ist gesetzt,
  wird sein echter Einstieg/Abschluss (+ Gesten ohne Ton) eingebaut – genau wie bei Kevin (face_wrap.py). Kevins Gesicht kommt NIE in Partner-Varianten.
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"


CTA = {"de": "Link in Bio", "en": "Link in bio", "pl": "Link w bio", "fr": "Lien en bio"}
DISC = {"de": "Keine Anlageberatung.", "en": "Not investment advice.", "pl": "To nie jest porada inwestycyjna.", "fr": "Pas un conseil en investissement."}
GOLDW = {"de": ["gold", "kostenlos", "kostenlosen"], "en": ["gold", "free"], "pl": ["złoto", "złota", "złocie", "darmowa", "darmowej", "bio"], "fr": ["or", "gratuit"]}


def partner_face(opts):
    pid = str(opts.get("pid") or "")
    ip = os.path.join(os.path.dirname(HERE), "face", f"p_{pid}", "index.json")
    if not pid or not os.path.exists(ip): return None
    clips = json.load(open(ip))["clips"]
    if not any(c["type"] == "einstieg" for c in clips) or not any(c["type"] == "abschluss" for c in clips): return None
    return {"index": ip, "clips": clips}


def wrap_partner(out, spec, opts, face, tmp):
    import random, time, shutil
    repo = os.path.dirname(HERE); up = os.path.join(os.path.dirname(face["index"]), "usage.json")
    usage = json.load(open(up)) if os.path.exists(up) else {}
    pick = lambda t: sorted([c for c in face["clips"] if c["type"] == t], key=lambda c: (usage.get(c["id"], 0), random.random()))
    i, o, g = pick("einstieg")[0], pick("abschluss")[0], pick("geste")
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
    ba, bb = (1.0 if spec.get("cover") else 0.0), d - 2.6
    lang = opts.get("lang") or "de"
    cuts = [{"src": os.path.join(repo, x["file"]), "a": x.get("a", 0.3), "len": 1.8, "at": round((bb - ba) * s, 2)} for s, x in zip([0.32, 0.68], g)]
    W = lambda c: dict(src=os.path.join(repo, c["file"]), words=c["words"], a=c["a"], b=c["b"])
    J = {"intro": W(i), "outro": {**W(o), "button": CTA.get(lang, "Link in bio")}, "body_a": ba, "body_b": bb, "body_audio": True,
         "music": spec.get("music", "chill"), "gold": GOLDW.get(lang, ["gold"]), "cutaways": cuts, "disclaimer": DISC.get(lang, DISC["en"]),
         "tag": (opts.get("handle") or "").strip() or "WEALTH CLUB"}
    w = os.path.join(tmp, "wrapped.mp4")
    subprocess.run([sys.executable, os.path.join(HERE, "face_wrap.py"), out, w, json.dumps(J)], check=True)
    shutil.move(w, out)
    for c in [i, o, *g[:2]]: usage[c["id"]] = int(time.time())
    json.dump(usage, open(up, "w"), indent=1)
    print("Partner-Gesicht:", i.get("text"), "…", o.get("text"))


def main(spec_path, out, opts):
    spec = json.load(open(spec_path, encoding="utf-8"))
    for sc in spec.get("scenes", []):
        if sc.get("type") == "hook":
            if opts.get("hook"):
                sc["text"] = opts["hook"]
                if "say" in sc: sc["say"] = opts.get("say") or opts["hook"]
            if "accent" in opts: sc["accent"] = opts["accent"]
            break
    if opts.get("cover_title"):
        spec.setdefault("cover", {"kicker": "LERN-REEL", "chart": "up"})["title"] = opts["cover_title"]
    if opts.get("music"): spec["music"] = opts["music"]
    if opts.get("lang"): spec["lang"] = opts["lang"]   # Sprache der Stimme (ElevenLabs multilingual); Texte vorher übersetzt in der Spec
    if opts.get("kicker"): spec.setdefault("cover", {})["kicker"] = opts["kicker"]
    tmp = tempfile.mkdtemp()
    face = partner_face(opts)
    if face: spec["scenes"] = [x for x in spec["scenes"] if x.get("type") != "cta"]   # echter Abschluss ersetzt die CTA-Szene
    sp = os.path.join(tmp, "spec.json"); json.dump(spec, open(sp, "w", encoding="utf-8"), ensure_ascii=False)
    raw = os.path.join(tmp, "raw.mp4")
    subprocess.run([sys.executable, os.path.join(HERE, "factory2.py"), sp, raw], check=True, cwd=HERE)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    # Titelbild mitnehmen
    rc = os.path.splitext(raw)[0] + "_cover.jpg"
    if os.path.exists(rc): os.replace(rc, os.path.splitext(out)[0] + "_cover.jpg")
    h = (opts.get("handle") or "").strip()
    if h:
        txt = h.replace("\\", "").replace(":", "\\:").replace("'", "")
        vf = (f"drawtext=fontfile={FONT}:text='{txt}':fontsize=34:fontcolor=white@0.85:"
              f"box=1:boxcolor=black@0.35:boxborderw=14:x=w-tw-48:y=h-th-150:enable='gte(t,1)'")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
    else:
        os.replace(raw, out)
    if face:
        try: wrap_partner(out, spec, opts, face, tmp)
        except Exception as e: print("Gesicht nicht eingebaut:", e)
    for x in os.listdir(os.path.dirname(os.path.abspath(out))):
        if x.endswith(("_voice.wav", "_music.wav", "_v.mp4")): os.remove(os.path.join(os.path.dirname(os.path.abspath(out)), x))
    print("ok", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], json.loads(sys.argv[3]) if len(sys.argv) > 3 else {})
