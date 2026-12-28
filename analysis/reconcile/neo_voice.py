#!/usr/bin/env python3
"""Is any of the 36 known characters in NEO's restored sound? From the project folder: python3 -B analysis/reconcile/neo_voice.py > analysis/reconcile/neo_voice.txt   Marks in CHECKS.txt."""
import sys, subprocess, numpy as np
sys.path.insert(0, "tools"); import transcribe as T
known = T.templates()
def read(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-map", "0:a:0", "-ac", "1", "-ar", "4000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
def best(a):
    out = (0, "", 0)
    for k in range(0, max(1, len(a) - 4000), 40000):
        w = a[k:k + 48000]; keep = T.sound; T.sound = lambda *_: w
        try: hits, _ = T.hear(None, known)
        finally: T.sound = keep
        if hits: out = max(out, (float(hits[0][0]), hits[0][1], float(hits[0][2] + k / 4000)))
    return out
neo = read("analysis/unstretched/neo-restored-whole.mp3"); full = read("analysis/voice-page/full-reading.mp3")
speed = lambda a, q: np.interp(np.arange(0, len(a) - 1, q), np.arange(len(a)), a)
print(f"NEO restored {len(neo)/4000:.2f} s; share of samples within 2% of its peak {(np.abs(neo) > .98*np.abs(neo).max()).mean():.3f}")
v = np.clip(full[:len(neo)] * 31.6 / np.abs(full).max(), -1, 1); m = np.zeros(len(neo)); m[:len(v)] = v
print("control, loud clipped reading alone: %.2f %s at %.1f s" % best(m)); print("control, the same over NEO at equal power: %.2f %s at %.1f s" % best(m / m.std() + neo / neo.std()))
Q = np.exp(np.arange(np.log(.5), np.log(2) + .001, np.log(1.03))); Q = np.r_[1, Q]
for nm, a in (("forwards", neo), ("backwards", neo[::-1])):
    r = sorted([(*best(speed(a, q)), q) for q in Q], reverse=True); print(nm, "at speed 1: %.2f %s" % best(a)[:2], "; best of all speeds:", ", ".join("%.2f %s at speed %.2f" % (x[0], x[1], x[3]) for x in r[:4]))
