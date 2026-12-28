#!/usr/bin/env python3
"""What the sound viewer (/wiki/sound-viewer) needs to open any stretch of a soundtrack: writes viewer/sounds/.

The sound itself is not copied. The browser fetches part of the video file that the player already uses, and decodes it.
For each different soundtrack this makes
  HASH.json   where each piece of about 20 seconds lies in the video file, and where the pictures below lie in HASH.bin
  HASH.bin    for soundtracks over 200 seconds: spectrograms and wave outlines made in advance, at several scales
              (and for MP4s, the place of every packet of sound in the file)
and index.json, which says which soundtrack each video has, and which videos share one.

    nice python3 -B viewer/sounds.py [collection/name ...]

needs numpy, scipy and Pillow. It skips what is already made; delete viewer/sounds/ to start afresh.
"""
import base64, io, json, os, struct, subprocess, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import fft

HERE = Path(__file__).resolve().parent
ROOT, OUT = HERE.parent, HERE / "sounds"
PIECE = 20        # seconds in a piece of sound (30 in soundtracks over an hour, 60 in those over three)
LONG = 200        # seconds; shorter soundtracks are drawn from the sound itself
STEP, WIDE = .1, 1024   # seconds to a column of the finest picture, and columns in one picture. Each scale has columns four times as long as the one before
N = 4096          # samples in each measurement of pitch
# Rows of the pictures, from low to high: 160 up to 4,000 Hz, 64 up to 8,000 Hz and 96 up to 24,000 Hz. sounds.js must agree.
EDGES = np.r_[np.linspace(0, 4000, 161)[:-1], np.linspace(4000, 8000, 65)[:-1], np.linspace(8000, 24000, 97)]
FLOOR = 120       # a grey of 0 is this many decibels below the loudest possible tone, and 255 is that tone


# ---- WebM and Matroska: a head, then clusters of a few seconds that can be fetched one by one
def number(f, keep=False):
    b = f.read(1)
    if not b: return None, 0
    n = 9 - b[0].bit_length()
    v = b[0] if keep else b[0] & (0xff >> n)
    rest = f.read(n - 1)
    for c in rest: v = v << 8 | c
    if not keep and v == (1 << 7 * n) - 1: v = -1   # size unknown
    return v, n


def clusters(path):
    """The head that makes any run of clusters playable, and [(first byte, end, time in seconds)]."""
    size, found, head, scale = path.stat().st_size, [], b"", 1_000_000
    with open(path, "rb") as f:
        while f.tell() < size:
            at = f.tell(); kind, _ = number(f, True); long, _ = number(f); body = f.tell()
            if kind == 0x18538067: continue                        # Segment: step inside
            end = body + long if long >= 0 else size
            if kind == 0x1549A966:                                  # Info: the clock
                raw = f.read(long); i = raw.find(b"\x2a\xd7\xb1")
                if i >= 0: scale = int.from_bytes(raw[i + 4:i + 4 + (raw[i + 3] & 15)])
                f.seek(at); head += f.read(end - at)
            elif kind == 0x1654AE6B: f.seek(at); head += f.read(end - at)   # Tracks
            elif kind == 0x1F43B675:
                assert long >= 0, "cluster of unknown size"
                k, _ = number(f, True); n, _ = number(f)
                while k != 0xE7: f.seek(n, 1); k, _ = number(f, True); n, _ = number(f)
                found.append((at, end, int.from_bytes(f.read(n)) * scale / 1e9))
            f.seek(end)
    fields = b"\x42\x86\x81\x01\x42\xf7\x81\x01\x42\xf2\x81\x04\x42\xf3\x81\x08\x42\x82\x84webm\x42\x87\x81\x04\x42\x85\x81\x02"
    return b"\x1a\x45\xdf\xa3" + bytes([0x80 | len(fields)]) + fields + b"\x18\x53\x80\x67\x01" + b"\xff" * 7 + head, found


# ---- MP4: the place of every packet of AAC, from which the browser makes a plain AAC stream
RATES = [96000, 88200, 64000, 48000, 44100, 32000, 24000, 22050, 16000, 12000, 11025, 8000]


def packets(path):
    rows = run("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "packet=pts_time,size,pos", "-of", "csv=p=0", path).decode().split()
    return [(float(t), int(p), int(s)) for t, s, p in (r.split(",")[:3] for r in rows)]


def adts(size, profile, rate, ch):
    n = size + 7
    return bytes([0xff, 0xf1, profile << 6 | rate << 2 | ch >> 2, (ch & 3) << 6 | n >> 11, n >> 3 & 255, (n & 7) << 5 | 31, 0xfc])


def run(*args):
    return subprocess.run([str(a) for a in args], check=True, capture_output=True).stdout


def pcm(data, ch):
    x = subprocess.run(["ffmpeg", "-v", "quiet", "-threads", "1", "-i", "pipe:0", "-map", "0:a:0", "-f", "f32le", "-"], input=data, capture_output=True).stdout
    return np.frombuffer(x, "<f4").reshape(-1, ch)


class Pictures:
    """Spectrograms and outlines, built while the sound streams past, at every scale."""
    def __init__(self, rate, sides):
        self.rate, self.hop, self.sides = rate, rate * STEP / 2, sides
        self.win = np.hanning(N).astype("f4"); self.gain = (2 / self.win.sum()) ** 2
        f = np.arange(N // 2 + 1) * rate / N
        self.first = np.minimum(np.searchsorted(f, EDGES[:-1]), N // 2); self.none = EDGES[:-1] >= rate / 2
        self.tail = np.zeros((len(sides), N // 2), "f4"); self.start = -(N // 2); self.k = 0    # start: the sample that tail[0] is
        self.rest = np.zeros((len(sides), 0), "f4")
        self.levels = [dict(spec=[], env=[], up_spec=None, up_env=None) for _ in range(8)]
        self.files = {s: [[] for _ in range(8)] for s in sides}

    def feed(self, x, last=False):   # x: sides × samples
        y = np.concatenate([self.tail, x] + ([np.zeros((len(x), N), "f4")] if last else []), axis=1)
        end = self.start + y.shape[1]; k = self.k
        while round(k * self.hop) + N // 2 <= end: k += 1
        k -= (k - self.k) % 2; ks = np.arange(self.k, k); self.k = k
        for i in range(0, len(ks), 512):
            seg = np.stack([y[:, a:a + N] for a in (round(j * self.hop) - N // 2 - self.start for j in ks[i:i + 512])], 1)     # sides × times × N
            p = np.abs(fft.rfft(seg * self.win, axis=2)) ** 2 * self.gain
            p = np.maximum.reduceat(p, self.first, axis=2); p[:, :, self.none] = 0
            self.add(0, (p[:, ::2] + p[:, 1::2]) / 2, "spec")
        keep = max(0, round(k * self.hop) - N // 2 - self.start)
        self.tail = y[:, keep:].copy(); self.start += keep
        e = np.concatenate([self.rest, x], axis=1); w = round(self.rate * STEP); n = e.shape[1] // w   # outlines: the lowest and highest sample of each column
        self.rest = e[:, n * w:].copy()
        if n: b = e[:, :n * w].reshape(len(x), n, w); self.add(0, np.stack([b.min(2), b.max(2)], 2), "env")
        if last: self.finish()

    def add(self, l, a, what):
        L = self.levels[l]; L[what].append(a)
        if l + 1 < len(self.levels):
            c = a if L["up_" + what] is None else np.concatenate([L["up_" + what], a], 1); n = c.shape[1] // 4 * 4
            L["up_" + what] = c[:, n:]
            if n: self.add(l + 1, self.four(c[:, :n].reshape(len(c), n // 4, 4, -1), what), what)
        self.flush(l)

    def four(self, q, what):
        return q.mean(2) if what == "spec" else np.stack([q[..., 0].min(2), q[..., 1].max(2)], 2)

    def flush(self, l, last=False):
        L = self.levels[l]; have = [sum(a.shape[1] for a in L[w]) for w in ("spec", "env")]
        while min(have) >= (1 if last else WIDE):
            s, e = (np.concatenate(L[w], 1) for w in ("spec", "env"))
            for i, side in enumerate(self.sides):
                g = np.zeros((WIDE, len(EDGES) - 1), "u1"); p = s[i, :WIDE]; g[:len(p)] = np.clip((10 * np.log10(np.maximum(p, 1e-13)) + FLOOR) * 255 / FLOOR, 0, 255)
                o = np.zeros((WIDE, 2), "i1"); v = e[i, :WIDE]; o[:len(v)] = np.clip(np.stack([np.floor(v[:, 0] * 127), np.ceil(v[:, 1] * 127)], 1), -127, 127)
                b = io.BytesIO()
                if g.any(): Image.fromarray(g.T[::-1]).save(b, "webp", quality=75, method=3)
                self.files[side][l].append(o.tobytes() + b.getvalue())
            L["spec"], L["env"] = [s[:, WIDE:]], [e[:, WIDE:]]; have = [max(0, s.shape[1] - WIDE), max(0, e.shape[1] - WIDE)]

    def finish(self):
        if self.rest.shape[1]: self.add(0, np.stack([self.rest.min(1), self.rest.max(1)], 1)[:, None], "env")
        for l, L in enumerate(self.levels):
            for w in ("spec", "env"):    # the odd columns at the end go up a scale too
                c = L["up_" + w]
                if c is not None and c.shape[1]: self.add(l + 1, self.four(c[:, None], w), w)
            self.flush(l, True)


def make(key, h, path):
    t0 = time.time(); out = {}
    s = json.loads(run("ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_name,profile,sample_rate,channels", "-of", "json", path))["streams"][0]
    rate, ch = int(s["sample_rate"]), s["channels"]
    with open(path, "rb") as media:
        table = b""
        if path.suffix in (".webm", ".mkv"):
            head, cl = clusters(path); groups, a = [], 0      # a piece is a run of clusters, and is fetched with the cluster before it, so that the decoder has settled
            for i in range(1, len(cl) + 1):
                if i == len(cl) or cl[i][2] - cl[a][2] >= (60 if cl[-1][2] > 10800 else 30 if cl[-1][2] > 3600 else PIECE): groups.append((a, i)); a = i
            spans = [(cl[max(0, a - 1)][0], cl[b - 1][1], cl[max(0, a - 1)][2], cl[a][2]) for a, b in groups]
            def read(i): media.seek(spans[i][0]); return head + media.read(spans[i][1] - spans[i][0])
            out["head"] = base64.b64encode(head).decode()
        else:
            pk = packets(path); say = (1, RATES.index(rate // 2 if "HE" in s["profile"] else rate), 1 if s["profile"] == "HE-AACv2" else ch)
            per, before = 2584 if len(pk) > 465000 else 1292 if len(pk) > 155000 else 860, 12
            groups = [(a, min(len(pk), a + per)) for a in range(0, len(pk), per)]
            if len(groups) > 1 and groups[-1][1] - groups[-1][0] < 100: groups[-2:] = [(groups[-2][0], groups[-1][1])]
            spans = []
            for a, b in groups:
                a0 = max(0, a - before); lo = min(p for _, p, _ in pk[a0:b]); hi = max(p + n for _, p, n in pk[a0:b])
                spans.append((lo, hi, pk[a0][0], pk[a][0], len(table), b - a0))
                table += b"".join(struct.pack("<IH", p - lo, n) for _, p, n in pk[a0:b])
            def read(i):
                a, b = groups[i]; o = []
                for _, p, n in pk[max(0, a - before):b]: media.seek(p); o.append(adts(n, *say) + media.read(n))
                return b"".join(o)
            out["aac"] = say
        # The whole soundtrack, a stretch at a time. Each piece is decoded by itself too, and looked for in it, so that pieces can be joined to the exact sample.
        full = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "quiet", "-threads", "1", "-i", str(path), "-map", "0:a:0", "-f", "f32le", "-"], stdout=subprocess.PIPE)
        block = rate * 30 * ch * 4; held, held_at, total, over = np.zeros((0, ch), "f4"), 0, 0, False
        pics, differ, energy, long = None, 0., 0., spans[-1][3] + PIECE > LONG
        def more():
            nonlocal held, total, over, pics, differ, energy
            b = full.stdout.read(block); x = np.frombuffer(b[:len(b) // (4 * ch) * 4 * ch], "<f4").reshape(-1, ch); over = len(b) < block
            total += len(x); held = np.concatenate([held, x])
            if ch == 2: differ += float(np.square(x[:, 0] - x[:, 1], dtype="f8").sum()); energy += float(np.square(x, dtype="f8").sum())
            if long:
                pics = pics or Pictures(rate, ["m"] if ch == 1 else ["l", "r", "d"])
                pics.feed(x.T if ch == 1 else np.stack([x[:, 0], x[:, 1], (x[:, 0] - x[:, 1]) / 2]), over)
        pieces, slip, bad = [], 0, 0
        for i, sp in enumerate(spans):
            want = round(sp[2] * rate) + slip; end = round((spans[i + 1][3] if i + 1 < len(spans) else sp[3] + 70) * rate)
            while not over and total < end + rate * 3: more()
            cut = max(0, want - rate - held_at); held, held_at = held[cut:], held_at + cut; here = held[:max(0, end - held_at)]
            x = pcm(read(i), ch) if len(here) and np.ptp(here) > 1e-3 else here[:0]     # in silence there is nothing to place
            at = None
            for part in (.5, .15, .85, .3, .7):                      # a place where the two can be laid over each other
                k = max(min(rate // 2, len(x) // 3), int(len(x) * part)); probe = x[k:k + 1024]
                if len(probe) < 1024 or np.ptp(probe) < 1e-3: continue
                lo = max(0, want + k - 6000 - held_at); area = held[lo:max(0, want + k + 7024 - held_at)]
                if len(area) < 1024: continue
                w = np.lib.stride_tricks.sliding_window_view(area[:, 0], 1024)[:, ::16]; d = np.abs(w - probe[None, ::16, 0]).max(1)
                near = [n for n in np.flatnonzero(d < d.min() + 1e-4) if np.abs(area[n:n + 1024] - probe).max() < 2e-3]
                if near: at = int(min((n + lo + held_at - k for n in near), key=lambda v: abs(v - want))); break
            if at is None: at = want; bad += bool(len(x) and np.ptp(x) > 1e-2)
            else: slip = at - round(sp[2] * rate)
            pieces.append([sp[0], sp[1], at, at + round((sp[3] - sp[2]) * rate) if i else 0, *sp[4:]])
        while not over: more()
        full.wait()
    one = ch == 2 and differ <= 1e-6 * energy
    out |= dict(rate=rate, ch=ch, same=int(one), n=total, pieces=pieces)
    data = [table]; size = len(table)
    if pics:
        out["pics"] = {}
        for side in ["m"] if ch == 1 else ["l"] if one else ["l", "r", "d"]:   # each: first byte, then the size of every picture, scale by scale, up to the first scale that fits in one
            scales = pics.files[side]; scales = scales[:next((i for i, l in enumerate(scales) if len(l) == 1), len(scales) - 1) + 1]
            out["pics"]["m" if one else side] = [size, [[len(t) for t in l] for l in scales]]
            data += [t for l in scales for t in l]; size += sum(len(t) for l in scales for t in l)
    if size: (OUT / f"{h}.new").write_bytes(b"".join(data)); (OUT / f"{h}.new").replace(OUT / f"{h}.bin")
    (OUT / f"{h}.json").write_text(json.dumps(out, separators=(",", ":")))
    return f"{key:26s}{total / rate:9.1f} s {ch} {'same' if one else '    '} {len(pieces):5} pieces, {bad} not placed  {size / 1e6:7.2f} MB  {time.time() - t0:5.0f} s"


def main():
    OUT.mkdir(exist_ok=True)
    where = {r["url"]: r["path"] for r in json.loads((HERE / "routes.json").read_text()) if r["url"].startswith("/v/")}
    videos = json.loads((HERE / "web/manifest.json").read_text())["videos"]
    index, jobs, only = {}, [], sys.argv[1:]
    for v in videos:
        key, h = f'{v["coll"]}/{v["slug"]}', v["audio"]
        if h.startswith("none"): continue
        if h not in index:
            index[h] = dict(src=v["src"]["original"], videos=[])
            if not (OUT / f"{h}.json").exists() and (not only or key in only): jobs.append((v["duration"], key, h, ROOT / where[v["src"]["original"].split("?")[0]]))
        index[h]["videos"].append(key)
    (OUT / "index.json").write_text(json.dumps(index))
    with ProcessPoolExecutor(2) as pool:
        for f in as_completed([pool.submit(make, *j[1:]) for j in sorted(jobs, key=lambda j: ("locus" in j[1], j[0]))]):
            try: print(f.result(), flush=True)
            except Exception as e: print("FAILED", repr(e), flush=True)
    print(len(index), "soundtracks,", round(sum(f.stat().st_size for f in OUT.iterdir()) / 1e6), "MB")


if __name__ == "__main__":
    os.environ["OMP_NUM_THREADS"] = "1"
    main()
