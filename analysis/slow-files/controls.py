"""controls.py OUT: OURS, not finds. Files and text played slowly in three ways, and ordinary sounds, saved as Opus (48,000) or AAC (44,100). Writes OUT/*.ogg|m4a and OUT/list.tsv for extract.py."""
import sys, subprocess, pathlib, zlib, numpy as np, scipy.fft as sf
O = pathlib.Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); P = pathlib.Path(__file__).resolve().parents[2]; g = np.random.default_rng(7); L = []
def save(x, name, codec):
    sr = 48000 if codec == "opus" else 44100; f = O/(name+(".ogg" if codec == "opus" else ".m4a")); x = np.clip(x/max(1, np.abs(x).max()), -1, 1).astype("<f4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-c:a", "libopus" if codec == "opus" else "aac", "-b:a", "96k", str(f)], input=x.tobytes(), check=True); L.append(f"c{len(L):03d}\t60\t1\t60\t{f}")
def play(v, r, how, sr, T=60):
    n = int(r*T); v = np.resize(v, n) if len(v) < n else v[:n]; t = np.arange(int(sr*T))/sr*r
    if how == "held": return v[np.minimum(t.astype(int), n-1)]
    if how == "lines": return np.interp(t, np.arange(n), v)
    V = sf.rfft(v); m = int(sr*T); Y = np.zeros(m//2+1, complex); k = int(len(V)*.95); Y[:k] = V[:k]; return sf.irfft(Y, m)*m/n
raw = {"program": open("/usr/bin/bash", "rb").read()[200000:], "picture": None, "packed": None, "text": b"".join(p.read_bytes() for p in sorted((P/"wiki/pages/research").glob("test-log-s*.md")))}
yy, xx = np.mgrid[:900, :256]; raw["picture"] = np.stack([128+90*np.sin(xx/17+yy/40), 128+80*np.cos(yy/23), 60+xx/2, 255+0*xx], -1).clip(0, 255).astype("u1").tobytes(); raw["packed"] = zlib.compress(raw["text"]*2, 9)
j = 0
for kind, b in raw.items():
    v = np.frombuffer(b, "u1").astype(float)/128-1
    for r in (130, 441, 1100, 2205, 5000):
        for how in ("band", "held", "lines"):
            codec = ("opus", "aac")[j % 2]; j += 1; save(.8*play(v, r, how, 48000 if codec == "opus" else 44100), f"yes-{kind}-{r}-{how}", codec)
sr = 44100; T = 60; t = np.arange(sr*T)/sr; n = len(t)
def low(x, f): F = sf.rfft(x); F[int(f*T):] = 0; return sf.irfft(F, len(x))
wn = g.normal(size=n); old = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(next((P/"one-offs").glob("**/*RETIO*.webm"))), "-t", "60", "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float); old = np.resize(old, n)
no = {"music-low-400": low(old, 400), "music-low-1500": low(old, 1500), "music-slowed-4": sf.irfft(np.pad(sf.rfft(old[:n//4]), (0, n//2+1-(n//8+1))), n), "noise-low-150": low(wn, 150), "noise-low-1000": low(wn, 1000), "tones": sum(np.sin(2*np.pi*f*t)/k for k, f in enumerate((70, 114, 186, 302, 492, 1000), 1)), "saw-87.3": (t*87.3) % 1-.5,
      "noise-gated-25": low(wn, 3000)*((t*25) % 1 < .3), "noise-gated-160": low(wn, 3000)*((t*160) % 1 < .3), "clicks-31": low(((t*31) % 1 < 31/sr).astype(float), 4000)*20, "hum": np.sign(np.sin(2*np.pi*50*t))*.3+low(wn, 800)*2, "wave-times-tone": low(wn, 300)*np.sin(2*np.pi*600*t)}
for k, x in no.items():
    x = x/np.abs(x).max()*.7
    for c in ("opus", "aac"): save(x if c == "aac" else np.interp(np.arange(48000*T)/48000, t, x), "no-"+k, c)
(O/"list.tsv").write_text("\n".join(L)+"\n"); print(len(L))
