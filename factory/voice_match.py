"""Klangangleichung (Match-EQ) für Kevins Gesichts-Clips an die Reel-Stimme (George, ElevenLabs).

Misst das mittlere Spektrum (Terzbänder 80 Hz–14 kHz) des Clips und vergleicht es mit brand/voice_ref.json
(Spektrum von George). Ergebnis: ffmpeg-„firequalizer“-Filter, der den Clip-Klang an George angleicht
(Kevin 23.12.: „dumpf und passt nicht zum Rest des Reels“). Verstärkung begrenzt auf −6 … +9 dB.

python3 voice_match.py ref <george.wav>        -> schreibt brand/voice_ref.json
python3 voice_match.py eq <clip> [a] [b]       -> gibt den Filter aus
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "brand", "voice_ref.json")
BANDS = [80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 14000]


def spectrum(path, a=None, b=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(a)] if a is not None else []) + ["-i", path] + \
          (["-t", str(max(0.3, b - (a or 0)))] if b is not None else []) + ["-vn", "-ac", "1", "-ar", "44100", "-f", "s16le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    if len(x) < 4096: return None
    n = 4096; win = np.hanning(n); frames = [x[i:i + n] for i in range(0, len(x) - n, n // 2)]
    rms = np.array([np.sqrt((f ** 2).mean()) for f in frames])
    keep = [f for f, r in zip(frames, rms) if r > np.percentile(rms, 50)]   # nur Sprach-Abschnitte, keine Pausen
    P = np.mean([np.abs(np.fft.rfft(f * win)) ** 2 for f in keep], axis=0)
    fr = np.fft.rfftfreq(n, 1 / 44100); out = []
    for c in BANDS:
        lo, hi = c / 2 ** (1 / 6), c * 2 ** (1 / 6)
        out.append(float(10 * np.log10(P[(fr >= lo) & (fr < hi)].mean() + 1e-12)))
    out = np.array(out); return out - out[BANDS.index(1000)]


def eq_filter(path, a=None, b=None):
    if not os.path.exists(REF): return None
    ref = np.array(json.load(open(REF))["db"]); s = spectrum(path, a, b)
    if s is None: return None
    g = ref - s
    mid = np.mean(g[(np.array(BANDS) >= 300) & (np.array(BANDS) <= 3000)]); g = g - mid   # Gesamtpegel macht loudnorm
    g = np.convolve(np.pad(g, 1, mode="edge"), [0.25, 0.5, 0.25], "valid")              # glätten
    g = np.clip(g * 0.8, -6, 8)                                                           # 80 % angleichen, begrenzen
    g[np.array(BANDS) < 200] = np.minimum(g[np.array(BANDS) < 200], 0)                    # Bass nie anheben (kein Dröhnen)
    return "firequalizer=gain_entry='" + ";".join(f"entry({f},{v:.1f})" for f, v in zip(BANDS, g)) + "'"


if __name__ == "__main__":
    if sys.argv[1] == "ref":
        json.dump({"bands": BANDS, "db": [round(v, 2) for v in spectrum(sys.argv[2])]}, open(REF, "w"))
        print("ok", REF)
    else:
        a = float(sys.argv[3]) if len(sys.argv) > 3 else None; b = float(sys.argv[4]) if len(sys.argv) > 4 else None
        print(eq_filter(sys.argv[2], a, b))
