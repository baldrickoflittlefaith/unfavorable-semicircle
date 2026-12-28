"""Is any of the 36 known characters in DEPTH, 574016 or RAPID, at normal speed? Best likeness to any of them, 1 = the same recording.
Run from the project folder: python3 -B analysis/voice-page/depth_check.py FOLDER_OR_FILE... >> analysis/voice-page/depth_check.txt
Uses the matching in tools/transcribe.py, on the mix, each side, and the left side minus the right. Above 0.85 counts as a match."""
import sys, subprocess, pathlib, numpy as np
sys.path.insert(0, "tools"); import transcribe as T
known = T.templates()
def side(f, pan):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-map", "0:a:0", "-af", f"aformat=channel_layouts=stereo,pan=mono|c0={pan}", "-ar", "4000", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
def best(a):
    out = (0, "", 0)
    for k in range(0, max(1, len(a) - 4000), 40000):
        w = a[k:k + 48000]; keep = T.sound; T.sound = lambda *_: w
        try: hits, _ = T.hear(None, known)
        finally: T.sound = keep
        if hits: out = max(out, (hits[0][0], hits[0][1], hits[0][2] + k / 4000))
    return out
for arg in sys.argv[1:]:
    p = pathlib.Path(arg); R = []
    for f in sorted(p.rglob("*")) if p.is_dir() else [p]:
        if f.suffix.lower() in T.MEDIA | {".flac", ".mp3", ".opus"}:
            for n, pan in (("mix", "0.5*c0+0.5*c1"), ("left", "c0"), ("right", "c1"), ("difference", "c0-c1")): R.append((*best(side(f, pan)), n, f.name))
    R.sort(reverse=True); print(f"{p.name}: {len(R)//4} files, {sum(r[0] > .85 for r in R)} matches over 0.85; best:"); [print("   %.2f %s at %.1f s, %s, %s" % r) for r in R[:4]]
