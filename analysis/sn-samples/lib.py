"""Shared: the 23 soundtracks, reading them, low-pass, correlation. numpy, scipy, ffmpeg."""
import os, sys, glob, subprocess, functools
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(H)); W = os.environ.get("WORK", os.path.join(P, "work", "sn-samples"))
BELT = [0, 1, 10, 12, 14, 15, 16, 18, 19, 20, 22, 6]; BRO = [12, 13, 15, 18, 45, 48, 0, 19, 16, 32, 1]
def files():
    d = {}
    for n in BELT: d["BE%d" % n] = f"{P}/stabilitory-newing-BELT/⊕BELT {n}.mp4"
    for n in BRO: d["BR%d" % n] = glob.glob(f"{P}/stabilitory-newing-BROTHER/⊕ BROTHER {n}-*.webm")[0]
    return d
def decode(f, sr=44100):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", f, "-map", "0:a:0", "-ar", str(sr), "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b[:len(b)//8*8], np.float32).reshape(-1, 2)
SR = {"BE": 32000, "BR": 8000}                                  # above everything they hold (15 kHz and 2.4 kHz), and small
@functools.lru_cache(None)
def load(k):
    """(samples, 2) at SR, -1 to 1, kept as 16-bit .npy in WORK."""
    p = f"{W}/{k}.npy"
    if not os.path.exists(p): os.makedirs(W, exist_ok=True); np.save(p, np.round(decode(files()[k], SR[k[:2]])*32000).clip(-32767, 32767).astype(np.int16))
    return np.load(p, mmap_mode="r")
