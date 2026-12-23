"""Echter Einstieg + Abschluss mit Kevins Gesicht um ein automatisches Reel.

python3 face_wrap.py <body.mp4> <out.mp4> '<json>'
json: {
  "intro": {"src": "intro.mp4", "words": [{"word","start","end"}...], "a": 0.4, "b": 3.0},   # Clip + Wortzeiten (STT), a/b = Schnitt in Sekunden
  "outro": {"src": "outro.mp4", "words": [...], "a": 0.8, "b": 4.3, "button": "Kommentiere GOLD"},
  "body_a": 1.4, "body_b": 22.2,          # Ausschnitt aus dem Reel (Logo/CTA weglassen)
  "music": "chill", "gold": ["gold"],     # Wörter, die in den Untertiteln gold markiert werden
  "disclaimer": "Keine Anlageberatung."
}
Untertitel: 2–3 Wörter je Einblendung, unteres Drittel (Gesicht bleibt frei), Stil wie die übrigen Reels (Inter Black, weiß, Gold-Hervorhebung).
Ton: Kevins Stimme in Einstieg/Abschluss, Musik durchgehend (leiser unter der Stimme).
"""
import json, os, re, subprocess, sys, tempfile

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
GOLD = "&H004AB5E8&"   # #E8B54A in ASS-BGR
WHITE = "&H00F6F4F4&"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])
    return r.stdout


def dur(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip())


def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass(words, a, b, gold, button=None, disclaimer=None, tag="WEALTH CLUB"):
    """Untertitel-Datei für einen Clip (Zeiten relativ zum Schnitt a)."""
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,92,{WHITE},{WHITE},&H00000000&,&H64000000&,1,0,0,0,100,100,0,0,1,7,3,2,80,80,520,1
Style: Btn,Inter Black,64,&H00120C0A&,&H00120C0A&,{GOLD},&H00000000&,1,0,0,0,100,100,0,0,3,26,0,2,80,80,300,1
Style: Disc,Inter,34,&H00AA9C96&,&H00AA9C96&,&H00000000&,&H00000000&,0,0,0,0,100,100,0,0,1,2,0,2,80,80,200,1
Style: Tag,Inter Black,40,{GOLD},{GOLD},&H00000000&,&H00000000&,1,0,0,0,100,100,2,0,1,3,0,8,80,80,150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    W2 = [w for w in words if w["end"] > a and w["start"] < b]
    chunks, cur = [], []
    for w in W2:
        cur.append(w)
        txt = " ".join(x["word"].strip() for x in cur)
        if len(cur) >= 3 or len(txt) > 16 or w["word"].strip().endswith((".", ",", "?", "!")):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for i, c in enumerate(chunks):
        s = c[0]["start"] - a
        e = (chunks[i + 1][0]["start"] - a) if i + 1 < len(chunks) else (b - a)
        parts = []
        for w in c:
            t = w["word"].strip().upper()
            clean = t.strip(".,!?").lower()
            parts.append(("{\\c" + GOLD + "}" + t + "{\\c" + WHITE + "}") if clean in gold else t)
        ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\fad(60,0)\\fscx104\\fscy104\\t(0,120,\\fscx100\\fscy100)}}" + " ".join(parts))
    ev.append(f"Dialogue: 0,{ts(0)},{ts(b - a)},Tag,,0,0,0,,{tag}")
    if button:
        ev.append(f"Dialogue: 1,{ts(0.3)},{ts(b - a + 0.6)},Btn,,0,0,0,,{{\\fad(200,0)}}  {button}  ")
    if disclaimer:
        ev.append(f"Dialogue: 1,{ts(0.3)},{ts(b - a + 0.6)},Disc,,0,0,0,,{disclaimer}")
    return head + "\n".join(ev) + "\n"


RNN = os.path.join(HERE, "brand", "rnn_sh.rnnn")


def voice_chain(target=-16.0, eq=None):
    """Handy-Ton aufbereiten. v3 (23.12.): Kevin – „dumpf und passt nicht zum Rest des Reels“. Statt fester EQ-Kurve +
    Tiefpass jetzt Match-EQ (voice_match.py): Klang des Clips wird an Georges Stimme angeglichen (meist deutlich mehr
    Präsenz/Höhen, weniger Mitten-Mulm). Rauschfilter nur noch zu 60 %, damit die Stimme natürlich bleibt."""
    nr = f"arnndn=m='{RNN}':mix=0.6," if os.path.exists(RNN) else "afftdn=nf=-25,"
    eq = (eq + ",") if eq else "equalizer=f=250:t=q:w=1.2:g=-3,equalizer=f=4500:t=q:w=1.2:g=4,highshelf=f=8000:g=3,"
    return ("aresample=48000,highpass=f=90," + nr + eq + "deesser=i=0.5:m=0.6,"
            "acompressor=threshold=-22dB:ratio=2.5:attack=10:release=150:makeup=2,"
            f"loudnorm=I={target:.1f}:TP=-1.5:LRA=9,aresample=44100")


def _match(src, a, b):
    try:
        sys.path.insert(0, HERE); import voice_match
        return voice_match.eq_filter(src, a, b)
    except Exception as e:
        print("Match-EQ nicht möglich:", e); return None


def lufs(path):
    """Integrierte Lautheit (LUFS) einer Datei, None wenn kein Ton."""
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[0-9.]+) LUFS", r)
    return float(m[-1]) if m else None


def clip(c, gold, out, tmp, disclaimer=None, tag="WEALTH CLUB", target=-16.0):
    a, b = c["a"], c["b"]
    sub = os.path.join(tmp, os.path.basename(out) + ".ass")
    open(sub, "w").write(ass(c["words"], a, b, gold, c.get("button"), disclaimer, tag))
    z = float(c.get("zoom", 1.0))   # leichter, wechselnder Bildausschnitt (1.00–1.10) – echte Abwechslung fürs Auge, kein Trick
    zw, zh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
    ox, oy = int((zw - W) * c.get("ox", 0.5)), int((zh - H) * c.get("oy", 0.35))
    vf = (f"scale={zw}:{zh}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:{ox}:{oy},setsar=1,fps={FPS},"
          f"eq=contrast=1.04:saturation=1.05,unsharp=5:5:0.6,ass={sub}:fontsdir=/usr/share/fonts/opentype/inter")
    if c.get("button"):   # Abschluss: kurz stehen lassen und weich ausblenden statt hart abzuschneiden
        vf += f",tpad=stop_mode=clone:stop_duration=0.6,fade=t=out:st={b - a + 0.25}:d=0.35"
    run(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-to", str(b), "-i", c["src"], "-vf", vf,
         "-af", ("apad=pad_dur=0.6," if c.get("button") else "") + voice_chain(target, _match(c["src"], a, b)) + ",afade=t=in:d=0.05",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-ac", "2", out])


def main():
    body, out, J = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
    gold = [g.lower() for g in J.get("gold", ["gold"])]
    with tempfile.TemporaryDirectory() as tmp:
        i_f, o_f, b_f = [os.path.join(tmp, n) for n in ("i.mp4", "o.mp4", "b.mp4")]
        ba, bb = J.get("body_a", 0), J.get("body_b", dur(body))
        # Gesichts-Clips auf die Lautheit des Reels angleichen (vorher bis zu 8 dB lauter als George)
        bl = lufs(body) if J.get("body_audio") else None
        target = max(-20.0, min(-14.0, bl + 1.0)) if bl and bl > -40 else -16.0
        if J.get("intro"): clip(J["intro"], gold, i_f, tmp, tag=J.get("tag", "WEALTH CLUB"), target=target)
        clip(J["outro"], gold, o_f, tmp, J.get("disclaimer", "Keine Anlageberatung."), tag=J.get("tag", "WEALTH CLUB"), target=target)
        keep = bool(J.get("body_audio"))   # Reel mit Sprecherstimme: Ton des Reels behalten
        # Zwischenschnitte (Gesten-Clips): IMMER ohne Ton, liegen über dem Bild, die Stimme läuft weiter
        cuts = J.get("cutaways", [])
        inputs = ["-ss", str(ba), "-to", str(bb), "-i", body]
        for c in cuts: inputs += ["-ss", str(c.get("a", 0)), "-t", str(c["len"]), "-i", c["src"]]
        fc = f"[0:v]scale={W}:{H},setsar=1,fps={FPS}[v0]"
        for k, c in enumerate(cuts, 1):
            fc += (f";[{k}:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps={FPS},"
                   f"eq=contrast=1.04:saturation=1.05,setpts=PTS-STARTPTS+{c['at']}/TB[c{k}];[v{k-1}][c{k}]overlay=enable='between(t,{c['at']},{c['at'] + c['len']})':eof_action=pass[v{k}]")
        amap = ["-map", "0:a"] if keep else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        cmd = ["ffmpeg", "-y", "-v", "error", *inputs]
        if not keep: cmd += amap[0:4]
        cmd += ["-filter_complex", fc, "-map", f"[v{len(cuts)}]"]
        cmd += ["-map", "0:a"] if keep else ["-map", f"{len(cuts) + 1}:a", "-shortest"]
        cmd += ["-t", str(bb - ba), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-ac", "2", b_f]
        run(cmd)
        di, db, do = (dur(i_f) if J.get("intro") else 0.0), dur(b_f), dur(o_f)
        total = di + db + do
        lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{f}'\n" for f in ((i_f,) if J.get("intro") else ()) + (b_f, o_f)))
        cat = os.path.join(tmp, "cat.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat])
        mus = os.path.join(tmp, "m.wav")
        run([sys.executable, os.path.join(HERE, "music.py"), J.get("music", "chill"), str(total + 1), mus])
        # Musik: unter der Stimme leise (0,12), im Mittelteil normal (0,55), weiche Übergänge
        mb = 0.0 if J.get("body_audio") else 0.55   # Reel bringt eigene Musik/Stimme mit -> darunter keine zweite Musik
        vol = (f"volume='if(lt(t,{di - 0.3}),0.07,if(lt(t,{di + 0.3}),0.07+({mb}-0.07)*(t-{di - 0.3})/0.6,"
               f"if(lt(t,{di + db - 0.3}),{mb},if(lt(t,{di + db + 0.3}),{mb}+(0.07-{mb})*(t-{di + db - 0.3})/0.6,0.07))))':eval=frame")
        run(["ffmpeg", "-y", "-v", "error", "-i", cat, "-i", mus, "-filter_complex",
             f"[1:a]atrim=0:{total},asetpts=N/SR/TB,{vol},afade=t=out:st={total - 1.0}:d=1.0[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
             "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
    print(f"{out}: {total:.1f} s (Einstieg {di:.1f} · Reel {db:.1f} · Abschluss {do:.1f})")


if __name__ == "__main__":
    main()
