#!/usr/bin/env python3
"""Index the videos: writes web/manifest.json (for the page), routes.json (for
the server), web/sprite.webp, and browser-friendly copies under mp4/.
Works with the videos that are here, and names those that are not.

Original files are only ever read. Soundtracks are compared by an MD5 of the
undecoded audio stream, so "same sound" means bit-for-bit identical.
"""
import re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import addresses, public
from addresses import dump

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
COLS = 10
MAX_FALLBACK = 3600  # seconds; longer WebMs get no H.264 copy (they'd take gigabytes)

FIRST, SECOND = "First channel", "Second channel"
# title, slug, channel, files in order of preference. Channel order follows the wiki.
ONE_OFFS = [
    ("OR 101", "or-101", FIRST, ["OR_101-9bnyGDKP5Mw.mp4"]),
    ("OR 1601", "or-1601", FIRST, ["OR_1601-oI5AIAg-X2E.mp4"]),
    ("OR 10001", "or-10001", FIRST, ["OR_10001-grAWkOoRwLI.mp4"]),
    ("OR 110001", "or-110001", FIRST, ["OR_110001-Y-v7iJWWJlg.mp4"]),
    ("LOCK", "lock", FIRST, ["♐LOCK-P5VLrA8M-Y8.mkv"]),
    ("DELOCK", "delock", FIRST, ["♐DELOCK-NtbGMcq_dbo.mp4"]),
    ("♐ (nameless)", "nameless", FIRST, ["♐-vYet7yM9Nc4.mp4"]),
    ("PER", "per", FIRST, ["♐PER-Wb0rAQYhVSY.mp4"]),
    ("BRILL B", "brill-b", FIRST, ["♐BRILL B-mfcsGt2BZs8.mp4"]),
    ("QUOT", "quot", FIRST, ["♐QUOT-jR8VMGN4L60.mkv"]),
    ("RELOCK", "relock", SECOND, ["RELOCK-9pV9mwnaeVA.webm"]),
    ("BRILL 49999 (short)", "brill-49999-short", SECOND, ["BRILL 49999-T52oX_Onz2A.webm"]),
    ("BRILL 49999 (long)", "brill-49999-long", SECOND, ["♐BRILL 49999-D9X9r2QYFlc.webm"]),
    ("N* BRILL", "n-brill", SECOND, ["♐N_ BRILL-gqPFPw7g_QE.webm"]),
    ("REDLOC", "redloc", SECOND, ["REDLOC-xYmtkMeqjxk.webm"]),
    ("ZUFCHO", "zufcho", SECOND, ["ZUFCHO-VVUJIxHRHUU.webm"]),
    ("LONE", "lone", SECOND, ["LONE-k_HC_6gdnxk.webm"]),
    ("WINGSET", "wingset", SECOND, ["WINGSET-AFsdkATR-Jk.webm"]),
    ("RETIO", "retio", SECOND, ["RETIO-80pIrtSdFsU.webm"]),
    ("LIMIT", "limit", SECOND, ["LIMIT-lWOQ1qEzM0c.webm"]),
    ("LIMIT (short copy)", "limit-short", SECOND, ["LIMIT-lWOQ1qEzM0c.mp4"]),
    ("SQEN", "sqen", SECOND, ["SQEN.mp4"]),
    ("RESQEN", "resqen", SECOND, ["RESQEN-GG5xjCIIaEE.webm"]),
    ("CREM", "crem", SECOND, ["CREM-XCDr5WjuMbw.webm"]),
    ("LOVE", "love", SECOND, ["LOVE-y7FTAXLzWzg.webm"]),
    ("JALVINSACH", "jalvinsach", SECOND, ["JALVINSACH-H1YIGZS9Ozs.webm"]),
    ("MAX TEND", "max-tend", SECOND, ["♐MAX_TEND MALFORM-rc__oa08k4Q.webm"]),
    ("RECOVER", "recover", SECOND, ["♐RECOVER-On5s_K6u104.webm"]),
    ("HARVEST", "harvest", SECOND, ["♐HARVEST-Zi0Xvn2AeFc.webm"]),
    ("RAPID", "rapid", SECOND, ["♐RAPID-kvNPLt9dp_8.webm"]),
    ("CRIMP", "crimp", SECOND, ["♐CRIMP-Oh5MZWl2S8o.webm"]),
    ("FOLD", "fold", SECOND, ["♐FOLD-C2a46R3xjVQ.webm"]),
    ("STEM", "stem", SECOND, ["♐STEM-rlb7_ofpoSY.webm"]),
    ("UPRIGHT", "upright", SECOND, ["♐UPRIGHT-9Uscgl8hMqI.webm"]),
    ("DIAGONAL", "diagonal", SECOND, ["♐DIAGONAL-9m3XuGbURi4.webm"]),
    ("GOLDEN", "golden", SECOND, ["♐GOLDEN-c2kTtzjAtf8.webm"]),
    ("HULL", "hull", SECOND, ["♐HULL-td2T8X1V8P4.webm"]),
    ("LANYARD", "lanyard", SECOND, ["♐LANYARD.mp4", "♐LANYARD-s-H9-8YWU9c.mp4"]),
    ("BRING", "bring", SECOND, ["♐BRING-XmpxptOVfi4.webm", "♐BRING-XmpxptOVfi4.mp4"]),
    ("HOLDOUT", "holdout", SECOND, ["HOLDOUT.webm"]),
    ("BERING", "bering", "Community tribute", ["♐BERING-8MaRI8iq-iA.webm"]),
    ("RESET STRANGE YD", "reset-strange-yd", SECOND, ["RESET_STRANGE_YD-234123114.mp4"]),
    ("RATE", "rate", "Stabilitory Newing", ["RATE.webm"]),
    ("574016", "574016", "Twitter", ["♐574016.mp4"]),
    ("DDR DONE", "ddr-done", "Twitter, after the reset (disputed)", ["♐DDR_DONE.mp4"]),
    ("REVI", "revi", "Twitter, after the reset (disputed)", ["♐REVI.mp4"]),
    ("PORT", "port", "Third channel (disputed)", ["♐PORT.mp4"]),
    ("RUN", "run", "Third channel (disputed)", ["♐RUN.mp4"]),
    ("NODE", "node", "Third channel (disputed)", ["♐NODE.mp4"]),
    ("COEF", "coef", "Third channel (disputed)", ["♐COEF.mp4"]),
    ("NEO", "neo", "Third channel (disputed)", ["♐NEO.mp4"]),
    # From the channel itself. The archive.org copy (♐AZO 0 -drXzHKp0xVg.mp4) runs at 29.97 frames a second and loses 131 letters of its text.
    # tools/get_videos.py cannot fetch the channel's own file, so the copy is used where that is absent.
    ("AZO 0", "azo-0", "Third channel (disputed)", ["AZO 0 - gZ5qUx1h9m8.mp4", "♐AZO 0 -drXzHKp0xVg.mp4"]),
    ("AZO 1", "azo-1", "Third channel (disputed)", ["♐AZO 1 -KE9J1KpUEM.mp4"]),
    ("AZO 2", "azo-2", "Third channel (disputed)", ["♐AZO 2 -bHUAUa2mbLA.mp4"]),
    ("AZO 3", "azo-3", "Third channel (disputed)", ["♐AZO 3 -TTaNJGkTGxQ.mp4"]),
    ("AZO 4", "azo-4", "Third channel (disputed)", ["♐AZO 4 -CHBKIHVsVoU.mp4"]),
    ("DIFF", "diff", "Third channel (disputed)", ["♐DIFF.webm"]),
    ("CFO", "cfo", "Third channel (disputed)", ["♐CFO.mp4"]),
    ("GEN", "gen", "Third channel (disputed)", ["♐GEN.mp4"]),
    ("ROOT", "root", "Third channel (disputed)", ["♐ROOT.webm"]),
    ("FORM 0", "form-0", "Third channel (disputed)", ["♐FORM 0.mp4"]),
    ("FORM 1", "form-1", "Third channel (disputed)", ["♐FORM 1.mp4"]),
    ("FORM 2", "form-2", "Third channel (disputed)", ["♐FORM 2.mp4"]),
    ("LOYAL", "loyal", "“OT” channel", ["LOYAL.webm"]),
    ("CULLET", "cullet", "“OT” channel", ["♐♐CULLET.mp4"]),
]

# Second-channel series from archive.org, shown together in one tab, in the order they were posted.
SECOND_CHANNEL = ROOT / "archive-org/unfavorablesemicircle_201912/youtube2"
COMMUNITY_ARCHIVE = ROOT / "archive-org/unfavorable-semicircle-archive/extracted"
SERIES = ["FEND", "FOND", "Numbered", "BROTHER", "SLIM", "LOCUS", "CLEAN", "BREADTH", "MOTH", "DUAL", "BROAD"]


def run(*args):
    return subprocess.run([str(a) for a in args], check=True, capture_output=True, text=True).stdout


def ffmpeg(*args):
    return run("ffmpeg", "-nostdin", "-v", "error", *args)


def probe(path, entries, *extra):
    return run("ffprobe", "-v", "error", *extra, "-show_entries", entries, "-of", "csv=p=0", path)


def faststart(path):
    """True if the MP4's index precedes its media data."""
    with open(path, "rb") as f:
        while len(head := f.read(8)) == 8:
            if head[4:] in (b"moov", b"mdat"):
                return head[4:] == b"moov"
            f.seek(int.from_bytes(head[:4]) - 8, 1)
    return False


def make_mp4(src, out, *codec):
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        part = out.with_suffix(".part")
        ffmpeg("-y", "-i", src, *codec, "-movflags", "+faststart", "-f", "mp4", part)
        part.replace(out)
    return out


def held(folder):
    """The files of a folder; none if its videos have not been downloaded."""
    return list(folder.iterdir()) if folder.is_dir() else []


def numbered(folder, pattern, coll, name):
    for f in held(ROOT / folder):
        if m := re.fullmatch(pattern, f.name):
            yield dict(coll=coll, slug=m[1], label=m[1], title=f"{name} {m[1]}", files=[f])


def second_channel():
    found = {}
    for f in sorted(held(SECOND_CHANNEL), key=lambda f: f.suffix != ".webm"):
        if m := re.fullmatch(r"(?:♐?(\w+) (\d{1,2})|(\d{6}))-(.{11})\.(?:webm|mp4)", f.name):
            found.setdefault((SERIES.index(m[1] or "Numbered"), int(m[2] or m[3]), m[4]), []).append(f)
    seen = set()
    for (s, n, _), files in sorted(found.items()):
        name = SERIES[s]
        copy = "b" if (s, n) in seen else ""   # BROTHER 2 was uploaded twice
        seen.add((s, n))
        yield dict(coll="series", slug=f"{name.lower()}-{n}{copy}", label=f"{n}{copy}", group=name, files=files,
                   title=f"♐ {n}" if name == "Numbered" else f"♐ {name} {n}{' (other copy)' if copy else ''}")


def catalog():
    by_n = lambda x: int(x["slug"])
    yield from sorted(numbered("stabilitory-newing-BROTHER", r"⊕ BROTHER (\d+)-.{11}\.webm", "brother", "⊕ BROTHER"), key=by_n)
    yield from sorted(numbered("stabilitory-newing-BELT", r"⊕BELT (\d+)\.mp4", "belt", "⊕ BELT"), key=by_n)
    yield from sorted(numbered("brine", r"BRINE (\d+)-.{11}\.webm", "brine", "♐ BRINE"), key=by_n)
    yield from second_channel()
    found = {f.name: f for f in [*COMMUNITY_ARCHIVE.rglob("*.*"), *held(SECOND_CHANNEL), *(ROOT / "one-offs").glob("*/*"), *(ROOT / "sources/web-finds/third-channel-live").glob("*.mp4")]}
    for title, slug, group, files in ONE_OFFS:
        if here := [found[n] for n in files if n in found]:
            yield dict(coll="one-offs", slug=slug, label=title, title=title, group=group, files=here)


def absent(items):
    """The names of the single videos and the series of which nothing is here."""
    have = {x["slug"] if x["coll"] == "one-offs" else x["group"] if x["coll"] == "series" else x["coll"] for x in items}
    return [title for title, slug, *_ in ONE_OFFS if slug not in have] + [f"♐ {s}" for s in SERIES if s not in have] \
        + [name for coll, name in (("brine", "♐ BRINE"), ("brother", "⊕ BROTHER"), ("belt", "⊕ BELT")) if coll not in have]


def shot(src, at, png):
    """The frame at this second as a thumbnail, in a list; an empty list if there is none."""
    ffmpeg("-y", "-ss", at, "-i", src, "-frames:v", 1, "-vf", "scale=50:50:flags=neighbor,format=rgb24", png)
    return [png] if png.exists() else []


def brightest(png):
    """The brightest point of a picture, 0 to 255."""
    from PIL import Image
    with Image.open(png) as im:
        return im.convert("L").getextrema()[1]


# A thumbnail without a point as bright as this looks black. In its place comes the one with the brightest point among the frames in the
# middle of 40 equal parts of the video, the first of them if several are equal. HOLDOUT and RESET STRANGE YD are black throughout and stay so.
DARK = 15


def lighter(src, picture, name):
    return [f for k in range(40) for f in shot(src, picture * (k + .5) / 40, name.with_name(f"{name.name}-{k}.png"))]


def process(job):
    i, x, tmp = job
    src = x["files"][0]
    duration = float(probe(src, "format=duration"))
    pts = probe(src, "packet=pts_time", "-select_streams", "v").replace(",", "").split()
    picture = max(float(t) for t in pts if t != "N/A")
    if probe(src, "stream=index", "-select_streams", "a").strip():
        audio = ffmpeg("-i", src, "-map", "0:a", "-c", "copy", "-f", "md5", "-").strip()[4:]
    else:
        audio = f"none {x['slug']}"   # MOTH 20 has no soundtrack

    out = HERE / "mp4" / x["coll"] / f"{x['slug']}.mp4"
    aac = ("-c:a", "aac", "-b:a", "256k" if src.suffix == ".mkv" else "128k")
    webm, mp4 = None, None
    if src.suffix == ".webm":
        webm = src
        given = next((f for f in x["files"] if f.suffix == ".mp4"), None)
        if given:
            mp4 = make_mp4(given, out, "-c", "copy")
        elif duration <= MAX_FALLBACK:
            mp4 = make_mp4(src, out, "-c:v", "libx264", "-preset", "slow", "-crf", 12,
                           "-pix_fmt", "yuv420p", "-g", 60, *aac, "-threads", 2)
    elif src.suffix == ".mkv":
        mp4 = make_mp4(src, out, "-c:v", "copy", *aac)
    else:
        mp4 = src if faststart(src) else make_mp4(src, out, "-c", "copy")

    # Thumbnail: the most detailed of a few frames, so one-offs aren't just black.
    shots = []
    for k, part in enumerate([.17] if x["coll"] != "one-offs" else [.1, .3, .5, .7, .9]):
        shots += shot(src, picture * part, Path(tmp, f"{i}-{k}.png"))
    best = max(shots, key=lambda p: p.stat().st_size)
    if brightest(best) < DARK:
        best = max([best, *lighter(src, picture, Path(tmp, f"{i}-light"))], key=brightest)
    best.rename(Path(tmp, f"{i:04d}.png"))

    base = f"/v/{x['coll']}/{x['slug']}"
    routes, src_urls = [], {}
    def add(kind, path, url, mime):
        src_urls[kind] = addresses.add(routes, path, url, mime)
    if webm: add("webm", webm, base + ".webm", "video/webm")
    if mp4: add("mp4", mp4, base + ".mp4", "video/mp4")
    if src in (webm, mp4):
        src_urls["original"] = src_urls["webm" if webm else "mp4"]
    else:
        add("original", src, f"{base}-original{src.suffix}", "video/x-matroska" if src.suffix == ".mkv" else "video/mp4")
    page = {k: x[k] for k in ("coll", "slug", "label", "title", "group") if k in x}
    page |= dict(thumb=i, duration=round(duration, 2), pictureEnd=round(picture, 2), size=src.stat().st_size,
                 audio=audio[:12], file=src.name, src=src_urls)
    return page, routes


def sheets(videos, routes):
    """One sheet of thumbnails for each tab of the player, cut from the sheet of them all, pixel for pixel: {tab: its address, first thumbnail and rows}."""
    from PIL import Image
    whole, out = Image.open(HERE / "web/sprite.webp").convert("RGB"), {}
    size = whole.width // COLS
    for coll in dict.fromkeys(v["coll"] for v in videos):
        thumbs = [v["thumb"] for v in videos if v["coll"] == coll]
        assert thumbs == list(range(thumbs[0], thumbs[0] + len(thumbs))), coll
        rows = -(-len(thumbs) // COLS)
        sheet = Image.new("RGB", (whole.width, rows * size))
        for i, t in enumerate(thumbs):
            x, y = t % COLS * size, t // COLS * size
            sheet.paste(whole.crop((x, y, x + size, y + size)), (i % COLS * size, i // COLS * size))
        f = HERE / "web" / f"sprite-{coll}.webp"
        sheet.save(f, lossless=True, quality=100, method=6)
        out[coll] = dict(src=addresses.add(routes, f, f"/{f.name}", "image/webp"), first=thumbs[0], rows=rows)
    return out


def main():
    items = list(catalog())
    if not items:
        raise SystemExit("None of the videos that the player shows is here. tools/get_videos.py downloads them, for example with --series lock.")
    if names := absent(items):
        print("Not here, so not in the player:", ", ".join(names))
    with tempfile.TemporaryDirectory() as tmp:
        with ThreadPoolExecutor(2) as pool:   # this machine has other work to do
            done = list(pool.map(process, [(i, x, tmp) for i, x in enumerate(items)]))
        rows = -(-len(items) // COLS)
        sprite = HERE / "web" / "sprite.webp"
        ffmpeg("-y", "-framerate", 1, "-i", f"{tmp}/%04d.png", "-vf", f"tile={COLS}x{rows}",
               "-frames:v", 1, "-c:v", "libwebp", "-lossless", 1, sprite)
    routes = [r for _, rs in done for r in rs]
    manifest = dict(cols=COLS, rows=rows, sprite=addresses.add(routes, sprite, "/sprite.webp", "image/webp"), videos=[p for p, _ in done])
    manifest["sheets"] = sheets(manifest["videos"], routes)
    public.add(manifest["videos"], routes)
    addresses.save(routes)
    dump(HERE / "web" / "manifest.json", manifest)
    print(len(items), "videos,", len(routes), "routes")


if __name__ == "__main__":
    main()
