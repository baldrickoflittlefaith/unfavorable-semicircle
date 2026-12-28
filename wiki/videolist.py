"""The page "All videos": one row for each long video and for each series of short clips, and a file with a line for each of the 189,400 numbers.

wiki/build.py calls table() for the line "::videos", so the table is made afresh with every build. Nothing here is typed by hand:
  viewer/timeline/uploads.json, uploads.bin   every number, its time, how the time is known, and whether it is held
  viewer/web/manifest.json                    the length of each long video, and its address in the player
  analysis/compared-page/series.csv           the length of short clips, and what a frame is
  analysis/soundtracks-page/table.html        the kind of sound
  analysis/one-story/totals.txt               numbers never seen online, and clips that survive only inside another video
  the headers of the pages                    what the picture shows, and how far it is solved. For a season: viewer/seasons.tsv
The sums are compared with totals.txt, from which the page "Channels and accounts" has its numbers. A difference is a PROBLEM of the build.
wiki/assets/compared.js adds the search, the filters and the sorting. Its choice is in the address: /wiki/videos?channel=Second%20channel&sort=-length#the-table
"""
import csv, datetime as D, html, json, re

LANES = {"first": "First channel", "second": "Second channel", "twitter": "Twitter, first account", "stabilitory-newing": "Stabilitory Newing", "ot": "OT channel",
         "twitter2": "Twitter, second account", "third": "Third channel"}   # the names of series.csv
HOW = "file database tweet youtube name reported day between title".split()   # viewer/timeline.py says what each means
CSV_NAMES = {"nameless": "♐ (nameless)", "brill-50000": "BRILL", "brill-49999-short": "BRILL", "resqen": "SQEN and RESQEN", "sqen": "SQEN and RESQEN", "numbered-second-channel": "Ten numbered videos",
             "april-10": "The 10 April series", "second-ii": "SECOND", "second": "SECOND", "season-7": "Season 7b"}   # where the timeline's name is another
NAMES = {"nameless": "♐ (nameless)", "april-10": "April 10, 2016 series", "second": "SECOND, first run", "second-ii": "SECOND, second run", "brill-50000": "BRILL 50000 to 50099", "brill-49999-long": "BRILL 49999, long", "brill-49999-short": "BRILL 49999, short"}
SHOWS = {"brill-50000": "The start of row 51 of the BRILL picture", "brill-49999-short": "One pixel of the BRILL picture"}
GROUPS = {"picture": "Picture", "sound": "Sound", "numbers": "Videos and copies"}
COLS = [("name", "Name", "", "text"), ("open", "Open", "", ""), ("length", "Length", "", "num"), ("posted", "Posted", "", "text"), ("channel", "Account", "", "pick"), ("copy", "Copy", "", "pick"),
        ("kind", "Picture", "picture", "pick"), ("shows", "What it shows", "picture", "text"), ("state", "Picture is", "picture", "pick"), ("sound", "Sound", "sound", "pick"), ("sure", "Sound is", "sound", "pick"),
        ("videos", "Videos", "numbers", "num"), ("held", "Held", "numbers", "num"), ("lost", "Lost", "numbers", "num")]
iso = lambda t: D.datetime.fromtimestamp(t, D.timezone.utc).strftime("%Y-%m-%d")
def clock(s):
    h, m, s = int(s) // 3600, int(s) // 60 % 60, int(s) % 60
    return f"{h}:{m:02}:{s:02}" if h else f"{m}:{s:02}"


def uploads(root):
    """Each series of the timeline with its uploads: [number, time, how the time is known, held]."""
    raw, out = (root / "viewer/timeline/uploads.bin").read_bytes(), []
    for s in json.loads((root / "viewer/timeline/uploads.json").read_text(encoding="utf-8")):
        at, rows, t, n = s["at"], [], 0, 0
        def varint():
            nonlocal at
            x = shift = 0
            while True:
                b = raw[at]; at += 1; x |= (b & 127) << shift; shift += 7
                if b < 128: return x
        back = lambda x: x >> 1 if not x & 1 else -(x + 1 >> 1)
        for _ in range(s["n"]):
            t += back(varint()); n += back(varint()); rows.append([n, t, None, 0])
        i = 0
        while i < s["n"]:
            k = varint(); what = raw[at]; at += 1
            for r in rows[i:i + k]: r[2:] = [HOW[what >> 1], what & 1]
            i += k
        assert sum(r[3] for r in rows) == s["held"], s["id"]
        out.append((s, rows))
    return out


def span(lo, hi):
    """Two days, from two times. A day that is only known as a date runs to 08:00 UTC of the next (see viewer/timeline.py)."""
    a, z = iso(lo), iso(hi - 32 * 3600 if hi % 86400 == 8 * 3600 else hi)
    return a if z <= a else f"{a} to {z[5:] if z[:4] == a[:4] else z}"


def sounds(root):
    """Kind and class of the sound, by page: [(the name in the table, kind, class)]."""
    out = {}
    for row in re.findall(r'<tr><th scope="row">.*?</tr>', (root / "analysis/soundtracks-page/table.html").read_text(encoding="utf-8"), re.S):
        cell = {k: html.unescape(re.sub("<[^>]+>", "", v)) for k, v in re.findall(r'<td data-k="(\w+)"[^>]*>(.*?)</td>', row, re.S)}
        name = html.unescape(re.sub("<[^>]+>", "", re.search(r"<th.*?</th>", row, re.S)[0]))
        out.setdefault(re.search(r'href="/wiki/([^"#]+)', row)[1], []).append((name, "; ".join(dict.fromkeys({"DEPTH recording": "Shared with DEPTH"}.get(k, k) for k in cell["kind"].split("; "))), cell["class"]))
    return out


def numbers_in(name):
    """The numbers that a name such as "Seasons 2 to 11, 13, 14 and 25" stands for."""
    return {n for a, b in re.findall(r"(\d+)(?: to (\d+))?", name) for n in range(int(a), int(b or a) + 1)}


def table(b):
    """The table, and videos.tsv. b is wiki/build.py."""
    root, e = b.ROOT, b.esc
    data, series = uploads(root), {r["name"]: r for r in csv.DictReader((root / "analysis/compared-page/series.csv").open(encoding="utf-8"))}
    heard, films = sounds(root), b.videos
    told, sums = {}, {}   # from totals.txt: series -> never online, and only inside another video; account -> its row
    for line in (root / "analysis/one-story/totals.txt").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"([\w-]+)((?: +[\d,]+){7})$", line):
            v = [int(x.replace(",", "")) for x in m[2].split()]
            if m[1] in LANES and m[1] not in sums: sums[m[1]] = v
            elif m[1] != "all": told[m[1]] = v
    rows = (l.split("\t") for l in (b.HERE.parent / "viewer/seasons.tsv").read_text(encoding="utf-8").splitlines()[1:])
    seasons = {f"season-{r[0].removesuffix('b')}": r[1] for r in rows if r[0] != "7a"}
    rows, lines, total = [], ["account\tseries\ttitle\tposted_utc\ttime_known_by\theld"], {}

    def sound(s, n):
        of = heard.get("season-15-files" if s["id"] == "season-15" else s["page"], [])
        if s["id"].startswith("season-") and s["id"] != "season-15": of = [x for x in of if x[0].startswith("Season") and int(s["id"][7:]) in numbers_in(x[0])]
        elif s["id"] == "fend": of = [x for x in of if n in numbers_in(x[0])]
        elif s["id"] in ("909583", "858944", "658427"): of = []
        kinds, classes = list(dict.fromkeys(k for x in of for k in x[1].split("; "))), list(dict.fromkeys(x[2] for x in of))
        return "; ".join(kinds), classes[0] if len(classes) == 1 else "Partly explained" if classes else ""

    def add(s, name, first, last, n, c, key=None, number=None, sort=0):
        """One row. last is None for a single video of which the time is known. n: videos online, held, lost."""
        page = b.pages.get(s["page"], {}); known = page.get("state") and s["id"] not in ("909583", "858944", "658427")
        f, src = c.get("frame", ""), c.get("source", "")
        kind = ("3D shape" if src.startswith("3D") else "Flat picture" if src == "picture" else "Color chart" if src == "colour chart" else "Text in colors" if src == "text" else {"pattern": "Moving picture", "still": "Still picture"}.get(f, "Not settled")) if known and f else ""
        if key: long = [films[key]["duration"]]
        else: long = [float(x) for x in (c.get("length_s") or "").split(" to ") if re.fullmatch(r"[\d.]+", x)]
        clip = s.get("clips")
        play = f"/viewer#{key}" if key else f'/wiki/clip-wall#{s["id"]}' if s["id"].startswith("season-") else f'/wiki/{s["page"]}?video={s["from"]}' if clip and s["held"] and s["page"] in {**b.CLIPS, **b.FIRST_CHANNEL} else ""
        kinds, sure = sound(s, number)
        shows = SHOWS.get(s["id"]) or seasons.get(s["id"]) or re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", str(page.get("shows") or "")) if known else ""
        kept = "none held" if not n[1] else "all held" if not n[2] else "some held"
        cell = dict(open=f'<a href="{e(play)}" aria-label="{e(name)}: play">Play</a>' if play else "", channel=LANES[s["lane"]], posted=(span(first, last or first), f"{first:010.0f}-{sort:03}"),
                    length=(" to ".join(dict.fromkeys(map(clock, (long[0], long[-1])))), long[-1]) if long else "", copy=kept, kind=kind, shows=e(shows.replace("`", "").replace("*", "")), state=b.state_words(page) if known and s["id"] not in seasons else "",
                    sound=kinds, sure=sure, videos=(f"{n[0]:,}", n[0]), held=(f"{n[1]:,}", n[1]), lost=(f"{n[2]:,}", n[2]))
        row = f'<tr><th scope="row" data-row="{e(c.get("name", ""))}"><a href="/wiki/{s["page"]}">{e(name)}</a></th>'
        rows.append(((first, sort), row + "".join(f'<td data-v="{e(v[1])}">{v[0]}</td>' if isinstance(v := cell[k], tuple) else f"<td>{v}</td>" for k, *_ in COLS[1:]) + "</tr>"))
        t = total.setdefault(s["lane"], [0, 0, 0, 0]); t[0] += 1
        for i in range(3): t[i + 1] += n[i]

    for s, ups in data:
        c = series.get(CSV_NAMES.get(s["id"], s["name"])) or {}
        base, never = NAMES.get(s["id"], s["name"]), told.get(s["id"])
        if not c and s["id"] not in ("909583", "858944", "658427"): b.problems.append(f'All videos: series.csv has no row for {s["id"]}, {s["name"]}')
        for n, t, how, held in ups:
            when = D.datetime.fromtimestamp(t, D.timezone.utc).strftime("%Y-%m-%d" if how in ("day", "between") and s["lane"] not in ("first", "twitter", "twitter2") else "%Y-%m-%d %H:%M:%S")
            lines.append(f'{LANES[s["lane"]]}\t{base}\t{s["title"].strip() if n < 0 else (s["title"] + str(n))}\t{when}\t{how}\t{"yes" if held else "no"}')
        limits = lambda i: next(((lo, hi) for a, z, lo, hi in s["spans"] if a <= i <= z), None)
        if s.get("keys"):   # a series of long videos: a row for each
            for i, (n, t, how, held) in enumerate(ups):
                key, (lo, hi) = s["keys"].format(n), limits(i) or (t, None)
                if key not in films: b.problems.append(f"All videos: {key} is not in the player"); continue
                add(s, f"♐{n}" if s["id"] == "numbered-second-channel" else f"{base} {n}", lo, hi, (1, held, 1 - held), c, key, n, i)
        elif s["n"] == 1:
            lo, hi = limits(0) or (ups[0][1], None)
            add(s, base, lo, hi, (1, s["held"], 1 - s["held"]), c, s.get("key"))
        else:
            absent, inside = (never[1], never[4]) if never else (0, 0); s["from"] = next((r[0] for r in ups if r[3]), 0)
            held = s["held"] + inside
            add(s, base, s["first"], s["last"], (s["n"] - absent, held, s["n"] - absent - held), c)
    if len(seasons) != 25: b.problems.append(f"All videos: {len(seasons)} seasons found in viewer/seasons.tsv, not 25")
    for lane, v in sums.items():
        if (got := total.get(lane, [0] * 4)[1:]) != [v[2], v[5], v[6]]: b.problems.append(f"All videos: {LANES[lane]} has {got} videos online, held and lost, but analysis/one-story/totals.txt has {[v[2], v[5], v[6]]}. Run totals.py again, or timeline.py")
    path = b.SITE / "videos.tsv"; path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    url = b.publish("/wiki/videos.tsv", path, "text/tab-separated-values; charset=utf-8")
    css, js = (b.publish(f"/wiki/assets/compared.{x}", b.HERE / f"assets/compared.{x}") for x in ("css", "js"))
    head = "".join(f'<th scope="col" data-k="{k}" data-g="{g}" data-t="{t}">{h}</th>' for k, h, g, t in COLS)
    body = "\n".join(r for _, r in sorted(rows, key=lambda r: r[0]))
    return (f'<p><a href="{url}" download="videos.tsv">All {len(lines) - 1:,} numbers as a file</a> ({path.stat().st_size / 1e6:.0f} MB, tab-separated)</p>\n<link rel="stylesheet" href="{css}">\n'
            f'<div class="compared" id="compared" data-file="videos" data-empty="not known" data-groups="{e(json.dumps(GROUPS))}" data-on="picture|">'
            f'<table><thead><tr>{head}</tr></thead><tbody>\n{body}\n</tbody></table></div>\n<script src="{js}" defer></script>')
