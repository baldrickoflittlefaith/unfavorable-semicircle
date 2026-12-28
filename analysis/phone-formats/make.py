"""make.py WORK: test sounds, all made by us (ours_*). Three real files read in each raw format of libsndfile, at four speeds, through AAC and Vorbis; and ordinary sounds as "no"s, sets A and B.
WORK/snd/NAME.CODER.npy = decoded again at 44,100, 16-bit. The files are only read as data."""
import sys, os, subprocess, zlib, numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
W = sys.argv[1]; os.makedirs(W+"/snd", exist_ok=True); FS = 44100
FILES = dict(program="/usr/lib/nvidia/wine/nvngx.dll", sound="/usr/share/DisplayCAL/theme/engine_hum_loop.wav", picture="/usr/share/gutenprint/samples/profile.jpg")
SUB = dict(u8="PCM_U8", s8="PCM_S8", i16="PCM_16", i24="PCM_24", i32="PCM_32", f32="FLOAT", ulaw="ULAW", alaw="ALAW", vox="VOX_ADPCM", gsm="GSM610", dw12="DWVW_12", dw16="DWVW_16", dw24="DWVW_24")
SPEED = dict(clear=(FS, 12), r8000=(8000, 12), join5000=(5000, 24), held650=(650, 90))
def points(f, sub, n):
    x = sf.SoundFile(f, "r", samplerate=8000, channels=1, format="RAW", subtype=sub, endian="LITTLE" if sub in ("PCM_16", "PCM_24", "PCM_32", "FLOAT") else None).read(n, dtype="float64"); return np.clip(np.nan_to_num(x, nan=0, posinf=1, neginf=-1), -1, 1)
def play(p, how):
    r, s = SPEED[how]; p = p[:r*s]; n = int(len(p)*FS/r); t = np.arange(n)*r/FS
    if how == "clear": return p
    if how == "r8000": return resample_poly(p, 441, 80)
    if how == "join5000": return np.interp(t, np.arange(len(p)), p)
    return p[np.minimum(t.astype(int), len(p)-1)]
def code(x, name):
    x = np.clip(x, -1, 1).astype("f4"); w = f"{W}/t.wav"; sf.write(w, x, FS, subtype="PCM_16")
    for c, e, o in (("aac", "m4a", ["-c:a", "aac", "-b:a", "72k"]), ("vorbis", "webm", ["-c:a", "libvorbis", "-b:a", "100k"])):
        g = f"{W}/t.{e}"; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", w]+o+[g], check=True)
        y = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", g, "-f", "s16le", "-ac", "1", "-ar", str(FS), "-"], capture_output=True, check=True).stdout; np.save(f"{W}/snd/{name}.{c}.npy", np.frombuffer(y, "<i2"))
for k, f in FILES.items():
    for s, sub in SUB.items():
        try: p = points(f, sub, FS*12+10)
        except Exception as e: print(k, s, "NOT READ:", e); continue
        if s != "f32" and s[:2] != "dw": pass
        for how in SPEED: code(play(p, how), f"ours_{k}-{s}-{how}")
        np.save(f"{W}/snd/points_{k}-{s}.npy", p.astype("f4")); print(k, s, len(p), "points, spread %.3f" % p.std(), flush=True)
R = np.random.default_rng(7); N = FS*12; A = "/usr/share/sounds/alsa/"
def wav(f): x, r = sf.read(f, always_2d=True); x = x.mean(1); return resample_poly(x, FS, r)[:N] if r != FS else x[:N]
v1 = np.concatenate([wav(A+q+".wav") for q in ("Front_Center", "Front_Left", "Rear_Center", "Side_Right")])[:N]; v2 = np.concatenate([wav(A+q+".wav") for q in ("Rear_Right", "Side_Left", "Front_Right", "Rear_Left")])[:N]
h1 = wav("/usr/share/DisplayCAL/theme/intro_new.wav"); h2 = wav("/usr/share/DisplayCAL/theme/pulsing_loop.wav"); t = np.arange(N)/FS
def lp(x, f): return sosfilt(butter(6, f, fs=FS, output="sos"), x)
def pink(): F = np.fft.rfft(R.standard_normal(N)); F[1:] /= np.sqrt(np.arange(1, len(F))); F[:20] = 0; return np.fft.irfft(F, N)
def loop(ch): L = [R.standard_normal(160) for _ in range(600)]; o = np.concatenate([np.tile(L[i], 40) for i in range(120)])[:N]; o = lp(o, 6000) if not ch else o; return o
def anyloop(): return np.concatenate([np.roll(np.tile(lp(R.standard_normal(4000), 5000)[2000:2160], 60), R.integers(160))[:int(R.integers(900, 8000))] for _ in range(300)])[:N]
def mp3(x): sf.write(W+"/m.wav", x/abs(x).max()*.7, FS); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", W+"/m.wav", "-b:a", "64k", W+"/m.mp3"], check=True); return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", W+"/m.mp3", "-f", "f32le", "-ac", "1", "-"], capture_output=True).stdout, "f4").astype(float)
no = {}
for S, v, h, f0, c1, c2 in (("A", v1, h1, 220.5, 3000, 9000), ("B", v2, h2, 331.7, 2200, 12000)):
    w, p = R.standard_normal(N), pink(); base = dict(voice=v, hum=h, white=w, pink=p, low1=lp(R.standard_normal(N), c1), low2=lp(R.standard_normal(N), c2))
    for k, x in base.items():
        x = x/abs(x).max()
        no[f"{S}-{k}"] = x*.7; no[f"{S}-{k}-x10"] = x*10; no[f"{S}-{k}-x40"] = x*40
    no[f"{S}-tone"] = .6*np.sin(2*np.pi*f0*4*t); no[f"{S}-saw"] = .6*(2*((f0*t) % 1)-1); no[f"{S}-switched"] = .3*w/3*((t*f0/2) % 1 < .5)*3
    no[f"{S}-steadyloop"] = np.tile(R.standard_normal(160)*.25, N//160); no[f"{S}-anyloop"] = anyloop()*.6; no[f"{S}-mp3voice"] = mp3(v); no[f"{S}-mp3white"] = mp3(w); no[f"{S}-uniform"] = R.uniform(-.9, .9, N)
for k, x in no.items():
    code(x, "no_"+k)
print(len(no), "ordinary sounds")
