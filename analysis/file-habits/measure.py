"""measure.py GROUP...: measure the habits in habits.txt for the files in files.tsv whose account is named -> measures.tsv (appends, skips what is done).
Run: nice python3 -I analysis/file-habits/measure.py first second newing twitter1"""
import csv, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
H = "analysis/file-habits/"; OUT = H + "measures.tsv"; SR = 48000
COLS = "account work item w h fps frames vlen alen speed beat true_frames changes first_hold first_luma last_luma last_same m601 m709 matrix ylow yhigh yunder yover ach sound lr cutoff dc_l dc_r peak clip tail_silent path".split()

def packets(p):
    q = subprocess.Popen(["ffprobe", "-v", "error", "-show_entries", "packet=codec_type,pts_time,duration_time", "-of", "csv=p=0", p], stdout=subprocess.PIPE, text=True)
    n = {"video": 0, "audio": 0}; end = {"video": 0., "audio": 0.}
    for l in q.stdout:
        t = l.strip().split(",")
        if t[0] not in n: continue
        n[t[0]] += 1
        try: e = float(t[1]) + (float(t[2]) if len(t) > 2 and t[2] not in ("N/A", "") else 0)
        except (ValueError, IndexError): continue
        end[t[0]] = max(end[t[0]], e)
    return n["video"], end["video"], end["audio"]

def yuv(p, w, h, before, after):
    ew, eh = w // 2 * 2, h // 2 * 2; n = ew * eh * 3 // 2; o = []
    q = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *before, "-i", p, "-map", "0:v:0", "-enc_time_base", "1:90000", "-fps_mode", "passthrough", *after, "-vf", f"crop={ew}:{eh}:0:0", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    k = max(1, (1 << 24) // n)
    while b := q.stdout.read(n * k):
        a = np.frombuffer(b[:len(b) // n * n], np.uint8).reshape(-1, n); s = ew * eh
        o.append(np.stack([a[:, :s].mean(1), a[:, s:s * 5 // 4].mean(1), a[:, s * 5 // 4:].mean(1), a[:, :s].min(1), a[:, :s].max(1)], 1).astype(np.float32))
    q.wait(); return np.concatenate(o) if o else np.zeros((0, 5), np.float32)

def speed(x, fps):
    d = np.abs(np.diff(x[:, :3], axis=0)).max(1) > 4; k = np.arange(len(x)); ch = int(d.sum())
    if ch < 300 or fps < 2: return "", "", ch
    for f in np.arange(.5, fps - .4, .5):
        ph = np.arange(0, 1, 1 / 60); w = [(d & (np.diff(np.floor(k * f / fps + p + 1e-9).astype(int)) == 0)).sum() for p in ph]
        if min(w) / ch / (1 - f / fps) < .1:
            p = ph[int(np.argmin(w))]; rep = np.where(np.diff(np.floor(k * f / fps + p + 1e-9).astype(int)) == 0)[0] + 1
            return f, int(rep[0] % 6) if f == 25 and fps == 30 else "", ch
    return "own", "", ch

def matrix(x):
    y, u, v = (x[:, 0] - 16) * 255 / 219, (x[:, 1] - 128) * 255 / 224, (x[:, 2] - 128) * 255 / 224; r = []
    for a, b, c, e in ((1.402, .344136, .714136, 1.772), (1.5748, .187324, .468124, 1.8556)):
        rgb = np.stack([y + a * v, y - b * u - c * v, y + e * u]); r.append(float(((rgb < -6) | (rgb > 261)).any(0).mean()))
    m = "601" if r[1] > .01 and r[0] < r[1] / 3 else "709" if r[0] > .01 and r[1] < r[0] / 3 else ""
    return r[0], r[1], m

def pcm(p, before, dur):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *before, "-i", p, "-map", "0:a:0", "-t", str(dur), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b, "<f4")

def one(r):
    p = r["path"]; w, h = int(r["w"]), int(r["h"]); n, vl, al = packets(p); a, b = r["fps"].split("/"); fps = float(a) / float(b)
    x = yuv(p, w, h, [], ["-frames:v", "40000"]); rf = round(fps) if fps >= 2 else round(n / vl)
    n = len(x) if len(x) < 40000 else round(vl * rf)  # packets are not frames: VP8 has hidden ones
    t = yuv(p, w, h, ["-sseof", "-12"], []) if vl > 1300 else x
    sp, beat, ch = speed(x, rf); d = np.abs(np.diff(x[:, :3], axis=0)).max(1) > 4 if len(x) > 1 else np.zeros(0, bool); m = matrix(np.concatenate([x, t]) if t is not x else x)
    hold = int(np.argmax(d)) + 1 if d.any() else len(x); lastsame = bool(len(t) > 1 and np.abs(t[-1, :3] - t[-2, :3]).max() <= 4)
    o = dict(account=r["account"], work=r["work"], item=r["item"], w=w, h=h, fps=rf, frames=n, vlen=round(vl, 3), alen=round(al, 3), speed=sp, beat=beat, true_frames=round(n * sp / rf, 1) if isinstance(sp, float) else n, changes=ch, first_hold=hold,
        first_luma=round(float(x[0, 0]), 1) if len(x) else "", last_luma=round(float(t[-1, 0]), 1) if len(t) else "", last_same=int(lastsame), m601=round(m[0], 4), m709=round(m[1], 4), matrix=m[2],
        ylow=int(x[:, 3].min()) if len(x) else "", yhigh=int(x[:, 4].max()) if len(x) else "", yunder=round(float((x[:, 0] < 10).mean()), 4), yover=round(float((x[:, 0] > 241).mean()), 4), ach=r["ach"], path=p)
    if r["ach"]:
        c = int(r["ach"]); S = [pcm(p, [], 600)]
        if al > 700: S += [pcm(p, ["-ss", str(al * k / 6)], 30) for k in range(1, 6)]
        tail = pcm(p, ["-ss", str(max(0, al - 30))], 40) if al > 60 else S[0]
        z = np.concatenate([s[:len(s) // c * c].reshape(-1, c) for s in S if len(s) >= c]).astype(np.float64); pk = float(np.abs(z).max()); o["peak"] = round(pk, 4); o["sound"] = "silent" if pk < 1e-3 else "present"
        tl = tail[:len(tail) // c * c].reshape(-1, c); loud = np.where(np.abs(tl).max(1) > 3e-4)[0]; o["tail_silent"] = round((len(tl) - 1 - loud[-1] if len(loud) else len(tl)) / SR, 2)
        if pk >= 1e-3:
            sec = z[:len(z) // SR * SR].reshape(-1, SR, c) if len(z) >= SR else z[None]; e = (sec ** 2).mean((1, 2)); act = sec[e > e.max() * 1e-4]; f = act.reshape(-1, c)
            o["dc_l"] = round(float(f[:, 0].mean()), 4); o["dc_r"] = round(float(f[:, -1].mean()), 4); o["clip"] = round(float((np.abs(f) > .99 * pk).mean()), 5)
            if c == 2:
                g = f - f.mean(0); q = np.sqrt((g[:, 0] ** 2).mean() * (g[:, 1] ** 2).mean()); o["lr"] = round(float((g[:, 0] * g[:, 1]).mean() / q), 4) if q > 1e-9 else 0
            N = 4096; g = f[:len(f) // N * N, 0].reshape(-1, N) if np.abs(f[:, 0]).max() >= np.abs(f[:, -1]).max() * .1 else f[:len(f) // N * N, -1].reshape(-1, N)
            g = g[::max(1, len(g) // 3000)]; s = (np.abs(np.fft.rfft((g - g.mean(1, keepdims=True)) * np.hanning(N), axis=1)) ** 2).mean(0); s = np.convolve(s, np.ones(17) / 17, "same"); fr = np.fft.rfftfreq(N, 1 / SR); ok = np.where((s > s[fr > 20].max() * 1e-6) & (fr > 20))[0]; o["cutoff"] = int(fr[ok[-1]]) if len(ok) else ""
    return "\t".join(str(o.get(k, "")) for k in COLS)

if __name__ == "__main__":
    rows = list(csv.DictReader(open(H + "probe.tsv"), delimiter="\t")); by = {}
    for r in rows:
        if r["account"] in sys.argv[1:]: by.setdefault((r["account"], r["work"]), []).append(r)
    todo = [fs[int(i * len(fs) / min(12, len(fs)))] for fs in by.values() for i in range(min(12, len(fs)))]
    done = {l.rstrip("\n").split("\t")[-1] for l in open(OUT)} if os.path.exists(OUT) else set()
    if not done: open(OUT, "w").write("\t".join(COLS) + "\n")
    todo = [r for r in todo if r["path"] not in done]; print(len(todo), "to do", flush=True)
    with ProcessPoolExecutor(3) as ex, open(OUT, "a") as f:
        from concurrent.futures import as_completed
        fu = {ex.submit(one, r): r for r in todo}
        for k in as_completed(fu):
            try: f.write(k.result() + "\n"); f.flush()
            except Exception as e: print("failed", fu[k]["item"], repr(e), flush=True)
    print("finished")
