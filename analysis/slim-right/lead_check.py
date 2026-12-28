"""Third check: FFmpeg's own decoders are given the highest 16-bit number (FF 7F) again and again. The steady tone they make is compared with the steady tone in the videos, at full rate, no reading of values.   python lead_check.py SLIM0 SLIM1"""
import sys, subprocess, numpy as np
def dec(codec, word, swap):
    b = bytes(word) * 4000
    if swap: b = bytes((x >> 4 | x << 4) & 255 for x in b)
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "s8", "-ar", "8000", "-c:a", codec, "-i", "-", "-f", "s16le", "-"], input=b, capture_output=True); return np.frombuffer(r.stdout, "<i2") / 256
def tone(h): h = h[len(h) // 2 // 4 * 4:]; h = h[:len(h) // 4 * 4]; return h.mean(), 2 * abs((h * np.exp(-.5j * np.pi * np.arange(len(h)))).mean()), h[:4]
W = {"highest FF 7F": (255, 127), "lowest 00 80": (0, 128), "FF FF": (255, 255), "half of the highest FF 3F": (255, 63), "bytes the other way 7F FF": (127, 255)}
for c in ("adpcm_ima_oki", "adpcm_ima_ws", "adpcm_ima_ssi"):
    for w, b in W.items():
        for s in (0, 1):
            h = dec(c, b, s)
            if len(h) > 100: m, a, q = tone(h); print(f"{c:14s} {w:26s} {'halves swapped' if s else 'halves as they are'}: middle {m:8.2f} size {a:6.2f} | {np.round(q, 1)}")
# The calculated tone reaches below the lowest height a sound can have (-128), so a video holds it cut off there. (A first version of this part forgot that and found no stretch.)
M = {"highest number, VOX": (-82.53, 90.94), "highest number, IMA": (-68., 120.), "half the highest, VOX": (-106.78, 42.44)}
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c1", "-ar", "11400", "-f", "f32le", "-"], capture_output=True).stdout, "<f4") * 128.; n = 1280; k = len(x) // n  # 160 values a cycle, 8 cycles
    X = x[:k * n].reshape(k, 8, 160); steady = X.std(1).mean(1) < 2; swing = np.ptp(X.mean(1), 1) > 30; C = X.mean(1)[steady & swing]
    print(f.split("/")[-1][:9], f"pieces of 0.11 s: {k}, holding one steady wave at 71.25 a second: {len(C)} ({len(C) / k:.1%}), top {np.median(C.max(1)):.1f}, bottom {np.median(C.min(1)):.1f}")
    ph = np.arange(160) * 2 * np.pi / 160
    for w, (m, a) in M.items():
        e = np.array([np.sqrt(((np.maximum(m + a * np.cos(ph - q), -128) - C) ** 2).mean(1)) for q in ph]).min(0); print(f"   {w:24s} misses by {np.median(e):6.2f} units (90% of pieces under {np.percentile(e, 90):.2f})")
