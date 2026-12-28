#!/usr/bin/env python3
"""Which videos flash: writes flashes.tsv, and "flash" in web/manifest.json. Run after frames.py (rebuild.sh does).

A video flashes if a quarter of its picture or more changes color more than three times within one second. The picture is
divided into 8 x 8 squares. A change is counted when red, green or blue of a square's mean color is at least a tenth of the
scale (26 of 255) away from where it was at the last change counted. This is stricter than the usual limit (WCAG 2.3.1), which counts pairs of
changes of brightness. Two measurements are joined, and the larger number stands:
  - the mean color of every frame, from composites/, over the whole video;
  - the 64 squares, in six stretches of 10 seconds: the beginning, and five spread over the video.
A pattern finer than a square, or a flash between the stretches that leaves the mean as it is, is not seen. For the series of
short clips, 40 clips each, evenly spread, are measured as a whole, and the largest number stands for the series.

    flashes.py          measure what flashes.tsv lacks, then update the manifest
"""
import json, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import addresses

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
KEPT = HERE / "flashes.tsv"
STEP, AREA, LIMIT = 26, 16, 3


def most(px, rate):
    """The largest number of changes within one second that a quarter of the squares (or the one mean color) reaches. px: frames x squares x 3."""
    if len(px) < 2:
        return 0
    last, changed = px[0].astype(int), np.zeros(px.shape[:2], np.int32)
    for i, now in enumerate(px[1:].astype(int), 1):
        far = np.abs(now - last).max(1) >= STEP
        changed[i], last = far, np.where(far[:, None], now, last)
    n = max(1, round(rate))
    total = np.vstack([np.zeros((1, px.shape[1]), np.int32), changed.cumsum(0)])
    within = total[n:] - total[:-n] if len(total) > n else total[-1:]
    return int(np.sort(within, 1)[:, -min(AREA, px.shape[1])].max())


def squares(path, *cut):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", *cut, "-i", str(path), "-map", "0:v:0", "-fps_mode", "passthrough",
                          "-vf", "scale=8:8:flags=area,format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, check=True).stdout   # a file that cannot be read must not count as one that does not flash
    return np.frombuffer(raw[:len(raw) // 192 * 192], np.uint8).reshape(-1, 64, 3)


def speed(path):
    a, b = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(path)],
                          capture_output=True, text=True).stdout.strip().strip(",").split("/")
    return int(a) / max(1, int(b)) or 30


def video(v, path):
    rate = max((v.get("rate") or {}).values(), default=0) or speed(path)
    mean = HERE / "composites" / v["coll"] / f"{v['slug']}.rgb"
    whole = most(np.fromfile(mean, np.uint8).reshape(-1, 1, 3), rate) if mean.exists() else 0
    long = v["duration"]
    parts = [("-ss", f"{long * k / 6:.2f}", "-t", "10") for k in range(6)] if long > 60 else [()]
    return f"{v['coll']}/{v['slug']}", rate, whole, max(most(squares(path, *p), rate) for p in parts)


def clips(name, paths):
    chosen = [paths[round(i * (len(paths) - 1) / 39)] for i in range(40)] if len(paths) > 40 else paths
    found = [(most(squares(p), r), r) for p in chosen if (r := speed(p))]
    return f"clips/{name}", max(r for _, r in found), "", max(n for n, _ in found)


def main():
    manifest = HERE / "web" / "manifest.json"
    known = {l.split("\t")[0]: l.split("\t") for l in KEPT.read_text().splitlines()[1:]} if KEPT.exists() else {}
    routes = addresses.load()
    where = {r["url"]: ROOT / r["path"] for r in routes}
    jobs = [(video, (v, where[v["src"]["original"].split("?")[0]])) for v in json.loads(manifest.read_text())["videos"] if f"{v['coll']}/{v['slug']}" not in known]
    series = {}   # the short clips, as the last build of the wiki listed them
    for r in routes:
        if r["url"].startswith("/wiki/clip/") and r["mime"].startswith("video/"):
            series.setdefault("/".join(r["url"].split("/")[3:-1]), []).append(ROOT / r["path"])
    jobs += [(clips, (k, p)) for k, p in series.items() if f"clips/{k}" not in known]
    with ThreadPoolExecutor(4) as pool:
        for key, rate, whole, part in pool.map(lambda j: j[0](*j[1]), jobs):
            known[key] = [key, f"{rate:g}", str(whole), str(part)]
            print(*known[key], flush=True)
    KEPT.write_text("video\tframes_a_second\tchanges_in_a_second_mean_color\tchanges_in_a_second_quarter_of_picture\n" + "".join("\t".join(r) + "\n" for r in known.values()))
    m = json.loads(manifest.read_text())   # again: measuring takes minutes the first time
    for v in m["videos"]:
        v.pop("flash", None)
        n = max(int(x or 0) for x in known[f"{v['coll']}/{v['slug']}"][2:4])
        if n > LIMIT:
            v["flash"] = n
    addresses.dump(manifest, m)
    print(sum("flash" in v for v in m["videos"]), "of", len(m["videos"]), "videos flash")


if __name__ == "__main__":
    main()
