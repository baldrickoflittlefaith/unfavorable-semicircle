"""python3 groups.py: groups.tsv = video, copy in use or not, path as written in held.tsv / packed.tsv, for every video with more than one copy.
Grouped by the name in the title; copies whose names say nothing are added by hand (EXTRA). Files made by this project (viewer/mp4) are left out. Content is confirmed later by sound.py and picture.py."""
import csv, json, re
from pathlib import Path
H = Path(__file__).resolve().parent; P = H.parents[1]
used = {r["path"] for r in json.load(open(P / "viewer/routes.json"))}
EXTRA = {"sources/web-finds/youtube-reuploads/UY7M225eQ8A.mp4": "REVI", "sources/web-finds/youtube-reuploads/rBz9bUTsRMM.mp4": "DDR DONE", "sources/web-finds/youtube-reuploads/U4GtoIUQeYo.mp4": "LOVE",
 "archive-org/youtube-VnKjjBgF3Vc/VnKjjBgF3Vc.mp4": "DELOCK", "sources/web-finds/tomasf.se/20211129190534_videos_DELOCK.mp4": "DELOCK", "sources/web-finds/tomasf.se/20250821142802_videos_SQEN.mp4": "SQEN",
 "sources/web-finds/tomasf.se/20250820222836_BRINE0.wav": "BRINE 0", "sources/community-wiki/docs/COEF.flac": "COEF", "sources/web-finds/youtube-reuploads/AxUNUKdJ1eI.mkv": None,
 "one-offs/second-channel/RESET_STRANGE_YD-234123114.mp4": "RESET STRANGE YD", "sources/web-finds/third-channel-live/AZO 0 - gZ5qUx1h9m8.mp4": "AZO 0"}
def key(f):
    if f in EXTRA: return EXTRA[f]
    s = re.sub(r"\.\w+$", "", f.split("/")[-1]); s = re.sub(r"\s?-[\w-]{11}$", "", s); s = re.sub(r"[♐⊕]", "", s).replace("_", " ").strip().replace(" sep 24", "")
    return ("SN " if "newing" in f.lower() and s.startswith("BROTHER") else "") + s
g = {}
for t in ("held.tsv", "packed.tsv"):
    for r in csv.DictReader(open(H / t, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        f = r["file"]
        if f.startswith("viewer/") or (f.startswith("sources/community-wiki") and f not in EXTRA): continue
        k = key(f)
        if k: g.setdefault(k, []).append((f, r))
# BRILL 49999 is two videos: one of 5 seconds and one of 22 minutes; BRILL 500xx is compared with the short clips
for f, r in g.pop("BRILL 49999"): g.setdefault("BRILL 49999 " + ("short" if float(r["v_seconds"]) < 60 else "long"), []).append((f, r))
with open(H / "groups.tsv", "w", encoding="utf-8") as o:
    print("video\tin_use\tfile\tv_codec\tframes\tv_seconds\ta_codec\trate\tchannels\ta_kbit\ta_seconds\tbytes", file=o); n = 0
    for k, v in sorted(g.items()):
        if len(v) < 2: continue
        n += 1
        if not any(f in used for f, r in v): print("NONE IN USE", k)
        for f, r in sorted(v, key=lambda x: x[0] not in used): print(k, "used" if f in used else "", f, r["v_codec"], r["frames"], r["v_seconds"], r["a_codec"], r["rate"], r["channels"], r["a_kbit"], r["a_seconds"], r["bytes"], sep="\t", file=o)
print(n, "videos with more than one copy;", sum(len(v) < 2 for v in g.values()), "with one")
