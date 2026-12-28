#!/usr/bin/env python3
"""The data behind the wiki's timeline and wall of clips: every known upload with its time, how that time is known, and whether it is held.

    nice python3 viewer/timeline.py        # then build the wiki

Writes viewer/timeline/uploads.json (one entry for each series), uploads.bin (the uploads themselves) and wall.json + wall.rgb (the order and color of the short clips held).
All times are UTC. Sources, best first; each upload keeps the number of the one used:
  0 file      the time stored with the saved file, "last modified", usually a few seconds before the upload time the community listed
  1 database  the upload time in the community's old video databases. Used for the numbered series, whose files are sometimes a year out
  2 tweet     a tweet's number holds its time: (number >> 22) + 1288834974657 milliseconds
  3 youtube   the time YouTube itself gave in December 2026, for videos still online
  4 name      the name of the saved file, which holds the time in US Eastern Standard Time (POINT)
  5 reported  a time to the minute, from the community's notes
  6 day       only the date is known. It may be a United States date, so the video lies between 00:00 UTC that day and 08:00 UTC the next
  7 between   no time is known: spaced evenly between the known ones before and after it
  8 title     calculated from the title, not recorded: the clips of April 10, 2016, are named by a number drawn from the clock
              (analysis/mnat-repo/first/april_cells.py). Where both exist, it differs from the listed time by less than 3 seconds
"""
import csv, datetime as D, html, json, re, sys, zipfile
from pathlib import Path
import numpy as np

from clouds import to_rgb
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / "viewer/timeline"; WEB = ROOT / "sources/web-finds"
FILE, DB, TWEET, YOUTUBE, NAME, REPORTED, DAY, BETWEEN, TITLE = range(9)
SAVED = ROOT / "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter"
utc = D.timezone.utc
at = lambda s, f="%Y-%m-%d %H:%M:%S": D.datetime.strptime(s, f).replace(tzinfo=utc).timestamp()
tweet = lambda i: ((int(i) >> 22) + 1288834974657) / 1000
read = lambda p, d=",": list(csv.DictReader(open(ROOT / p, encoding="utf-8"), delimiter=d))
bare = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
def day(s):
    """The stretch a date can mean, and its middle."""
    lo = at(s, "%Y-%m-%d"); return lo, lo + 32 * 3600

series, spans = [], {}
class Series:
    """One series. v holds [number, title or None, time or None, how it is known, held]; bound() limits a run of unknown times."""
    def __init__(s, id, name, lane, page, title, v, **more):
        s.id, s.v, s.meta, s.bounds, s.odd = id, v, dict(id=id, name=name, lane=lane, page=page, title=title, **more), {}, set(); series.append(s)
    def bound(s, a, b, lo, hi): s.bounds[a, b] = (lo, hi); return s   # places a to b
    def fill(s):
        """Give every upload without a time a place between its neighbors, and list the stretches."""
        out = []
        for (a, b), (lo, hi) in s.bounds.items():
            for i in range(a, b + 1):
                if s.v[i][2] is None: s.v[i][2:4] = lo + (hi - lo) * (i - a + 1) / (b - a + 2), BETWEEN if s.v[i][3] is None else s.v[i][3]
            out.append([a, b, lo, hi])
        i, n = 0, len(s.v)
        while i < n:
            if s.v[i][2] is None:
                j = i
                while j + 1 < n and s.v[j + 1][2] is None: j += 1
                p, q = i - 1, j + 1
                while p in s.odd or s.v[p][3] == BETWEEN: p -= 1
                while q in s.odd or s.v[q][2] is None: q += 1
                assert p >= 0 and q < n, (s.id, "no bound for", i, j)
                lo, hi = sorted((s.v[p][2], s.v[q][2]))
                for k in range(i, j + 1): s.v[k][2:4] = lo + (hi - lo) * (k - p) / (q - p), BETWEEN
                out.append([i, j, lo, hi]); i = j
            i += 1
        s.spans = sorted(out)

# --- The first channel -------------------------------------------------------------------------------------------------------------------
database = {}   # YouTube id -> time
for r in read("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", "\t"): database[r["youtube_id"]] = at(r["upload_time_as_listed"][:19])
sheet = dict(database); lost = {}
for f in sorted((WEB / "unfavorablesemicircle.com").glob("*database*.html")):
    for row in re.findall(r"<tr.*?</tr>", f.read_text(errors="replace"), re.S):
        c = [bare(x) for x in re.findall(r"<td.*?</td>", row, re.S)]; k = " ".join(c)
        i = next((x for x in c if re.fullmatch(r"[\w-]{11}", x)), None); m = re.search(r"([A-Z][a-z]{2} \d\d \d{4} \d\d:\d\d:\d\d) GMT", k)
        if i and m: database.setdefault(i, at(m[1], "%b %d %Y %H:%M:%S")); lost[i] = next((x for x in c if "♐" in x), "")   # the zone it prints is wrong: analysis/original-series/database_zone.txt
rows = read("analysis/videos.csv"); held = {r["youtube_id"] for r in rows}
seasons = {}
for r in rows:
    if r["series"] == "unnamed": seasons.setdefault(int(r["season"]), []).append(r)
gone = [r for r in read("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv", "\t") if r["youtube_id"] not in held]
widths = {r["part"]: r["width"] for r in read("analysis/original-series/parts.tsv", "\t")}
for k, g in sorted(seasons.items()):
    v = [[int(r["number"]), None, database.get(r["youtube_id"], int(r["time_utc_epoch"])), DB if r["youtube_id"] in database else FILE, 1] for r in g]
    lo, hi = min(x[2] for x in v), max(x[2] for x in v)
    for r in gone:
        if lo <= (t := sheet[r["youtube_id"]]) <= hi:
            v.insert(next((i for i, x in enumerate(v) if x[2] > t), len(v)), [int(float(r["title"])), None, t, DB, 0])
    Series(f"season-{k}", f"Season {k}", "first", "original-series", "♐", v, clips=["original-series", str(k)], group="Original series")
brill = {int(r["number"]): (database.get(r["youtube_id"], int(r["time_utc_epoch"])), DB if r["youtube_id"] in database else FILE) for r in rows if r["series"] == "brill"}
later = {int(m[1]): database[i] for i, t in lost.items() if i not in held and (m := re.search(r"BRILL (\d+)", t)) and int(m[1]) < 49999}
v = [[n, None, *(brill[n] if n in brill else (later[n], DB) if n in later else (None, None)), int(n in brill or n == 37067)]   # 37067 survives as somebody's copy
      for n in range(max(later) + 1)]
b = Series("brill", "BRILL", "first", "brill", "♐BRILL ", v, clips=["brill", None])
one = lambda id, name, lane, page, title, t, how, key=None, **m: Series(id, name, lane, page, title, [[-1, title, t, how, int(key is not None)]], key=key, **m)
rowed = lambda i: (database[i], DB)
one("lock", "LOCK", "first", "lock", "♐LOCK", *rowed("P5VLrA8M-Y8"), "one-offs/lock")
Series("or", "OR", "first", "or", "OR_", [[n, None, at("2015-08-10 17:57:00") + 30 * i, REPORTED, 1] for i, n in enumerate((101, 1601, 10001, 110001))], keys="one-offs/or-{}")
one("delock", "DELOCK", "first", "delock", "♐DELOCK", *rowed("NtbGMcq_dbo"), "one-offs/delock")
one("nameless", "♐ (no name)", "first", "nameless", "♐", at("2016-01-05 18:45:00"), REPORTED, "one-offs/nameless")
one("per", "PER", "first", "per", "♐PER", *rowed("Wb0rAQYhVSY"), "one-offs/per")
one("brill-b", "BRILL B", "first", "brill-b", "♐BRILL B", None, DAY, "one-offs/brill-b").bound(0, 0, at("2016-02-14", "%Y-%m-%d"), brill[0][0])   # posted before BRILL 0
one("quot", "QUOT", "first", "quot", "♐QUOT", *rowed("jR8VMGN4L60"), "one-offs/quot")

# --- The second channel -----------------------------------------------------------------------------------------------------------------
def dated(id, name, lane, title, first, last=None, count=1, key=None, page=None, known={}):
    """A video or series of which only the dates are known. known: number -> time."""
    v = [[n if count > 1 else -1, None if count > 1 else title, known.get(n), DB if n in known else DAY if not last or last == first else BETWEEN, 1 if key else 0] for n in range(count)]
    s = Series(id, name, lane, page or id, title, v, **({"keys": key} if count > 1 else {"key": key}))
    open_ = [i for i in range(count) if v[i][2] is None]
    if open_ and not known: s.bound(0, count - 1, day(first)[0], day(last or first)[1])
    elif open_: s.bound(open_[0], open_[-1], max(known.values()), day(last)[1])
second = lambda *a, **k: dated(a[0], a[1], "second", *a[2:], **k)
for id, name, title, i, key, page in (("relock", "RELOCK", "♐RELOCK", "9pV9mwnaeVA", "relock", None), ("brill-49999-long", "BRILL 49999 (long)", "♐BRILL 49999", "D9X9r2QYFlc", "brill-49999-long", "brill-49999"), ("n-brill", "N* BRILL", "♐N* BRILL", "gqPFPw7g_QE", "n-brill", None),
        ("brill-49999-short", "BRILL 49999 (short)", "♐BRILL 49999", "T52oX_Onz2A", "brill-49999-short", "brill-49999"), ("redloc", "REDLOC", "♐REDLOC", "xYmtkMeqjxk", "redloc", None), ("zufcho", "ZUFCHO", "♐ZUFCHO", "VVUJIxHRHUU", "zufcho", None), ("lone", "LONE", "♐LONE", "k_HC_6gdnxk", "lone", None),
        ("wingset", "WINGSET", "♐WINGSET", "AFsdkATR-Jk", "wingset", None), ("retio", "RETIO", "♐RETIO", "80pIrtSdFsU", "retio", None), ("limit", "LIMIT", "♐LIMIT", "lWOQ1qEzM0c", "limit", None), ("sqen", "SQEN", "♐SQEN", "wEDEC8eT0Ps", "sqen", None), ("resqen", "RESQEN", "♐RESQEN", "GG5xjCIIaEE", "resqen", "sqen")):
    one(id, name, "second", page or id, title, *rowed(i), f"one-offs/{key}")
found = {f.name[-16:-5] for f in (ROOT / "archive-org/unfavorablesemicircle_201912/youtube2").glob("*BRILL*.webm")}
v = []
for r in read("transcripts/brill-second-channel.csv"):
    v.append([int(r["title"].split()[1]), None, *rowed(r["youtube_id"]), int(r["youtube_id"] in found)])
n = {x[0] for x in v}; v += [[i, None, None, None, 0] for i in range(50000, max(n) + 1) if i not in n]
Series("brill-50000", "BRILL 50000 on", "second", "brill", "♐BRILL ", sorted(v), clips=["brill", "50000"])
second("brine", "BRINE", "♐BRINE ", "2016-05-16", "2016-05-23", 16, key="brine/{}", known={n: next(database[i] for i, t in lost.items() if re.search(rf"BRINE {n}$", t)) for n in range(11)})
for id, name, first, last, count in (("crem", "CREM", "2016-05-24", None, 1), ("fend", "FEND", "2016-05-26", "2016-06-04", 20), ("love", "LOVE", "2016-06-11", None, 1), ("fond", "FOND", "2016-06-11", "2016-06-14", 8), ("jalvinsach", "JALVINSACH", "2016-07-12", None, 1), ("max-tend", "MAX TEND", "2016-07-14", None, 1),
        ("recover", "RECOVER", "2016-09-23", None, 1), ("harvest", "HARVEST", "2016-10-10", None, 1), ("slim", "SLIM", "2016-10-11", "2016-10-13", 4), ("rapid", "RAPID", "2016-11-11", None, 1), ("locus", "LOCUS", "2016-11-16", "2016-11-24", 16), ("crimp", "CRIMP", "2016-11-25", None, 1), ("clean", "CLEAN", "2016-11-26", "2016-11-30", 8),
        ("fold", "FOLD", "2016-12-04", None, 1), ("breadth", "BREADTH", "2016-12-05", "2016-12-06", 2), ("stem", "STEM", "2016-12-07", None, 1), ("upright", "UPRIGHT", "2017-01-06", None, 1), ("diagonal", "DIAGONAL", "2017-01-28", None, 1), ("golden", "GOLDEN", "2017-03-18", None, 1), ("dual", "DUAL", "2017-03-19", "2017-03-24", 10),
        ("hull", "HULL", "2017-03-29", None, 1), ("broad", "BROAD", "2017-03-30", "2017-04-04", 10), ("lanyard", "LANYARD", "2017-05-12", None, 1), ("bring", "BRING", "2017-06-02", None, 1), ("holdout", "HOLDOUT", "2017-06-24", None, 1), ("reset-strange-yd", "RESET STRANGE YD", "2017-09-15", None, 1)):
    second(id, name, "♐" + (name.replace(" ", "_") + (" " if count > 1 else "")), first, last, count, key=f"series/{id}-{{}}" if count > 1 else f"one-offs/{id}")
next(s for s in series if s.id == "rapid").bounds[0, 0] = (at("2016-11-12 02:00:00"), at("2016-11-12 03:00:00"))   # "21 hours ago" on the channel's page as saved on November 12 at 23:57 UTC: wiki/pages/second-channel/rapid.md
s = Series("brother", "BROTHER", "second", "brother", "♐BROTHER ", [[n, None, None, BETWEEN, 1] for n in range(32)], keys="series/brother-{}")
s.bound(0, 15, day("2016-09-23")[0], day("2016-10-05")[1]).bound(16, 31, day("2016-11-14")[0], day("2016-11-19")[1])
numbers = (260265, 673624, 160096, 629096, 544105, 537539, 953125, 254167, 347862, 113450)   # in the order posted
Series("numbered-second-channel", "Numbered, 2016", "second", "numbered-second-channel", "♐", [[n, None, None, BETWEEN, 1] for n in numbers], keys="series/numbered-{}").bound(0, 9, day("2016-07-12")[0], day("2016-07-13")[1])
Series("moth", "MOTH", "second", "moth", "♐MOTH ", [[n, None, None, BETWEEN, 1] for n in range(56) if n != 46], keys="series/moth-{}").bound(0, 54, day("2017-01-28")[0], day("2017-03-04")[1])

# --- Twitter ----------------------------------------------------------------------------------------------------------------------------
saved = {}   # what saved Twitter pages show: title -> times
for f in sorted((WEB / "twitter-wayback").glob("*")):
    s = f.read_text(errors="replace")
    if f.suffix == ".json":
        j = json.loads(s); pairs = [(j["id_str"], j.get("full_text") or j.get("text", ""))] if "id_str" in j else []
    else:
        pairs = [(m[1], html.unescape(re.sub(r"<[^>]+>", "", re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r"\1", m[2])))) for m in re.finditer(r'data-tweet-id="(\d+)".*?js-tweet-text[^>]*>(.*?)</p>', s, re.S)]
    for i, t in pairs:
        if m := re.match(r"♐\W*([A-Z]+) (\d+)", t.strip()): saved.setdefault(m[1], set()).add((int(m[2]), tweet(i)))
once = lambda name: {n: t for n, t in saved.get(name, ())}
def clips(folder, pattern): return {int(m[1]) for f in (SAVED / folder).iterdir() if (m := re.fullmatch(pattern, f.name))}
def tweets(id, name, count, known, have, page=None, lane="twitter", title=None, **more):
    return Series(id, name, lane, page or id, title or f"♐{name} ", [[n, None, known.get(n), TWEET if n in known else None, int(n in have)] for n in range(count)], **more)
z = zipfile.ZipFile(WEB / "google-sheets/1ybo7GoWaon.xlsx"); words = [re.sub("<.*?>", "", s) for s in re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode(), re.S)]
el = {}
for r in re.findall(r"<row.*?</row>", z.read("xl/worksheets/sheet1.xml").decode(), re.S):
    c = [words[int(x)] if 't="s"' in a else x for a, x in re.findall(r"<c ([^>]*)>.*?<v>(.*?)</v>", r)]
    if len(c) > 2 and c[2].isdigit() and re.fullmatch(r"\d+(\.0)?", c[0]): el[int(float(c[0]))] = tweet(c[2])
tweets("el", "EL", 4891, el, clips("EL series", r"♐EL (\d+)\.mp4"), clips=["el", ""])
end = el[4890]
tweets("ria", "RIA", 625, {624: tweet(708925585460957184)}, clips("RIA series", r"♐RIA (\d+)\.mp4"), clips=["ria", ""]).bound(0, 623, end, tweet(708925585460957184))
s = tweets("lee", "LEE", 16384, {11123: tweet(711927578450202624)}, clips("LEE series", r"♐LEE (\d+)\.mp4"), clips=["lee", ""])
# Seen online on March 14, 20:49; LEE 10800 was the latest before the stop of March 19, about 03:00, and LEE 2400 of the second run before that of March 21, 04:35. The last was reported on March 24. Sources: wiki/pages/twitter/lee.md
s.bound(0, 10800, day("2016-03-14")[0], at("2016-03-19 03:00:00")).bound(10801, 11122, at("2016-03-21 04:35:00"), s.v[11123][2]).bound(11124, 16383, s.v[11123][2], at("2016-03-25 00:00:00") - 1)
for id, name, count in (("cab", "CAB", 1024), ("mul", "MUL", 4096)):
    ids = {int(r["number"]): tweet(r["tweet_id"]) for r in read(f"transcripts/twitter/{id}-values.csv")} | once(name)
    s = tweets(id, name, count, ids, clips(f"{name} series", rf"♐{name} (\d+) - \d+\.mp4"), clips=[id, ""]); last = max(ids)
    if last < count - 1: s.bound(last + 1, count - 1, ids[last], ids[last] + 60 * (count - 1 - last))
text = (ROOT / "sources/community-wiki/docs/April_10_twitter_series.md").read_text(encoding="utf-8"); times = {}
for t, n in re.findall(r"(2016-04-10 \d\d:\d\d:\d\d)\s*\|\s*♐(\d+)", text.replace("04:3 0:44", "04:30:44")): times.setdefault(int(n), []).append(at(t))   # one listed time has a stray space
have = clips("April 10 Twitter series", r"♐(\d+)\.mp4"); cells = read("analysis/mnat-repo/first/april-10-cells.tsv", "\t"); april = {int(r["title"]): int(r["cell_in_NIL"]) for r in cells}   # title -> place in NIL's picture
drawn = {int(r["title"]): at("2016-04-10 " + r["moment_from_the_title_UTC"][:8]) for r in cells if r["moment_from_the_title_UTC"]}
order = sorted([(t[0], n, DB) for n, t in times.items()] + [(drawn[n], n, TITLE) for n in have - set(times) if n in drawn]); rest = sorted(have - {n for _, n, _ in order})
s = Series("april-10", "April 10, 2016", "twitter", "april-10", "♐", [[n, None, t, how, int(n in have)] for t, n, how in order], clips=["april-10", ""])
s.v += [[n, None, None, None, 1] for n in rest]; s.bound(len(order), len(s.v) - 1, order[0][0], order[-1][0])   # one clip, 521512
page = (ROOT / "analysis/tweets/nil.html").read_text(errors="replace")
nil = {int(n): tweet(t) for n, t in re.findall(r"</td><td>(\d+)</td>.*?status/(\d+)'", page)} | once("NIL")
nil |= {26519: tweet(726998464131944449), 26542: tweet(727008320305942528), 26544: tweet(727009188556214274), 30332: tweet(729060099814248448), 30662: tweet(743498928180563968)}   # reddit/threads/4herux.md, community wiki NIL.md
tweets("nil", "NIL", 30663, nil, clips("NIL series", r"♐NIL (\d+)\.mp4"), clips=["nil", ""])
one("574016", "574016", "twitter", "574016", "♐574016", tweet(743534572923719680), TWEET, "one-offs/574016")
# The unnamed run of 13 March 2016: two titles are known. 626697, posted 19 minutes before them, was probably the clip of 909583 under a wrong title, and is not counted. reddit/threads/4dr4ir.md
one("909583", "909583", "twitter", "twitter", "♐909583", tweet(709092781906632705), TWEET)
one("858944", "858944", "twitter", "twitter", "♐858944", tweet(709092942649139200), TWEET)
Series("658427", "658427", "twitter", "nil", "♐658427", [[-1, "♐658427", None, BETWEEN, 0]]).bound(0, 0, day("2016-06-16")[0], day("2016-06-16")[1])
depth = {int(m[1]): tweet(x["id_str"]) for x in json.load(open(ROOT / "analysis/tweets/depth.json", encoding="utf-8")) if (m := re.search(r"DEPTH (\d+)", x["text"]))} | once("DEPTH")
s = tweets("depth", "DEPTH", 30001, depth, ()); s.odd = {28153}   # its number is lower than those of tweets sent before it
s.bound(28513, 29982, day("2016-11-14")[0], depth[29983])
place = {r["file"]: int(r["position"]) for r in read("transcripts/twitter/point-positions.csv")}
stamp = {p: at(re.match(r"\d{12}", f)[0], "%y%m%d%H%M%S") + 5 * 3600 for f, p in place.items()}
s = Series("point", "POINT", "twitter", "point", "♐POINT ", [[n, None, stamp.get(n), NAME if n in stamp else None, int(n in stamp)] for n in range(5819)], clips=["point", ""])
periods = re.findall(r"Numbers (\d+) to (\d+)\..*?\nFrom (\S+ \S+) \+0000 to (\S+ \S+) \+0000", (WEB / "tomasf.se/20191030163113_POINT_periods.txt").read_text())
for a, b, t, u in periods:
    for n, x in ((int(a), t), (int(b), u)):
        if s.v[n][2] is None: s.v[n][2:4] = at(x), TWEET
ids = re.findall(r"status/(\d+)", (ROOT / "sources/community-wiki/docs/FMI.md").read_text(encoding="utf-8"))
tweets("fmi", "FMI", 16, {n: tweet(i) for n, i in enumerate(ids[:16])}, clips("FMI series", r"♐FMI (\d+)\.mp4"), lane="twitter2", clips=["fmi", ""])
one("ddr-done", "DDR DONE", "twitter2", "ddr-done", "♐DDR_DONE", tweet(ids[16]), TWEET, "one-offs/ddr-done")
turn = tweet(939729238529323009)
both = saved["SECOND"]; first = {n: t for n, t in both if t < turn} | {0: at("2017-12-09 19:27:00"), 926: tweet(939728823721000960)}; again = {n: t for n, t in both if t >= turn} | {0: turn, 1807: tweet(940026397648711680), 1980: tweet(940075767521669120)}
tweets("second", "SECOND, first run", 927, first, (), page="second", lane="twitter2", title="♐SECOND ").v[0][3] = REPORTED
tweets("second-ii", "SECOND, second run", 4900, again, (), page="second", lane="twitter2", title="♐SECOND ")
strand = once("STRAND") | {0: at("2017-12-23 23:52:00")}
s = tweets("strand", "STRAND", 199, strand, (), lane="twitter2"); s.v[0][3] = REPORTED
one("revi", "REVI", "twitter2", "revi", "♐REVI", tweet(946188691042684929), TWEET, "one-offs/revi")

# --- The related and disputed channels --------------------------------------------------------------------------------------------------
dated("sn-brother", "⊕BROTHER", "stabilitory-newing", "⊕BROTHER ", "2016-09-03", "2016-10-09", 56, key="brother/{}")
dated("rate", "⊕RATE", "stabilitory-newing", "⊕RATE", "2017-05-17", key="one-offs/rate")
dated("belt", "⊕BELT", "stabilitory-newing", "⊕BELT ", "2017-05-17", "2017-06-01", 25, key="belt/{}")
live = {}
for x in json.load(open(WEB / "third-channel-live/channel.json"))["videos"]: live.setdefault(re.sub(r"\W+", "-", x["title"].strip("♐ ")).lower(), []).append(x["timestamp"])
for id in ("port", "run", "node", "coef", "neo", "diff", "cfo", "gen"): one(id, id.upper(), "third", id, f"♐{id.upper()}", live[id][0], YOUTUBE, f"one-offs/{id}")
one("root", "ROOT", "third", "root", "♐ROOT 0", live["root-0"][0], YOUTUBE, "one-offs/root")
for id, count in (("azo", 5), ("form", 3)): Series(id, id.upper(), "third", id, f"♐{id.upper()} ", [[n, None, live[f"{id}-{n}"][0], YOUTUBE, 1] for n in range(count)], keys=f"one-offs/{id}-{{}}")
dated("sern", "SERN", "third", "♐SERN", "2018-01-26"); dated("zoro", "ZORO", "third", "♐ZORO", "2018-03-26")
for id, d in (("loyal", "2016-12-24"), ("cullet", "2017-06-19")): one(id, id.upper(), "ot", id, f"♐♐{id.upper()}", None, DAY, f"one-offs/{id}").bound(0, 0, day(d)[0] - 86400, day(d)[1] + 86400)   # "on or around this date"

# --- Writing ----------------------------------------------------------------------------------------------------------------------------
def varint(n, out):
    while n > 127: out.append(n & 127 | 128); n >>= 7
    out.append(n)
zig = lambda n: n << 1 if n >= 0 else (-n << 1) - 1
def main():
    OUT.mkdir(exist_ok=True); data = bytearray(); listed = []; total = [0] * 9
    lanes = ["first", "second", "twitter", "stabilitory-newing", "ot", "twitter2", "third"]
    for s in series: s.fill()
    series.sort(key=lambda s: (lanes.index(s.meta["lane"]), min(x[2] for x in s.v)))
    for s in series:
        begin, t0, n0 = len(data), 0, 0
        for n, _, t, how, _ in s.v:
            t = int(t); total[how] += 1
            varint(zig(t - t0), data); varint(zig(n - n0), data); t0, n0 = t, n
        i = 0
        while i < len(s.v):   # runs of the same source and state
            j = i; k = s.v[i][3:5]
            while j < len(s.v) and s.v[j][3:5] == k: j += 1
            varint(j - i, data); data.append(k[0] << 1 | k[1]); i = j
        listed.append({k: x for k, x in s.meta.items() if x is not None} | dict(n=len(s.v), held=sum(x[4] for x in s.v), first=int(min(x[2] for x in s.v)), last=int(max(x[2] for x in s.v)), at=begin, spans=[[a, b, int(lo), int(hi)] for a, b, lo, hi in s.spans]))
    (OUT / "uploads.bin").write_bytes(data); (OUT / "uploads.json").write_text(json.dumps(listed, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # The wall: one section for each season or series, its clips in the order of its composite. Clips held come in runs, [first cell, how many]; the cells between are numbers not held.
    # A section has "first", the number of its first cell, if its numbers run on without a break, or "numbers", the number of each clip held. "order" is the place in the clip list of each clip held, where that differs.
    where = {r["youtube_id"]: (r["part"], int(r["place"])) for r in read("analysis/original-series/parts/videos.tsv", "\t")}
    walls, colours = [], bytearray()
    raw = lambda id: [f[i:i + 3] for f in [(ROOT / f"viewer/composites/clips/{id}.rgb").read_bytes()] for i in range(0, len(f), 3)]
    def wall(id, name, cells, clips, width=0, **more):
        """cells: a color for each clip held, None for each number that is not."""
        runs = []
        for i, c in enumerate(cells):
            if c is None: continue
            if runs and sum(runs[-1]) == i: runs[-1][1] += 1
            else: runs.append([i, 1])
            colours.extend(c)
        walls.append(dict(id=id, name=name, n=len(cells), runs=runs, clips=clips, width=width, **more))
    for k, g in sorted(seasons.items()):
        o = sorted(range(len(g)), key=lambda i: where[g[i]["youtube_id"]]); cells = [bytes(max(0, min(255, round(float(g[i][c])))) for c in "rgb") for i in o]
        for r in gone:   # three videos listed in the old database and never saved
            t = [int(g[i]["time_utc_epoch"]) for i in o]
            if t[0] <= sheet[r["youtube_id"]] <= t[-1]: cells.insert(next(i for i, x in enumerate(t) if x > sheet[r["youtube_id"]]), None)
        w = int(widths.get(str(k)) or widths.get(f"{k}b") or 0)
        wall(f"season-{k}", f"Original series, season {k}", cells, ["original-series", str(k)], w, **({} if o == sorted(o) else dict(order=o)))
    def numbered(id, name, have, count, clips, width=0, first=0): wall(id, name, [have.get(first + n) for n in range(count)], clips, width, first=first)
    small = np.load(ROOT / "wiki/_thumbs/clips.npz"); mean = {n: bytes(p.reshape(-1, 3).mean(0).round().astype(np.uint8)) for n, p in zip(small["name"].tolist(), small["picture"]) if re.search(r"♐FMI \d|BRILL (5\d{4}|37067)", n)}   # these have no composite here, so the colour is the mean of their thumbnail
    last = {int(m[1]): c for n, c in mean.items() if (m := re.search(r"BRILL (\d+)", n))}
    b = dict(zip(sorted(int(r["number"]) for r in rows if r["series"] == "brill"), raw("brill"))) | {37067: last[37067]}
    numbered("brill", "BRILL", b, max(later) + 1, ["brill", None], 1000); numbered("brill-50000", "BRILL 50000 on", last, 100, ["brill", "50000"], first=50000)
    nums = {s.id: [x[0] for x in s.v if x[4]] for s in series}
    for id, w in (("el", 70), ("ria", 25), ("lee", 128), ("cab", 32), ("mul", 64), ("nil", 1000), ("point", 78)):
        s = next(s for s in series if s.id == id); c = raw(id)
        if id == "point":   # its files are named by time, and three were saved twice
            pz = np.load(ROOT / "analysis/blends/data/clips-POINT.npz"); have = {place[f"{t}.mp4"]: bytes(x.round().astype(np.uint8)) for t, x in zip(map(str, pz["stem"]), to_rgb(pz["whole"])) if f"{t}.mp4" in place}
        else: have = dict(zip(sorted(nums[id]), c))
        assert len(have) == len(nums[id]), (id, len(have), len(nums[id]))
        numbered(id, s.meta["name"], have, len(s.v), [id, ""], w)
    # The order of posting is that of the picture. A cell for each of the 949 places, then the two clips that have none. "places" lets the page offer the order by title too.
    titles = sorted(nums["april-10"]); tint = dict(zip(titles, raw("april-10"))); by = {p: n for n, p in april.items()}
    line = [by.get(p) for p in range(max(by) + 1)] + sorted(set(titles) - set(april)); put = [n for n in line if n is not None]; assert sorted(put) == titles
    wall("april-10", "April 10, 2016", [tint.get(n) for n in line], ["april-10", ""], 1000, numbers=put, order=[titles.index(n) for n in put], places=max(by) + 1, open=100)
    numbered("fmi", "FMI", {int(m[1]): c for n, c in mean.items() if (m := re.search(r"♐FMI (\d+)\.", n))}, 16, ["fmi", ""])
    (OUT / "wall.json").write_text(json.dumps(walls, separators=(",", ":"))); (OUT / "wall.rgb").write_bytes(colours)
    names = "file database tweet youtube name reported day between title".split()
    print(f"{sum(len(s.v) for s in series):,} uploads in {len(series)} series; held {sum(x[4] for s in series for x in s.v):,}; {len(data):,} bytes"); print("times known by:", dict(zip(names, total)))
    for l in lanes: print(f"  {l}: {sum(len(s.v) for s in series if s.meta['lane'] == l):,}")
    print("wall:", len(colours) // 3, "clips in", len(walls), "sections;", sum(w["n"] for w in walls), "cells")
if __name__ == "__main__": sys.exit(main())
