#!/usr/bin/env python3
"""Reduce every video to one RGB pixel per frame (the frame's mean colour).

Writes composites/<collection>/<slug>.rgb, 3 bytes per decoded frame, in order.
Frames are taken exactly as decoded: none are duplicated or dropped to suit a
frame rate. Existing files are kept, so only new videos are processed.
Then adds pixel URLs, frame counts and likely widths to web/manifest.json and
routes.json, so run it after build.py (rebuild.sh does both).

    composites.py           reduce everything, then publish
    composites.py --ready   publish only what has been reduced so far (long videos can take an hour)
"""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import addresses

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def reduce(job):
    src, out = job
    if out.exists():
        return
    size = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                           "-of", "csv=p=0", src], check=True, capture_output=True, text=True).stdout
    w, h = map(int, size.strip().strip(",").split(",")[:2])
    frame = w * h * 3
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", src, "-map", "0:v:0",
                          "-fps_mode", "passthrough", "-sws_flags", "accurate_rnd+full_chroma_int+full_chroma_inp",
                          "-vf", "scale=in_color_matrix=bt601",  # five videos are labelled BT.709, and none was made by it (analysis/composite-check)
                          "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    part = out.with_suffix(".part")
    with open(part, "wb") as f:
        while buf := p.stdout.read(frame * 1024):
            assert len(buf) % frame == 0, f"partial frame in {src}"
            a = np.frombuffer(buf, np.uint8).reshape(-1, w * h, 3)
            f.write(((a.sum(1, dtype=np.uint32) * 2 + w * h) // (2 * w * h)).astype(np.uint8).tobytes())
    if p.wait():
        part.unlink()
        raise RuntimeError(f"ffmpeg failed on {src}")
    part.replace(out)


# Stabilitory Newing hides its pictures in the bar charts instead: each column's
# height (white pixels out of 38) is one sample, and one column over time is a
# picture. Method by N25_CT13, from the wiki. The charts change every STEP frames.
COLUMN_SETS = {"brother": 30, "belt": 2, "rate": 1}


def column_heights(src):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", src, "-map", "0:v:0", "-fps_mode",
                          "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, stdout=subprocess.PIPE).stdout
    return (np.frombuffer(raw, np.uint8).reshape(-1, 50, 50)[:, :38] >= 128).sum(1).astype(np.uint8)


def build_columns(name, sources):
    """Writes column 1's samples, then column 2's, and so on (50 columns)."""
    out = HERE / "composites" / "columns" / f"{name}.col"
    if not out.exists():
        out.parent.mkdir(exist_ok=True)
        with ThreadPoolExecutor(3) as pool:
            heights = np.concatenate(list(pool.map(column_heights, sources)))
        out.write_bytes(heights[::COLUMN_SETS[name]].T.tobytes())
    return out


def likely_widths(px, longest=4000):
    """Row lengths at which the pixel sequence resembles itself, best first.

    Autocorrelation peaks that stand out from their neighbourhood. When a peak
    repeats at 2x, 3x... its length, those repeats pin down the fraction.
    """
    n, longest = len(px), min(longest, len(px) // 4)
    y = px - px.mean(0)
    if longest < 60 or not y.any():
        return []
    m = 1 << (2 * n - 1).bit_length()
    ac = sum(np.fft.irfft(np.abs(np.fft.rfft(y[:, c], m)) ** 2, m)[:longest + 1] for c in range(3))
    ac /= np.arange(n, n - longest - 1, -1)
    ac /= ac[0]
    padded = np.pad(ac, 25, mode="reflect")
    rise = ac - np.median(np.lib.stride_tricks.sliding_window_view(padded, 51), axis=1)
    lags = np.arange(8, longest)
    peaks = lags[(ac[lags] >= ac[lags - 1]) & (ac[lags] >= ac[lags + 1]) & (rise[lags] >= .08)]
    found = []
    for p in sorted(map(int, peaks), key=lambda p: -rise[p]):
        if any(abs(p / w - max(1, round(p / w))) < .015 * max(1, round(p / w)) for w in found):
            continue  # a neighbour or multiple of a width already found
        w = float(p)
        for k in range(2, 6):
            near = np.arange(round(k * w) - 2, round(k * w) + 3)
            if near[-1] >= longest:
                break
            best = int(near[np.argmax(ac[near])])
            if rise[best] < .4 * rise[p]:
                break
            w = best / k
        found.append(round(w, 2))
        if len(found) == 3:
            break
    return found


def main():
    jobs = []
    manifest = json.loads((HERE / "web" / "manifest.json").read_text())
    where = {r["url"]: r["path"] for r in addresses.load()}
    for v in manifest["videos"]:
        out = HERE / "composites" / v["coll"] / f"{v['slug']}.rgb"
        out.parent.mkdir(parents=True, exist_ok=True)
        jobs.append((v["duration"], ROOT / where[v["src"]["original"].split("?")[0]], out))
    files = [j[1] for j in jobs]
    jobs.sort(key=lambda j: -j[0])  # longest first, so workers finish together
    start = time.time()
    if "--ready" not in sys.argv:
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(reduce, [j[1:] for j in jobs]))
    print(f"{len(jobs)} videos in {time.time() - start:.0f}s")

    routes = addresses.load(without="/c/")

    def publish(path, url):
        px = np.fromfile(path, np.uint8).reshape(-1, 3)
        return dict(src=addresses.add(routes, path, url), frames=len(px), widths=likely_widths(px))

    for v in manifest["videos"]:
        if (HERE / "composites" / v["coll"] / f"{v['slug']}.rgb").exists():
            v["pixels"] = publish(HERE / "composites" / v["coll"] / f"{v['slug']}.rgb", f"/c/{v['coll']}/{v['slug']}.rgb")
    manifest["series"] = []
    for coll in ("brother", "belt", "brine"):  # a whole series end to end, in number order
        if not any(v["coll"] == coll and "pixels" in v for v in manifest["videos"]):
            continue  # its videos are not here
        path = HERE / "composites" / f"{coll}.rgb"
        path.write_bytes(b"".join((HERE / "composites" / coll / f"{v['slug']}.rgb").read_bytes()
                                  for v in manifest["videos"] if v["coll"] == coll))
        manifest["series"].append(dict(coll=coll, pixels=publish(path, f"/c/{coll}.rgb")))
    manifest["columns"] = []
    for name, step in COLUMN_SETS.items():
        ids = [i for i, v in enumerate(manifest["videos"]) if v["coll"] == name or (name == "rate" and v["slug"] == "rate")]
        if not ids:
            continue
        path = build_columns(name, [files[i] for i in ids])
        n = path.stat().st_size // 50
        manifest["columns"].append(dict(name=name, step=step, videos=ids, pixels=dict(
            src=addresses.add(routes, path, f"/c/columns/{name}.col"), frames=n, widths=[round(n ** .5)])))
        print("columns", name, n, "samples, square side", n ** .5)
    addresses.save(routes)
    addresses.dump(HERE / "web" / "manifest.json", manifest)
    for x in manifest["series"] + [v for v in manifest["videos"] if "pixels" in v]:
        if x["pixels"]["widths"] and x.get("coll") != "brother":
            print(x["coll"], x.get("slug", "(series)"), x["pixels"]["widths"])


if __name__ == "__main__":
    main()


