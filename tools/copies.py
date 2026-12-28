#!/usr/bin/env python3
"""Lists every copy held of a video, and says where each comes from. Use it before a test counts two files as two copies.

  python3 -B tools/copies.py "CLEAN 0" [WINGSET "BROTHER 3" "⊕BROTHER 3" ...]

Two files are independent only if they were compressed separately from the uploaded video. The files in viewer/mp4/ are not: viewer/build.py
makes them for the player from the other files here, and they repeat all errors of those. They are marked MADE HERE or REPACKED.

Origins: "YouTube WebM" and "YouTube MP4" (also a file whose streams were joined or repacked by a download program), "Twitter", "other".
MADE HERE = compressed again by viewer/build.py. REPACKED = the same streams in a new file; checked by a checksum of the undecoded streams.
The large archive is not unpacked: its files are read from analysis/better-copies/packed.tsv, which ffprobe made on December 23, 2026.
Only names of common programs are printed as encoder, and no other note that stands in a file. Needs ffmpeg."""
import csv, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ["archive-org/unfavorablesemicircle_201912/youtube2", "archive-org/unfavorable-semicircle-archive/extracted",
           "archive-org/unfavorable-semicircle-archive/extracted-brine-mp4", "one-offs", "brine", "stabilitory-newing-BROTHER",
           "stabilitory-newing-BELT", "sources/web-finds/third-channel-live", "viewer/mp4"]
PACKED = ROOT / "analysis/better-copies/packed.tsv"
ALIAS = {"max tend": "max tend malform"}     # the viewer's short names
KNOWN = re.compile(r"Lav[fc][\d.]+(?: \w+)?|Google|L-SMASH")


def name(path):
    """A title without signs, id and case: '♐CLEAN 0-RqJooF8SNL8.webm' -> 'clean 0'; Stabilitory Newing keeps its sign."""
    p = Path(path)
    if "viewer/mp4/" in str(path):
        s = p.stem.replace("-", " ")
        if p.parent.name == "brine": s = "brine " + s
        if p.parent.name in ("brother", "belt"): s = f"⊕{p.parent.name} {s}"
        s = s.removeprefix("numbered ")
    else:
        s = re.sub(r"(?<=.)\s?-\s?[\w-]{9,11}$", "", p.stem)
        if "tabilitory" in str(path) and "⊕" not in s: s = "⊕" + s
    s = re.sub(r"[♐_\s]+", " ", s).strip().lower()
    s = re.sub(r"⊕\s*", "⊕", s)
    return ALIAS.get(s, s)


def fits(path, want):
    """The same title, or the title with words behind it ('BRILL 49999' also finds 'brill 49999 long'), but no other number of a series."""
    n = name(path)
    return n == want or n.startswith(want + " ") and not n[len(want) + 1:].isdigit()


def probe(path):
    def ask(what, *more):
        out = subprocess.run(["ffprobe", "-v", "error", *more, "-show_entries", what, "-of", "default=nw=1", path], capture_output=True, text=True).stdout
        return dict(line.split("=", 1) for line in out.splitlines() if "=" in line)
    v = ask("stream=codec_name:stream_tags=encoder", "-select_streams", "v:0")
    a = ask("stream=codec_name,bit_rate,channels:stream_tags=encoder", "-select_streams", "a:0")
    f = ask("format=duration:format_tags=encoder")
    rate = a.get("bit_rate", "")
    if a and not rate.isdigit():     # WebM and MKV do not state it: count the packets
        out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "packet=size", "-of", "csv=p=0", path], capture_output=True, text=True).stdout
        size = sum(int(x.strip(",")) for x in out.split() if x.strip(",").isdigit())
        rate = str(int(size * 8 / float(f["duration"]))) if f.get("duration", "N/A") != "N/A" else ""
    return dict(video=v.get("codec_name", "none"), audio=a.get("codec_name", "none"), channels=a.get("channels", "0"),
                kbit=str(round(int(rate) / 1000)) if rate.isdigit() else "?", encoder=v.get("TAG:encoder", "") or f.get("TAG:encoder", ""))


def stream(path, which):
    """Checksum of one undecoded stream; the packets of MP4 and WebM keep it when they are only repacked."""
    return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-map", f"0:{which}:0", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True).stdout.strip()


def origin(path, p, others):
    if "viewer/mp4/" in path:
        if "libx264" in p["encoder"]:
            return "MADE HERE, picture and sound compressed again; no copy"
        same = {w: [o for o in others if stream(str(ROOT / o), w) == stream(str(ROOT / path), w)] for w in "va"}
        if same["a"]:
            return f"REPACKED here from {Path(same['a'][0]).name}; no further copy"
        return "MADE HERE, " + ("sound compressed again, picture as in " + Path(same["v"][0]).name if same["v"] else "source not found") + "; no copy"
    if "Twitter" in path or "one-offs/twitter" in path: return "Twitter"
    if p["video"] in ("vp8", "vp9") and p["audio"] in ("vorbis", "opus", "none"): return "YouTube WebM"
    if p["video"] == "h264" and p["audio"] in ("aac", "none"): return "YouTube MP4"
    if p["video"] == "h264" and p["audio"] == "opus": return "YouTube, picture of the MP4 and sound of the WebM"
    return "other"


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"): sys.exit(__doc__)
    files = [str(f.relative_to(ROOT)) for d in FOLDERS for f in sorted((ROOT / d).rglob("*")) if f.suffix in (".webm", ".mp4", ".mkv")]
    packed = list(csv.DictReader(PACKED.open(encoding="utf-8"), delimiter="\t")) if PACKED.exists() else []
    for title in sys.argv[1:]:
        want = name(title + ".x")
        here = [f for f in files if fits(f, want)]
        print(f"{title}: ")
        own = [f for f in here if not f.startswith("viewer/mp4/")]
        rows = []
        for f in here:
            p = probe(str(ROOT / f))
            rows.append((f, origin(f, p, own), p))
        unpacked = {(Path(f).name, (ROOT / f).stat().st_size) for f in own}
        for r in packed:
            if fits(r["file"], want) and (Path(r["file"]).name, int(r["bytes"])) not in unpacked:
                p = dict(video=r["v_codec"], audio=r["a_codec"], channels=r["channels"], kbit=r["a_kbit"], encoder=r["encoder"])
                rows.append((r["file"].replace("packed/", "in the RAR of 2023: "), origin(r["file"], p, own), p))
        for f, o, p in rows:
            e = KNOWN.search(p["encoder"])
            print(f"  {o}\n      {f}\n      {p['video']}, {p['audio']} {p['kbit']} kbit/s, {p['channels']} channel(s); encoder note: {e[0] if e else 'none' if not p['encoder'] else 'not shown'}")
        if not rows:
            print("  nothing found; give the title as in the file's name")
            continue
        kinds = {f"{o}, {p['audio']} {p['kbit']} kbit/s" for _, o, p in rows if not o.startswith(("MADE HERE", "REPACKED"))}
        print(f"  Separately compressed sounds: at most {len(kinds)} ({'; '.join(sorted(kinds)) or 'none'})")


if __name__ == "__main__":
    main()
