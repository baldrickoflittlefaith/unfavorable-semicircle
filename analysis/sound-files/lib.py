"""Shared: the list of soundtracks and a reader that decodes them on the fly."""
import subprocess, pathlib, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]
def items(tsv=None):
    o = []
    for l in open(tsv or P/"analysis/sound-files/items.tsv"):
        i, sr, ch, d, n, name, path = l.rstrip("\n").split("\t")
        o.append(dict(id=i, sr=int(sr), ch=int(ch), dur=float(d), n=int(n), name=name, path=path))
    return o
def stream(it, block):
    """yield float32 arrays (block, ch) at the file's own rate; .s16 files are raw clips taken from noise.pkl"""
    ch = it["ch"]
    if it["path"].endswith(".s16"):
        a = np.fromfile(it["path"], "<i2").reshape(-1, ch).astype("f4")/32768
        for i in range(0, len(a), block): yield a[i:i+block]
        return
    p = pathlib.Path(it["path"]); p = p if p.is_absolute() else P/p
    q = subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-i",str(p),"-map","0:a:0","-f","f32le","-"], stdout=subprocess.PIPE)
    while True:
        b = q.stdout.read(block*ch*4)
        if not b: break
        yield np.frombuffer(b[:len(b)//(4*ch)*4*ch], "<f4").reshape(-1, ch)
    q.stdout.close(); q.wait()
def load(it, t0=0, dur=None):
    """a stretch in seconds"""
    if it["path"].endswith(".s16"):
        a = next(stream(it, 1<<30)); s = int(t0*it["sr"]); return a[s:s+int(dur*it["sr"])] if dur else a[s:]
    p = pathlib.Path(it["path"]); p = p if p.is_absolute() else P/p
    c = ["ffmpeg","-nostdin","-v","error","-threads","1"] + (["-ss",str(t0)] if t0 else []) + ["-i",str(p)] + (["-t",str(dur)] if dur else []) + ["-map","0:a:0","-f","f32le","-"]
    b = subprocess.run(c, capture_output=True).stdout
    return np.frombuffer(b, "<f4").reshape(-1, it["ch"])
