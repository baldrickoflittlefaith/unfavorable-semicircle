#!/usr/bin/env python3
"""make.py: puts one row per series or single long video into series.csv. An empty cell means "not measured" or "not examined"; "none found" means that somebody looked.
Run from the project folder: python3 -B analysis/compared-page/make.py
Where each column comes from:
  name, page, date, channel, videos, saved, state   the header of the page in wiki/pages (the 26 parts of the original series: analysis/original-series/parts.tsv)
  length_s, picture_s, frames, frames_all           the player's list, viewer/web/manifest.json; for short clips analysis/file-habits/measures.tsv (up to 12 a series)
  frame_size, saved_fps                             analysis/file-habits/measures.tsv
  dots, dots_mean, dots_dark                        analysis/dots-survey/survey.tsv, where the survey says that dots can be judged; DEPTH from extra.txt, BRING from analysis/least-known/bring_dots.txt
  sound, sound_rate, sound_channels, sound_99, sound_shared, sound_sure   kind and certainty from analysis/soundtracks-page/table.html, the measured ones from sound_measured.tsv; for short clips short_sound.tsv
  frame, source, source_sure, width, height, size_sure, made_fps, repeats, order, layer, picture_shared   facts.tsv, read from the pages named in its last column"""
import collections, csv, glob, html, json, os, re, sys
import yaml
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(H)); os.chdir(P)
tsv = lambda p: list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))
COLS = "name page channel standing date videos videos_n saved length_s picture_s frames frames_all frame_size saved_fps made_fps repeats frame width height size_sure source source_sure order layer dots dots_mean dots_dark sound sound_sure sound_rate sound_channels sound_99_low sound_99_high sound_shared picture_shared state player view3d composite".split()
CHANNEL = {"first": "First channel", "second": "Second channel", "stabilitory-newing": "Stabilitory Newing", "ot": "OT channel"}

head = {}
for f in glob.glob("wiki/pages/*/*.md"):
    d = yaml.safe_load(open(f, encoding="utf-8").read().split("\n---\n")[0].lstrip("-\n"))
    if d.get("group"): head[os.path.basename(f)[:-3]] = (d, f.split("/")[2])

man = json.load(open("viewer/web/manifest.json")); vids = {f"{v['coll']}/{v['slug']}": v for v in man["videos"]}
in3d = {c["key"] for c in json.load(open("viewer/web/3d.json"))}
clips = {c["key"]: c for c in man["clips"]}

work = {"brill": "brill-", "fmi": "FMI", "second": "SECOND", "strand": "STRAND", "april-10": "April 10 Twitter", "max-tend": "MAX_TEND MALFORM", "reset-strange-yd": "RESET_STRANGE_Y", "n-brill": "N_ BRILL", "numbered-second-channel": "numbered", "sn-brother": "SN BROTHER", "ddr-done": "DDR_DONE", "nameless": "-vYet7yM9Nc4"}
meas = collections.defaultdict(list)
for r in tsv("analysis/file-habits/measures.tsv"): meas[r["work"]].append(r)
short = {r["work"]: r for r in tsv("analysis/compared-page/short_sound.tsv")}

# dots: only where the survey could judge them, and one plain colour fills the frame
SURVEY = {"sn-brother": "+BROTHER", "belt": "+BELT", "april-10": "April 10", "brill-49999": "BRILL 49999", "numbered-second-channel": "numbered", "second": "SECOND (re-upload)", "strand": "STRAND (re-upload)", "ddr-done": "DDR_DONE", "n-brill": "N_ BRILL"}
survey = {r["series"]: r for r in tsv("analysis/dots-survey/survey.tsv")}
def dots(page, name, disputed):
    if page == "depth": return "about ten, mixed shades", "9.8", "0.5"            # extra.txt, counted on a joined copy
    if page == "bring": return "about ten, mixed shades", "3.8", ""              # analysis/least-known/bring_dots.txt: the WebM. The survey saw the MP4, which lost them
    s = survey.get(SURVEY.get(page, name))
    if not s or float(s["flat"]) < .9: return "", "", ""
    if s["has_dots"] == "none": return ("none seen, uncertain" if page in ("node", "diff", "gen") else "none"), "0", ""   # analysis/dots-formats/none.txt: compression may have removed them
    if page in ("cab", "coef", "ddr-done"): pass                                   # settled by the survey's second counts (test log; lead_check.txt)
    elif s["has_dots"] != "yes" or page in ("bring", "brill-b", "max-tend"): return "", "", ""
    if name == "LOCK": return "one, black", s["mean"], s["dark_share"]
    return ("up to five, light" if disputed else "about ten, mixed shades"), s["mean"], "" if s["dark_share"] == "nan" else s["dark_share"]

# the sounds: kind and certainty from the table of analysis/soundtracks-page/, the measured cells from sound_measured.tsv
KIND = {"Voice": "voice", "Text": "text", "Static": "static", "Music": "music", "Computer file": "file", "Handshake": "handshake", "DEPTH recording": "DEPTH recording", "Other speech": "speech", "Replayed samples": "samples", "Silence": "silence", "Unidentified": "unidentified", "Not held": ""}
snd = {r.pop("page"): dict(r, sound=[], sound_sure=[]) for r in tsv("analysis/compared-page/sound_measured.tsv")}
for line in open("analysis/soundtracks-page/table.html", encoding="utf-8"):
    m = re.match(r'<tr><th scope="row"><a href="/wiki/([\w-]+)"', line)
    if not m or m[1] not in snd: continue
    cell = {k: html.unescape(re.sub("<[^>]+>", "", v)) for k, v in re.findall(r'<td data-k="(\w+)"[^>]*>(.*?)</td>', line)}
    snd[m[1]]["sound"] += [KIND[k] for k in cell["kind"].split("; ") if KIND[k]]; snd[m[1]]["sound_sure"].append(cell["sure"])
for r in snd.values(): r.update(sound="; ".join(dict.fromkeys(r["sound"])), sound_sure="; ".join(dict.fromkeys(r["sound_sure"])))
for r in snd.values():   # the table of soundtracks rates the unidentified part; the handshake beside it is identified
    if r["sound_sure"] == "Unknown" and "handshake" in r["sound"].split("; "): r["sound_sure"] = "Proven (handshake), unknown (the rest)"
snd["fmi"]["sound"] = "no soundtrack"; snd["sern"]["sound"] = "voice"            # FMI's files have no sound track; SERN's was described and is not held

def change(made, saved):
    """How the change of speed shows: the share of frames that repeat the one before, or of pixels that were never shown."""
    m, f = float(made), float(saved)
    return "none" if m == f else f"{100 * (1 - m / f):.2g}% repeat" if m < f else f"{100 * (1 - f / m):.2g}% lost"

def files(keys):
    out = []
    for k in keys.split():
        out += [x for x in vids if x.startswith(k[:-1])] if k.endswith("*") else [k] if k in vids else []
    return [k for k in out if k != "series/brother-2b"]                            # BROTHER 2 was uploaded twice
span = lambda xs: "" if not xs else str(min(xs)) if min(xs) == max(xs) else f"{min(xs)} to {max(xs)}"
num = lambda x: f"{x:g}"
def from_files(row, rs, vs):
    row["frame_size"] = " or ".join(sorted({f"{r['w']} x {r['h']}" for r in rs if r["w"]}))
    row["saved_fps"] = "/".join(sorted({num(float(r["fps"])) for r in rs if r["fps"]}, key=float))
    row["frames"] = span([v["pixels"]["frames"] for v in vs if v.get("pixels")] or [int(r["frames"]) for r in rs if r["frames"]])
    row["length_s"] = span([round(v["duration"], 1) for v in vs] or [round(max(float(r["vlen"]), float(r["alen"] or 0)), 1) for r in rs])
    row["picture_s"] = span([round(float(r["vlen"]), 1) for r in rs])

rows = []
for p in tsv("analysis/original-series/parts.tsv"):
    s, half = p["season"], p["part"][-1] in "ab"; d = head.get(f"season-{s}"); key = f"clips/season-{p['part']}"
    row = dict(name=f"Season {p['part']}", page=f"season-{s}" if d else "original-series", channel="First channel", standing="accepted", date=p["start_utc"][:10], videos=f"{int(p['count']):,}", videos_n=p["count"], saved=f"{int(p['count']):,}", frame="one colour", state=d[0]["state"] if d else "")
    from_files(row, meas[f"unnamed-{s}"], [])
    size = p["width_is"]                                                           # measured, weak, stated, guess or none
    if size in ("measured", "weak", "stated"):
        row.update(source="picture", source_sure="proven" if size == "measured" else "likely", width=p["width"], order="rows", size_sure="likely")
    else: row.update(source="unknown")
    if p["part"] == "7b": row["width"] = "110"                                     # season-7: rows of about 110, of which 77 are there
    if p["part"] in ("7a", "24"): row["width"] = ""                                # started and dropped; six pixels of nine
    if p["part"] in ("23", "25"): row["height"] = p["width"]
    seen = survey[f"season {int(s):02}"]; row.update(dots="one, black", dots_mean=seen["mean"], dots_dark=seen["dark_share"])   # also the seasons with too few videos for the survey's own rule
    q = short[f"unnamed-{s}"]
    row.update(sound={"silence": "silence", "knocks and scrapes": "unidentified", "harsh noise": "file; unidentified", "pieces of DELOCK": "music", "loud tones": "music"}.get(p["sound"], "voice"), sound_rate=q["rates"], sound_channels=q["channels"])
    row["sound_sure"] = "Unknown" if row["sound"] == "unidentified" else "Proven, except for part of the noise" if "file" in row["sound"] else "Proven"
    row["sound_shared"] = {"voice": "BRILL and Twitter (voice)", "music": "DELOCK"}.get(row["sound"], "none known" if row["sound"] == "silence" else "")
    if not half: row.update(sound_99_low=q["p99_low"], sound_99_high=q["p99_high"])
    if p["part"] in ("7a", "7b"): row["picture_shared"] = "Season 7b" if p["part"] == "7a" else "Season 7a"
    if s in ("19", "2"): row["picture_shared"] = "Season 2" if s == "19" else "Season 19"
    if s in ("24", "25"): row["picture_shared"] = "Season 25" if s == "24" else "Season 24"
    if row.get("source") == "picture" and p["part"] in ("4", "9", "15", "16"): row["source_sure"] = "possible"   # stricter test of 25 December 2026: original-series, "Pictures from the colours"
    if key in in3d: row["view3d"] = f"/3d#{key}"
    if key in clips: row["composite"] = f"/#composites/{key}" + (f"@{p['width']}" if p["width"] else "")
    rows.append(row)

for f in tsv("analysis/compared-page/facts.tsv"):
    page = f["page"]; d, folder = head[page]; g = d["group"]; disputed = g == "disputed"
    row = dict(name=f["name"], page=page, standing="disputed" if disputed else "OT" if g == "ot" else "accepted", date=str(d["date"]),
               channel=CHANNEL.get(g) or ("Third channel" if folder == "disputed" else "Twitter, second account" if disputed else "Twitter, first account"),
               videos=str(d.get("count") or 1), saved=str(d.get("held") or 1), state=d["state"])
    n = re.search(r"[\d,]+", row["videos"]); row["videos_n"] = n[0].replace(",", "")
    if page == "brill-49999": row.update(videos="1", videos_n="1", saved="1")      # the short video of that name belongs with BRILL
    if row["saved"] == "all": row["saved"] = row["videos"]
    if row["saved"] == "none": row["saved"] = "0"
    keys = files(f["keys"]); vs = [vids[k] for k in keys]; w = work.get(page) or next((x for x in meas if x.replace("_", " ").upper() == d["title"].replace("⊕", "").replace("♐", "").upper()), None)
    rs = meas.get(w, [])
    if page == "brill-49999": rs = [r for r in rs if int(r["frames"]) > 1000]
    if page == "sqen": rs = meas["SQEN"] + meas["RESQEN"]
    if page == "dual": rs = [r for r in rs if "(" not in r["item"]]
    if page == "april-10": rs = meas["April 10 Twitter"]
    if page == "second" or page == "strand": rs = [r for r in rs if r["w"] == "50"]  # the 128 x 128 files are other people's enlargements
    from_files(row, rs, vs)
    if page == "or": row["length_s"], row["picture_s"] = span([round(v["duration"], 1) for v in vs]), span([round(v["pictureEnd"], 1) for v in vs])   # measures.tsv has only the three shorter videos
    if vs and all(v.get("pixels") for v in vs): row["frames_all"] = sum(v["pixels"]["frames"] for v in vs)
    row.update({"frame": f["frame"], "source": f["source"], "source_sure": f["source_sure"], "width": f["w"], "height": f["h"], "size_sure": f["size_sure"], "made_fps": f["made"], "repeats": f["repeats"] or (change(f["made"], row["saved_fps"]) if f["made"] else ""), "order": f["order"], "layer": f["layer"], "picture_shared": f["picture_shared"]})
    row["dots"], row["dots_mean"], row["dots_dark"] = dots(page, f["name"], disputed)
    row.update(snd.get(page, {}))
    q = short.get(w)
    if q and not row.get("sound_99_high"): row.update(sound_99_low=q["p99_low"], sound_99_high=q["p99_high"])
    k = keys[0] if keys else f["keys"].split()[0] if f["keys"] else ""
    if keys: row["player"] = f"/#{k}"
    whole = {"sn-brother": "all/newing-brother", "belt": "all/newing-belt", "numbered-second-channel": "all/numbered"}.get(page, f"all/{page}")
    if whole in in3d: row["view3d"] = f"/3d#{whole}"
    elif k in in3d: row["view3d"] = f"/3d#{k}"
    if whole in in3d and whole.startswith("all/") and len(keys) > 1: row["composite"] = f"/#composites/{k}"
    elif keys and vids[k].get("pixels") or k in clips: row["composite"] = f"/#composites/{k}"
    rows.append(row)

rows.sort(key=lambda r: (r["date"], int(re.sub(r"\D", "", r["name"]) or 0) if r["name"].startswith("Season") else 99))
with open(os.path.join(H, "series.csv"), "w", newline="", encoding="utf-8") as out:
    w = csv.DictWriter(out, COLS, restval="", lineterminator="\n"); w.writeheader(); w.writerows(rows)
missing = sorted(set(head) - {r["page"] for r in rows} - {"original-series"})
print(len(rows), "rows;", "pages without a row:", missing or "none")
