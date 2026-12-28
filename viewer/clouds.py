#!/usr/bin/env python3
"""List everything the 3D viewer can show, and serve it.  Run after composites.py and before wiki/build.py (rebuild.sh does).

Three kinds of source, each a list of colors:
  - every video's composite (one color per frame), made by composites.py
  - series of one-color clips: the first channel's seasons, BRILL, and the Twitter series (one color per clip, in order; POINT has 44)
  - flat composites that exist only as pictures, from the community wiki

Frames of the same color land on the same dot, so nothing needs trimming: a .dots file lists each color once, with when it first
appears and how often. MOTH's first 10 videos are 10 million frames but 206,893 dots. Whole series are merged the same way.
A .dots file is N first frames (4 bytes), N times red, green, blue, and N times commonness (0-255, log scale), in order of appearance. A .model
file is a drawing made with tools/model.py. Both are stored as planes() writes them, which halves what is sent; cloud.js reads them.
Writes web/3d.json, the "clips" list in web/manifest.json, composites/clips/*.rgb, composites/dots/*.dots, and /3d... routes.
"""
import base64, csv, json, re, sys
from pathlib import Path
import numpy as np
import addresses

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DOCS = ROOT / "sources/community-wiki/docs"
TWITTER = {"EL": "EL", "RIA": "RIA", "LEE": "LEE", "CAB": "CAB", "MUL": "MUL", "April": "April 10 series", "NIL": "NIL", "POINT": "POINT"}
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}

# Lengths worth looking at in the 3D viewer's drawing order, in frames: each is measured on the wiki page of the video.
STRETCHES = {"one-offs/stem": [["One square", 6], ["A row of 16 squares", 96], ["One round of the shape", 294192]], "series/breadth-0": [["About one ring", 85]], "series/breadth-1": [["About one ring", 85]],
             "one-offs/cullet": [["One face", 6], ["A block of 16 faces", 96], ["One larger face", 384]]}


def to_rgb(c):   # analysis/blends/data holds the Twitter clips as Y, Cb, Cr (BT.601, limited range)
    y, u, v = ((np.asarray(c, float) - [16, 128, 128]) * 255 / [219, 224, 224]).T
    return np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], 1).clip(0, 255)


def planes(a):
    """Rows of whole numbers as bytes that compress well: each less the one above it, column by column, all the lowest bytes first, then the next."""
    a = np.asarray(a); n, wide = a.shape
    d = np.diff(a, axis=0, prepend=np.zeros((1, wide), a.dtype)).astype(a.dtype.newbyteorder("<"))   # wraps round, and so does the reader
    return np.ascontiguousarray(d.T).view(np.uint8).reshape(wide, n, a.itemsize).transpose(0, 2, 1).tobytes()


def packed(m, dst):
    """A drawing as one file: the length of a description, the description (JSON), then each part's places and colors. Points are put in
    order of place, which halves them again; those in the same place keep their order. A part with filled faces keeps its corners as they are, and adds the faces and their places in the list."""
    data, parts = b"", []
    for p in m["parts"]:
        lines, read = "lines" in p, lambda k, t: np.frombuffer(base64.b64decode(p[k]), t).reshape(-1, 3)
        at = read("lines" if lines else "points", "<u2"); order = slice(None)
        if not lines and "faces" not in p:
            code = np.zeros(len(at), np.uint64)
            for bit in range(16):
                for c in range(3):
                    code |= (at[:, c].astype(np.uint64) >> np.uint64(bit) & np.uint64(1)) << np.uint64(3 * bit + c)
            order = np.argsort(code, kind="stable")
        data += planes(at[order]) + (planes(read("tints", np.uint8)[order]) if p.get("tints") else b"")
        more = {}
        if "faces" in p:
            f = np.frombuffer(base64.b64decode(p["faces"]), "<u2").reshape(-1, 4); more = dict(faces=len(f))
            data += planes(f) + planes(np.frombuffer(base64.b64decode(p["number"]), "<u4")[:, None])
        parts.append({k: v for k, v in p.items() if k not in ("points", "lines", "tints", "faces", "number")} | dict(n=len(at), lines=lines, tinted=bool(p.get("tints"))) | more)
    head = json.dumps(m | dict(parts=parts), separators=(",", ":")).encode()
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(len(head).to_bytes(4, "little") + head + data)
    return dst


def dots(files, dst):
    """Merge frame-color files, in order, into one .dots file. Returns (dots, frames)."""
    stamp = dst.with_suffix(".from")   # what it was made from, so unchanged ones are skipped
    made = "planes " + json.dumps([[f.name, f.stat().st_size, f.stat().st_mtime_ns] for f in files])
    frames = sum(f.stat().st_size for f in files) // 3
    if dst.exists() and stamp.exists() and stamp.read_text() == made:
        return dst.stat().st_size // 8, frames
    keys, firsts, counts, start = [], [], [], 0
    for f in files:
        a = np.fromfile(f, np.uint8).reshape(-1, 3).astype(np.uint32)
        k, i, c = np.unique(a[:, 0] << 16 | a[:, 1] << 8 | a[:, 2], return_index=True, return_counts=True)
        keys.append(k); firsts.append(i + start); counts.append(c); start += len(a)
    k, first, back = np.unique(np.concatenate(keys), return_index=True, return_inverse=True)   # earlier files come first
    first = np.concatenate(firsts)[first]
    count = np.bincount(back, np.concatenate(counts))
    level = (np.log(count) * 255 / max(np.log(count.max()), 1e-9)).round()
    order = np.argsort(first)
    rgbn = np.stack([k >> 16, k >> 8 & 255, k & 255, level], 1)[order].astype(np.uint8)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(planes(first[order].astype("<u4")[:, None]) + planes(rgbn))
    stamp.write_text(made)
    return len(k), frames


def main():
    manifest = json.loads((HERE / "web/manifest.json").read_text())
    routes = addresses.load(without="/3d")
    items = []

    def serve(path, url, mime):
        return addresses.add(routes, path, url, mime)

    def dotted(item, files):
        assert item["key"] not in {i["key"] for i in items}, item["key"]
        d = HERE / "composites/dots" / f'{item["key"].replace("/", "-")}.dots'
        item["colours"], item["n"] = dots(files, d)
        item["dots"] = serve(d, f'/3d/dots/{d.name}', "application/octet-stream")
        items.append(item)

    raw = lambda v: HERE / "composites" / v["coll"] / f'{v["slug"]}.rgb'
    names = {"one-offs": None, "brother": "Stabilitory Newing", "belt": "Stabilitory Newing", "brine": "BRINE"}
    whole = {}
    for v in manifest["videos"]:
        if v["coll"] != "one-offs":
            whole.setdefault((v["coll"], names.get(v["coll"]) or v.get("group")), []).append(v)
    for (coll, group), vs in whole.items():
        have = [v for v in vs if v.get("pixels")]
        if len(vs) > 1 and have:
            title = f"{group}, " + (f"all {len(vs)} videos" if len(have) == len(vs) else f"{len(have)} of the {len(vs)} videos held")
            twice = sum("(other copy)" in v["title"] for v in vs)
            if twice and len(have) == len(vs):   # BROTHER 2 was uploaded twice, and both copies are kept
                title = f"{group}, all {len(vs) - twice} videos, one in two copies"
            if group == "Stabilitory Newing":
                title = f"⊕{coll.upper()}, " + title.split(", ")[1]
            key = f"newing-{coll}" if group == "Stabilitory Newing" else coll if coll != "series" else re.sub(r"[^a-z0-9]+", "-", group.lower()).strip("-")
            dotted(dict(key=f"all/{key}", title=title, group="Whole series", unit="frames", of=[f'{v["coll"]}/{v["slug"]}' for v in have]), [raw(v) for v in have])
    copies = json.loads((ROOT / "analysis/shape-tools/copies.json").read_text())   # shapes sent more than once, and how each copy is turned
    for v in manifest["videos"]:
        if v.get("pixels"):
            dotted(dict(key=f'{v["coll"]}/{v["slug"]}', title=v["title"], group=names.get(v["coll"]) or v.get("group") or "Videos",
                              src=v["pixels"]["src"], unit="frames", end=v["pictureEnd"], **({"copies": copies[k]} if (k := f'{v["coll"]}/{v["slug"]}') in copies else {}), **({"stretches": STRETCHES[k]} if k in STRETCHES else {})), [raw(v)])

    folder = HERE / "composites/clips"
    folder.mkdir(parents=True, exist_ok=True)

    def clips(key, title, group, colours):
        f = folder / f"{key}.rgb"
        f.write_bytes(np.asarray(colours).round().clip(0, 255).astype(np.uint8).tobytes())
        items.append(dict(key=f"clips/{key}", title=title, group=group, src=serve(f, f"/3d/clips/{key}.rgb", "application/octet-stream"), n=len(colours), unit="clips"))

    # The original series is 26 separate series: analysis/original-series/parts/ says which video is in which (season 7 is two), and in what order.
    where = {r["youtube_id"]: (r["part"], int(r["place"])) for r in csv.DictReader(open(ROOT / "analysis/original-series/parts/videos.tsv"), delimiter="\t")}
    parts = list(csv.DictReader(open(ROOT / "analysis/original-series/parts.tsv", encoding="utf-8"), delimiter="\t"))
    seasons, split = {}, {}
    for r in csv.DictReader(open(ROOT / "analysis/videos.csv", encoding="utf-8")):
        if r["r"]:
            c = [float(r[k]) for k in "rgb"]
            if r["series"] == "unnamed":
                part, place = where[r["youtube_id"]]
                seasons.setdefault(int(r["season"]), []).append((part, place, c))
                split.setdefault(part, []).append((place, c))
    first = "First channel, by clip"
    clips("original-series", "Original series, all 26 together", first, [c for s in sorted(seasons) for *_, c in sorted(seasons[s])])
    if (table := ROOT / "analysis/layout/tab.npz").exists():   # videos.csv has no colours for BRILL; season 99 here is BRILL
        z = np.load(table, allow_pickle=True)
        brill = z["season"] == 99
        clips("brill", "BRILL, all", first, z["rgb"][brill][np.argsort(z["num"][brill])])
    else:
        print("Not here, so not in the 3D viewer: BRILL, all. analysis/layout/make_tab.py makes its colors from the clips of the first channel")
    for s in sorted(seasons):
        clips(f"season-{s}", f"Original series, season {s}", first, [c for *_, c in sorted(seasons[s])])
        for p in (f"{s}a", f"{s}b"):
            if p in split:
                clips(f"season-{p}", f"Original series, season {p}", first, [c for _, c in sorted(split[p])])
    for k, title in TWITTER.items():
        if k == "POINT":   # 44 colours in every clip: all 255,376 known ones, in order, from the community's picture (analysis/point-page/read_clips.txt compares it with the saved clips)
            from PIL import Image
            pic = np.asarray(Image.open(ROOT / "checks/point/POINT_composite.full.png").convert("RGBA")).reshape(-1, 4)[:5819 * 44]
            f = folder / "point.rgb"; new = pic[pic[:, 3] > 0, :3].tobytes()
            if not f.exists() or f.read_bytes() != new:
                f.write_bytes(new)
            dotted(dict(key="clips/point", title="POINT, 44 colors a clip", group="Twitter, by clip", src=serve(f, "/3d/clips/point.rgb", "application/octet-stream"), unit="colors"), [f])
            continue
        z = np.load(ROOT / f"analysis/blends/data/clips-{k}.npz")
        number = [int(re.search(r"\d+", str(s))[0]) for s in z["stem"]]
        clips("april-10" if k == "April" else k.lower(), title, "Twitter, by clip", to_rgb(z["whole"][np.argsort(number)]))

    # STEM is one shape sent about 3.4 times, turned each time. This is one round, with the turns undone and the rounds averaged, blown up 6 times.
    clips("stem-one-round", "STEM, one round, cleaned by this project", "Second channel, cleaned up", np.fromfile(ROOT / "analysis/stem-size/stem-one-round.rgb", np.uint8).reshape(-1, 3))

    # The same files for the composite maker, one entry for each separate series, with the width it is best drawn at.
    listed = {i["key"]: i for i in items}
    manifest["clips"] = [dict(key=k, title=i["title"], pixels=dict(src=i["src"], frames=i["n"], widths=[int(p["width"])] if p["width"] else []), sure=p["width_is"])
                         for p in parts if (k := f'clips/season-{p["part"]}') in listed for i in [listed[k]]]
    addresses.dump(HERE / "web/manifest.json", manifest)

    # The community's flat composites, as listed for the gallery page.
    for page, kind, who, name in re.findall(r"^([\w-]+):$|^  - \"(\w+) \| (\w+) \| ([^|]+?) \| ", (ROOT / "wiki/gallery.yaml").read_text(encoding="utf-8"), re.M):
        if page:
            title = page.upper().replace("-", " ")
            continue
        f = DOCS / name
        if who == "community" and kind in ("flat", "bars") and f.exists() and f.suffix.lower() in MIME and not re.search(r"scope|text|annot|recursive|decompose", name, re.I):
            slug = re.sub(r"[^a-z0-9]+", "-", name.rsplit(".", 1)[0].lower()).strip("-")
            items.append(dict(key=f"picture/{slug}", title=f"{title}, flat", group="Community pictures", src=serve(f, f"/3d/picture/{slug}{f.suffix.lower()}", MIME[f.suffix.lower()]), picture=True))

    # Stabilitory Newing's hidden pictures, in the colours analysis/sn-bars recovered. Most green and blue values are estimates.
    for n in ("rate", "belt", "brother"):
        for kind, words in (("filled", "with estimates by this project"), ("3d-known-only", "certain colors only")):
            f = ROOT / f"analysis/sn-bars/pictures/{n}-{'colour-' if kind == 'filled' else ''}{kind}.png"
            if f.exists():
                items.append(dict(key=f"hidden/{n}-{'filled' if kind == 'filled' else 'known'}", title=f"⊕{n.upper()}'s hidden picture, {words}", group="Stabilitory Newing", src=serve(f, f"/3d/hidden/{f.name}", "image/png"), picture=True))

    # Models: any other 3D drawing, saved with tools/model.py.
    for f in sorted((ROOT / "analysis").glob("**/*.model.json")):
        m, name = json.loads(f.read_text()), f.name.removesuffix(".model.json")
        if name == "dual-parts": continue    # replaced by dual-pieces; the file stays because older scripts read it
        assert f"models/{name}" not in {i["key"] for i in items}, name
        items.append(dict(key=f"models/{name}", title=m["title"], group="Shapes and drawings", model=serve(packed(m, HERE / "composites/models" / f"{name}.model"), f"/3d/models/{name}.model", "application/octet-stream"), parts=[[p["name"], not p.get("hidden")] for p in m["parts"]], **({"front": "blue 0"} if name.startswith("dual-") else {}), **({"faces": k, "sent": m.get("sent")} if (k := sum(len(p.get("faces", "")) * 3 // 32 for p in m["parts"])) else {}), n=sum(len(p.get("points", "")) // 8 for p in m["parts"]), unit="points"))

    (HERE / "web/3d.json").write_text(json.dumps(items, ensure_ascii=False, indent=0))
    for name, url, mime in [("3d.html", "/3d", "text/html; charset=utf-8"), ("3d.js", "/3d.js", "text/javascript; charset=utf-8"),
                            ("cloud.js", "/3d/cloud.js", "text/javascript; charset=utf-8"), ("shared.js", "/3d/shared.js", "text/javascript; charset=utf-8"), ("shared.css", "/3d/shared.css", "text/css; charset=utf-8"),
                            ("3d.json", "/3d.json", "application/json"), ("descriptions.json", "/3d/descriptions.json", "application/json")]:
        if name != "descriptions.json" or (HERE / "web" / name).exists():   # made by descriptions.py, which runs after this
            serve(HERE / "web" / name, url, mime)
    addresses.save(routes)
    print(len(items), "3D sources")


if __name__ == "__main__":
    sys.exit(main())
