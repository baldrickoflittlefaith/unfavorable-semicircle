"""sounds.py : the list of sounds and how they are read. One copy of every different long soundtrack in the player. As a program: writes sounds.tsv (name, coder, rate, channels, seconds, file)."""
import json, pathlib, subprocess, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; H = pathlib.Path(__file__).resolve().parent
def probe(f):
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,sample_rate,channels", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip().split(",")
    return (q[0], int(q[1]), int(q[2])) if len(q) >= 3 else None
def read(f, a, d, ch, sr):
    """side by side: channels x samples, at the copy's own rate"""
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", "%.6f" % a, "-t", "%.6f" % d, "-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch).T
def levels(f, ch, sr, L=30):
    """loudness of each L seconds, all sides, by one reading of the whole file"""
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], stdout=subprocess.PIPE); o = []; m = int(L*sr)*4*ch
    while True:
        b = p.stdout.read(m)
        if len(b) < m//2: break
        x = np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch); s = x.reshape(-1, ch)[:len(x)//int(sr)*int(sr)].reshape(-1, int(sr), ch); o.append(s.std(1).max(0) if len(b) == m else s.std(1).max(0)*0)
    p.wait(); return np.array(o)
def table(): return [l.rstrip("\n").split("\t") for l in open(H/"sounds.tsv")]
if __name__ == "__main__":
    ix = {}
    for d in ("one-offs", "archive-org", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "sources"):
        for f in (P/d).rglob("*"):
            if f.suffix in (".webm", ".mp4", ".mkv"): ix.setdefault(f.name, f)
    seen = set(); o = open(H/"sounds.tsv", "w"); n = 0
    for v in sorted(json.load(open(P/"viewer/web/manifest.json"))["videos"], key=lambda v: v["duration"]):
        if v["audio"] in seen: continue
        seen.add(v["audio"]); f = ix[v["file"]]; q = probe(f); n += 1
        if q: print("%s/%s" % (v["coll"], v["slug"]), *q, "%.2f" % v["duration"], f.relative_to(P), sep="\t", file=o)
