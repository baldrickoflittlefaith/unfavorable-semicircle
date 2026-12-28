"""The numbers on the page about the second channel. Run from the project folder:
nice python3 -B analysis/second-channel-page/measure.py > analysis/second-channel-page/measure.txt
Uses the player's manifest and colours, the page headers, the long BRILL 49999, the picture posted in 2022, and saved Reddit threads and channel pages."""
import datetime as D, glob, html, json, math, re, subprocess, numpy as np
from PIL import Image
PAGES = "wiki/pages/second-channel/"
def head(name):
    m = re.match(r"---\n(.*?)\n---", open(PAGES + name + ".md").read(), re.S)
    return {k: v.strip().strip('"') for k, v in re.findall(r"^(\w+): *(.*)$", m[1], re.M)}
day = lambda s: D.date.fromisoformat(s)

man = json.load(open("viewer/web/manifest.json"))["videos"]
mine = [v for v in man if (v["coll"] == "brine" or v["coll"] == "series" or v.get("group") == "Second channel") and v["slug"] not in ("limit-short", "brother-2b")]
name = lambda v: "BRINE" if v["coll"] == "brine" else v["group"].upper() if v["coll"] == "series" else v["title"]
print("1. WHAT WE HOLD, without the second copies of BROTHER 2 and LIMIT, and without BRILL 50000 to 50099")
H = {}
for v in mine: H.setdefault(name(v), []).append(v["duration"])
print("  ", len(mine), "videos,", round(sum(map(sum, H.values())) / 3600, 1), "hours. MOTH", round(sum(H["MOTH"]) / 3600, 1))
print("   single videos:", sum(len(x) == 1 for x in H.values()), "| series:", {k: len(x) for k, x in H.items() if len(x) > 1})

print("\n2. SIZE OF THE FRAME, AND HOW MUCH OF IT IS ONE COLOUR (12 frames spread over the picture; share of pixels within 24 of the middle colour, middle frame)")
routes = {r["url"].split("?")[0]: r["path"] for r in json.load(open("viewer/routes.json"))}
flat, moving, sizes = [], [], {}
seen = set()
for v in mine:
    if name(v) in seen: continue
    seen.add(name(v)); f = routes[(v["src"].get("webm") or v["src"]["mp4"]).split("?")[0]]; end = v["pictureEnd"] or v["duration"]
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().split(",")[:2])
    share = []
    for k in range(12):
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(end * (k + .5) / 12), "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(b) == w * h * 3:
            a = np.frombuffer(b, "u1").reshape(-1, 3).astype(int); share.append((abs(a - np.median(a, 0)).max(1) <= 24).mean())
    s = float(np.median(share)); sizes.setdefault(f"{w}x{h}", []).append(name(v)); (flat if s > .97 else moving).append(name(v)); print(f"   {name(v):22} {w}x{h}  {s:.3f}  lowest {min(share):.3f}")
hours = lambda names: round(sum(sum(H[n]) for n in names) / 3600, 1)
print("   one colour with specks:", len(flat), "names,", hours(flat), "hours |", "a small moving or still picture:", len(moving), "names,", hours(moving), "hours", moving)
print("   sizes:", {k: len(x) for k, x in sizes.items()}, [x for k, x in sizes.items() if k != "50x50"])

print("\n3. ROUND SIZES: saved frames x true speed / saved speed, the nearest square, and how often a number of that size would come as close by luck")
fr = lambda *s: sum(v["pixels"]["frames"] for v in mine if name(v) in s)
for n, a, b in (("RELOCK", 38, 30), ("BROTHER", 23, 30), ("CLEAN", 31, 30), ("HARVEST", 14, 15), ("DUAL", 15, 30), ("GOLDEN", 1, 1), ("STEM", 1, 1), ("BROAD", 1, 1), ("JALVINSACH", 1, 1), ("RAPID", 1, 1), ("DIAGONAL", 1, 1)):
    x = fr(n) * a / b; r = round(math.sqrt(x)); print(f"   {n:11} {fr(n):8} -> {x:10.1f}   {r} x {r} = {r*r}, off by {x-r*r:+.1f}   luck: 1 in {(2*r)/(2*abs(x-r*r)+1):.0f}")

print("\n4. THE LONG BRILL 49999 PAST THE LAST VIDEO OF THE FIRST CHANNEL (40220), against the picture posted in 2022")
v = next(v for v in mine if v["slug"] == "brill-49999-long"); a = np.fromfile("viewer/composites/one-offs/brill-49999-long.rgb", "u1").reshape(-1, 3).astype(float)
pic = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).reshape(-1, 3).astype(float)
at = np.floor(np.arange(len(a)) * 38 / 30 + .5).astype(int)
def score(sel, move=0): return np.corrcoef(a[sel].mean(1), pic[at[sel] + move].mean(1))[0, 1]
for t, sel in (("up to 40220", at <= 40220), ("40221 to 49999", (at > 40220) & (at < 50000))):
    sel = np.flatnonzero(sel); print(f"   {t}: {len(sel)} frames, {score(sel):.3f}; best of small moves {max(score(sel, m) for m in range(-3, 4)):.3f}; moved by 300 to 700: {np.mean([score(sel, m) for m in range(300, 701, 50)]):.3f}")

print("\n5. DOES A SINGLE VIDEO COME BEFORE EACH SERIES? Dates from the page headers (MOTH and UPRIGHT as corrected, see 6)")
singles = "relock brill-49999 n-brill redloc zufcho lone wingset retio limit sqen resqen crem love jalvinsach max-tend recover harvest rapid crimp fold stem upright diagonal golden hull lanyard bring holdout reset-strange-yd".split()
series = "brill-short brine fend fond numbered-second-channel brother slim locus clean breadth moth dual broad".split()
fixed = {"resqen": "2016-05-12", "brill-short": "2016-03-09", "moth": "2017-01-28", "upright": "2017-01-06"}
when = {n: day(fixed.get(n) or head(n)["date"]) for n in singles + series}
print("  ", len(singles), "single videos and", len(series), "series. Days from the last single video to the start of each series:")
gap = {s: min((when[s] - when[o]).days for o in singles if when[o] <= when[s]) for s in series}; print("  ", gap, "| within 2 days:", sum(g <= 2 for g in gap.values()))
rng = np.random.default_rng(1); dates = np.array([when[n].toordinal() for n in singles + series]); real = sum(g <= 2 for g in gap.values())
def count(is_series):
    o = dates[~is_series]; return sum(np.any((o <= d) & (o >= d - 2)) for d in dates[is_series])
mask = np.r_[np.zeros(len(singles), bool), np.ones(len(series), bool)]; tries = np.array([count(rng.permutation(mask)) for _ in range(20000)])
print(f"   same 42 dates, names dealt out at random, 20,000 times: middle {np.median(tries):.0f}, most {tries.max()}, as many as {real} in {np.mean(tries >= real):.4f} of them")

print("\n6. DATES. First saved Reddit thread naming each video (UTC), beside the date in the page header")
rows = []
for f in glob.glob("sources/web-finds/reddit/threads/*.md") + glob.glob("sources/web-finds/reddit-wayback/*.md"):
    s = open(f, errors="replace").read(); m = re.search(r"· (\d{4}-\d\d-\d\dT[\d:]+)", s)
    if m: rows.append((m[1], s.split("\n")[0][2:], f.split("/")[-1][:-3]))
rows.sort(); rows or print("   No Reddit threads are here. To fetch them: python3 tools/get_threads.py --all")
for n in singles + series:
    key = {"n-brill": "N* B", "max-tend": "♐MAX_TEND", "reset-strange-yd": "RESET_STRANGE", "numbered-second-channel": "260265", "brill-49999": "BRILL 49999", "brill-short": "BRILL 49999"}.get(n, n.upper()); key += " 0" if n in ("moth", "dual", "fend", "fond", "brine", "slim", "clean", "brother") else ""
    m = [r for r in rows if re.search(r"(?<![A-Za-z])" + re.escape(key), r[1])]
    print(f"   {n:24} {head(n)['date'] if n not in ('resqen','brill-short') else fixed[n]}   {m[0] if m else 'no thread'}")
near = [r for r in rows if "5mb" <= r[2] <= "5mk" or "5qp" <= r[2] <= "5qt"]; print("   Reddit numbers its threads in order, so neighbours check the two times that matter:", near)
print("   The channel's page saved 21 January 2017 at 23:50 UTC says UPRIGHT was 2 weeks old: posted between 1 and 7 January")

print("\n7. THE FIRST CHANNEL'S GOOGLE+ PAGE")
for f in sorted(glob.glob("sources/web-finds/youtube-wayback/2016*UClZg*") + glob.glob("sources/web-finds/google-plus-wayback/*")):
    s = open(f, errors="replace").read(); print("  ", f.split("/")[-1][:75], "| holds 100522957117354193465:", "100522957117354193465" in s, "| channel link:", bool(re.search(r"plus\.google\.com%2F100522957117354193465&amp;feature=youtube_channel", s)))
