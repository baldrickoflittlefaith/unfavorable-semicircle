"""Puts the flicker into stretches of other videos, compresses them anew and searches them.   python3 plant.py LIST OUT.json
The frames of RECOVER and of CRIMP are used in turn. CHECKS.txt lists the kinds."""
import json, subprocess, sys
import numpy as np
from flicker import Search, cells, frames, template, search, variants

HOSTS = ["moth-3", "locus-2", "fond-1", "harvest", "cullet", "dual-0", "golden", "broad-1", "brother-3", "clean-2"]
KINDS = ["plain", "backward", "held 2", "held 3", "held 5", "30 to 25", "30 to 24", "30 to 20", "25 to 30", "one missing", "one repeated",
         "first 10", "last 10", "inverted", "half", "quarter", "a tenth", "moved, turned, enlarged", "one color channel",
         "over a still picture", "over the moving picture"]
LONG = 600


def planes(path, w, first, count):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf",
                        f"select=gte(n\\,{first})", "-frames:v", str(count), "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(b, "u1").reshape(count, -1)
    return a[:, :w * w].reshape(-1, w, w).astype(float), a[:, w * w:].reshape(-1, 2, w // 2, w // 2).astype(float)


def size_per_frame(path):
    t = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-read_intervals", "%+60", "-show_entries", "packet=size", "-of", "csv=p=0", path],
                       capture_output=True, text=True).stdout.replace(",", " ").split()
    return np.mean([int(x) for x in t])


def change(kind, spot, rng):
    """the frames to plant (0 is black, 1 is white) for one kind"""
    by = {g: [i for q, _, i in variants() if q == g] for g in {v[0] for v in variants()}}
    if kind in by: return spot[by[kind][rng.integers(len(by[kind]))]]
    if kind == "backward": return spot[::-1]
    if kind.startswith("held"): return spot.repeat(int(kind[5:]), 0)
    if kind == "half": return spot / 2
    if kind == "quarter": return spot / 4
    if kind == "a tenth": return spot / 10
    if kind == "inverted": return 1 - spot
    if kind.startswith("moved"):
        big = np.rot90(spot[:, 12:38, 12:38], rng.integers(1, 4), (1, 2)).repeat(2, 1).repeat(2, 2)[:, 1:51, 1:51]
        return np.roll(big, rng.integers(-8, 9, 2), (1, 2))
    return spot


def main():
    rows = {l.split("\t")[1]: l.rstrip("\n").split("\t") for l in open(sys.argv[1])}
    s = Search(template(rows["crimp"][4])); rng = np.random.default_rng(2612); out = []
    r = planes(rows["recover"][4], 52, 120, 19)[0][:, 1:51, 1:51]; c = planes(rows["crimp"][4], 50, 0, 19)[0]
    spots = [np.clip((x - 16) / 219, 0, 1) for x in (r, c)]
    for host in HOSTS:
        path = rows[host][4]; first = int(rng.integers(0, min(int(rows[host][2]) - LONG, 60000))); rate = size_per_frame(path)
        y0, u0 = planes(path, 50, first, LONG)
        for k, kind in enumerate(KINDS):
            f = change(kind, spots[(k + HOSTS.index(host)) % 2], rng); at = int(rng.integers(100, 400)); n = len(f); y, u = y0.copy(), u0.copy(); q = slice(at, at + n)
            if kind == "over a still picture": y[q] = np.maximum(y0[at] * .6, 16 + 219 * f); u[q] = u0[at]
            elif kind == "over the moving picture": y[q] = np.maximum(y0[q], 16 + 219 * f)
            elif kind == "one color channel": y[q] = 16 + 25 * f; u[q] = 128; u[q, 0] += 112 * f.reshape(n, 25, 2, 25, 2).mean((2, 4))
            else: y[q] = 16 + 219 * f; u[q] = 128
            raw = np.concatenate([y.reshape(LONG, -1), u.reshape(LONG, -1)], 1).round().clip(0, 255).astype("u1").tobytes()
            bits = str(int(rate * 8 * 30))
            p = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "50x50", "-r", "30", "-i", "-", "-c:v", "libvpx",
                                  "-b:v", bits, "-threads", "1", "-f", "webm", "-"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            enc = p.communicate(raw)[0]
            dec = subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], input=enc, capture_output=True, check=True).stdout
            got = np.frombuffer(dec, "u1").reshape(-1, 3750)
            d = search(s, [cells(got, 50)])
            out.append(dict(host=host, kind=kind, source=["RECOVER", "CRIMP"][(k + HOSTS.index(host)) % 2], at=at, frames=len(got), bytes=round(len(enc) / LONG, 1), wanted=round(rate, 1), best=d["best"]))
        json.dump(out, open(sys.argv[2], "w")); print(host, first, round(rate, 1), flush=True)


main()
