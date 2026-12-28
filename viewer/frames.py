#!/usr/bin/env python3
"""When each frame of each video is shown, for the player's frame buttons. Run after composites.py (rebuild.sh does).

Adds "rate" to the entries of web/manifest.json: {"webm": 30, "mp4": 30} means that in that copy frame n (counted from 0, as
in the composites) is shown at n/30 seconds, to within 5 ms (WebM rounds times to 1 ms, and half a frame is 16). A copy whose frames are not evenly
spaced, or that has another number of frames than the original, is left out, and the player then says that its numbers are
approximate. Nothing is decoded: times are read from the files' own packets, and hidden VP8 frames, which are never shown,
are skipped. Results are kept in composites/rates.json by content tag.

    frames.py          update the manifest
    frames.py --list   also name the copies that are left out, and why
"""
import json, mmap, subprocess, sys
from pathlib import Path
import addresses

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
KEPT = HERE / "composites" / "rates.json"
INSIDE = {0x18538067, 0x1F43B675, 0xA0, 0x1654AE6B, 0xAE}   # segment, cluster, block group, tracks, track: look inside these


def webm_times(path):
    """Times in ms of the frames that are shown, in order."""
    out, clock, track, video, codec = [], 0, 0, None, ""
    with open(path, "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as d:
        def number(p, keep):
            n = 9 - d[p].bit_length()
            v = int.from_bytes(d[p:p + n]) - (0 if keep else 1 << 7 * n)
            return v, p + n, v == (1 << 7 * n) - 1
        p = 0
        while p < len(d):
            name, p, _ = number(p, True)
            size, p, unknown = number(p, False)
            if name in INSIDE:
                continue
            assert not unknown, path
            if name == 0x2AD7B1:
                assert int.from_bytes(d[p:p + size]) == 1_000_000, f"clock of {path}"
            elif name == 0xD7: track = int.from_bytes(d[p:p + size])
            elif name == 0x83 and d[p] == 1: video = track   # track type, which follows its number
            elif name == 0x86 and d[p:p + 2] == b"V_": codec = d[p:p + size].rstrip(b"\0").decode()
            elif name == 0xE7: clock = int.from_bytes(d[p:p + size])
            elif name in (0xA3, 0xA1):
                which, q, _ = number(p, False)
                if which == video:
                    # The fifth bit of a VP8 packet is "show this". A VP9 packet always holds one shown frame, whatever is packed with it.
                    if codec != "V_VP8" or q + 3 >= p + size or d[q + 3] >> 4 & 1:
                        out.append(clock + int.from_bytes(d[q:q + 2], signed=True))
            p += size
    return sorted(out)


def mp4_times(path):
    text = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time", "-of", "csv=p=0", path],
                          check=True, capture_output=True, text=True).stdout
    return sorted(float(t.strip(",")) * 1000 for t in text.split() if t[0] != "N")


def rate(times, frames):
    """Frames a second if frame n is at n/rate, else the reason why not."""
    if len(times) != frames:
        return f"{len(times)} frames, and the original has {frames}"
    if frames < 2:
        return "one frame"
    r = round((frames - 1) / times[-1] * 1000, 2)
    r = min((r, round(r)), key=lambda r: max(abs(t - n * 1000 / r) for n, t in enumerate(times)))
    off = [abs(t - n * 1000 / r) for n, t in enumerate(times)]
    return r if max(off) <= 5 else f"uneven: {sum(o > 5 for o in off)} of {frames} frames are not where {r} a second puts them, by up to {max(off):.0f} ms"


def main():
    where = {r["url"]: (r["path"], r["tag"]) for r in addresses.load() if r["url"].startswith("/v/")}
    source = HERE / "web" / "manifest.json"
    kept, new, rates = json.loads(KEPT.read_text()) if KEPT.exists() else {}, {}, {}
    for v in json.loads(source.read_text())["videos"]:
        for kind in ("webm", "mp4"):
            if kind not in v["src"] or "pixels" not in v:
                continue
            path, tag = where[v["src"][kind].split("?")[0]]
            key = f"{tag} {v['pixels']['frames']}"
            new[key] = found = kept.get(key) or rate((webm_times if kind == "webm" else mp4_times)(ROOT / path), v["pixels"]["frames"])
            if not isinstance(found, str):
                rates.setdefault((v["coll"], v["slug"]), {})[kind] = found
            elif "--list" in sys.argv:
                print(v["coll"], v["slug"], kind, found)
    KEPT.write_text(json.dumps(new, indent=1))
    manifest = json.loads(source.read_text())   # again: measuring takes minutes the first time, and another build may have run
    for v in manifest["videos"]:
        v.pop("rate", None)
        if found := rates.get((v["coll"], v["slug"])):
            v["rate"] = found
    addresses.dump(source, manifest)
    print(f"{sum(map(len, rates.values()))} copies have evenly spaced frames")


if __name__ == "__main__":
    main()
