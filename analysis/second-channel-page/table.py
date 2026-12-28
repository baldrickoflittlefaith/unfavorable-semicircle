#!/usr/bin/env python3
"""The table of all videos on the wiki page "The second channel", and every count on that page. Run from the project folder:
  python3 -B analysis/second-channel-page/table.py      writes table.html and counts.txt beside this script
Nothing is measured here. Each row is put together from
  analysis/compared-page/series.csv       true size, frames, dots, shared pictures and sounds, links to the viewers
  wiki/pages/second-channel/*.md          the header: date, state, and what it shows
  viewer/timeline/uploads.json            the order within a day, the last day of a series, how many are held
  analysis/soundtracks-page/table.html    the kind of sound, and whether it is explained
  analysis/joining/lengths.txt            the length of every file, cut off to whole seconds
wiki/build.py puts table.html on the page (::compared); wiki/assets/compared.js makes it sort and filter."""
import collections, csv, datetime as D, html, json, re
H = "analysis/second-channel-page/"; e = lambda s: html.escape(str(s), quote=True)
S = {r["name"]: r for r in csv.DictReader(open("analysis/compared-page/series.csv", encoding="utf-8")) if r["channel"] == "Second channel"}
U = {u["id"]: u for u in json.load(open("viewer/timeline/uploads.json")) if u["lane"] == "second"}
date = lambda t: D.datetime.fromtimestamp(t, D.timezone.utc).date().isoformat()
def head(page):
    m = re.match(r"---\n(.*?)\n---", open(f"wiki/pages/second-channel/{page}.md", encoding="utf-8").read(), re.S)
    return {k: v.strip().strip('"') for k, v in re.findall(r"^(\w+): *(.*)$", m[1], re.M)}
Q = {}   # the soundtracks of a page: kind, heard, class
for row in re.findall(r"<tr><th scope=\"row\">.*?</tr>", open("analysis/soundtracks-page/table.html", encoding="utf-8").read(), re.S):
    name = html.unescape(re.sub("<[^>]+>", "", re.search(r"<th.*?</th>", row, re.S)[0])); page = re.search(r'href="/wiki/([^"#]+)', row)[1]
    cell = {k: html.unescape(re.sub("<[^>]+>", "", v)) for k, v in re.findall(r'<td data-k="(\w+)"[^>]*>(.*?)</td>', row, re.S)}
    Q.setdefault(page, []).append((name, cell))
clock = lambda s: (lambda h, m, s: f"{h}:{m:02}:{s:02}" if h else f"{m}:{s:02}")(int(s) // 3600, int(s) // 60 % 60, int(s) % 60)
L = {l.split("\t")[0].removesuffix("-original"): float(l.split("\t")[1].split("/")[0]) for l in open("analysis/joining/lengths.txt", encoding="utf-8") if re.match(r"[\w-]+/\S+\t[\d.]+/", l)}
def lengths(id, n):
    """The lengths in seconds of all files of an entry."""
    if id == "brill-50000": return [L["one-offs/brill-49999-short"]]   # the other 99 saved clips are not in lengths.txt
    if n == 1: return [L[f"one-offs/{id}"]]
    key = {"brine": "brine/", "numbered-second-channel": "series/numbered-"}.get(id, f"series/{id}-")
    v = [x for k, x in L.items() if re.fullmatch(re.escape(key) + r"\d+", k)]; assert len(v) == n, (id, len(v), n); return v

SHORT = {"fend": "One dark shape, sent twice: as a chart, and as a 3D surface", "breadth": "A 3D shape: a ball inside two hollow ones. Three flat discs were added to it by a change of colors in the first part", "holdout": "Black"}   # said in fewer words than in the header
R = []
def add(name, id, page, csvname, shows=None, series=False, **more):
    c, h, u = S[csvname], head(page if page != "brill" else "brill-49999"), U[id]; exact = not u["spans"] or id in ("brine", "brill-50000")
    first = date(u["first"]) if exact else h["date"]
    last = date(u["last"]) if id == "brill-50000" else date(u["spans"][-1][3] - 86400 - 1) if series else first      # a day in the list runs to 08:00 UTC of the next
    if series and id != "brill-50000": last = date(u["spans"][-1][3] - 32 * 3600) if id != "brine" else date(u["last"])
    q = Q[page]; kinds = "; ".join(dict.fromkeys({"DEPTH recording": "Shared with DEPTH"}.get(k, k) for _, x in q for k in x["kind"].split("; "))); cls = q[0][1]["class"]
    f, s, v = c["frame"], c["source"], lengths(id, u["n"])
    kind = "3D shape" if s.startswith("3D") else "Flat picture" if s == "picture" else "Color chart" if s == "colour chart" else {"pattern": "Moving picture", "still": "Still picture"}.get(f, "Not settled")
    R.append(dict(name=name, id=id, page=page, first=first, last=last, sort=(first, u["first"] if exact else 0, series), series=series, n=u["n"] + more.get("extra", 0), held=u["held"] + more.get("extra", 0), length=" to ".join(dict.fromkeys((clock(min(v)), clock(max(v))))), secs=max(v), total=sum(v),
                  shows=shows or SHORT.get(id) or h["shows"], kind=kind, state=h["state"], sound=kinds, sure=cls, c=c, player=more.get("player", c["player"]), source=s, frame=f))
for n, c in S.items():
    if n == "SQEN and RESQEN":
        add("SQEN", "sqen", "sqen", n, "A gray pattern, cut across the middle")
        add("RESQEN", "resqen", "sqen", n, "Another gray pattern", player="/#one-offs/resqen")
    elif n == "BRILL 49999 (long)": add("BRILL 49999, long", "brill-49999-long", "brill-49999", n)
    else: add(n, next(i for i in U if i == c["page"]), c["page"], n, series=int(c["videos_n"]) > 1)
# the last short clips of BRILL, not a line of series.csv under this channel. The short BRILL 49999 is counted with them
Q["brill"] = [x for x in Q["brill"]]; add("BRILL 49999 to 50099, short", "brill-50000", "brill", "BRILL 49999 (long)", "Pixel 49,999 and the start of row 51 of the BRILL picture", True, extra=1, player="")
R.sort(key=lambda r: r["sort"])

pick = "pick"; COLS = [("name", "Video", "", "text"), ("shows", "What it shows", "", "text"), ("posted", "Posted", "", "text"), ("videos", "Videos", "", "num"), ("length", "Length", "", "num"), ("kind", "Picture", "", pick), ("state", "Picture is", "", pick),
    ("sound", "Sound", "", pick), ("sure", "Sound is", "", pick), ("open", "Open", "", ""),
    ("size", "True size", "picture", "num"), ("frames", "Frames per video", "frames", "num"), ("dots", "Stray dots", "dots", pick), ("same_picture", "Same picture in", "sharing", "text"), ("same_sound", "Same sound in", "sound", "text")]
big = lambda t: re.sub(r"\d{4,}", lambda m: f"{int(m[0]):,}", t)
def cells(r):
    c, own = r["c"], r["id"] != "brill-50000"
    opens = " ".join(f'<a href="{e(a)}" aria-label="{e(r["name"] + ": " + t)}">{t}</a>' for t, a in (("Video", r["player"]), ("3D", c["view3d"] if own and r["id"] != "resqen" else ""), ("Composite", c["composite"] if own and r["id"] != "resqen" else "")) if a)
    size = f'{c["width"]} × {c["height"]}' + (" (likely)" if c["size_sure"] == "likely" else "") if own and c["width"] else ""
    return dict(name=f'<a href="/wiki/{r["page"]}">{e(r["name"])}</a>', open=opens, posted=r["first"] + (f' to {r["last"][5:] if r["last"][:4] == r["first"][:4] else r["last"]}' if r["last"] != r["first"] else ""), videos=(r["n"],) * 2, length=(r["length"], r["secs"]),
                kind=r["kind"], shows=e(r["shows"]), state=r["state"], sound=r["sound"], sure=r["sure"], size=(size, c["width"]) if size else "", frames=(big(c["frames"]), c["frames"].split(" to ")[-1]) if own else "", dots=c["dots"] if own else "",
                same_picture=e(c["picture_shared"]) if own else "BRILL", same_sound=e({"sqen": "RESQEN", "resqen": "SQEN"}.get(r["id"], c["sound_shared"])) if own else "BRILL")
out = ['<div class="compared" id="compared"><table><thead><tr>' + "".join(f'<th scope="col" data-k="{k}" data-g="{g}" data-t="{t}">{h}</th>' for k, h, g, t in COLS) + "</tr></thead><tbody>"]
for r in R:
    v = cells(r); row = f'<tr><th scope="row">{v["name"]}</th>'
    for k, *_ in COLS[1:]:
        row += f'<td data-v="{e(v[k][1])}">{v[k][0]}</td>' if isinstance(v[k], tuple) else f"<td>{v[k]}</td>"
    out.append(row + "</tr>")
open(H + "table.html", "w", encoding="utf-8").write("\n".join(out) + "\n</tbody></table></div>\n")

T = []; say = lambda *a: T.append(" ".join(map(str, a)))
count = lambda key, rows=R: "; ".join(f"{k} {n}" for k, n in collections.Counter(r[key] for r in rows).most_common()); names = lambda f: ", ".join(r["name"] for r in R if f(r))
say("ENTRIES", len(R), "| series", sum(r["series"] for r in R), "| single", sum(not r["series"] for r in R), "| videos", sum(r["n"] for r in R), "| held", sum(r["held"] for r in R))
say("HOURS HELD, without the 100 short clips", round(sum(r["total"] for r in R if r["id"] != "brill-50000") / 3600, 1), "| MOTH", round(next(r["total"] for r in R if r["id"] == "moth") / 3600, 1))
say("PICTURE", count("kind"))
for k in dict.fromkeys(r["kind"] for r in R): say("  ", k + ":", names(lambda r: r["kind"] == k))
say("STATE, entries", count("state")); say("   per page of a video (40, without the short BRILL clips and with SQEN and RESQEN as one):", count("state", [r for r in R if r["id"] not in ("brill-50000", "resqen")]))
for k in ("solved", "partly solved", "open"): say("  ", k + ":", names(lambda r: r["state"] == k))
say("SOUND IS", count("sure"))
for k in dict.fromkeys(r["sure"] for r in R): say("  ", k + ":", names(lambda r: r["sure"] == k))
say("KIND OF SOUND (an entry with several counts under each)")
for k, n in collections.Counter(k for r in R for k in r["sound"].split("; ")).most_common(): say("  ", k, n, "|", names(lambda r: k in r["sound"].split("; ")))
say("PIXELS PER FRAME", count("frame_size", [r | {"frame_size": r["c"]["frame_size"]} for r in R]))
say("SIZE KNOWN:", ", ".join(f'{r["name"]} {r["c"]["width"]}x{r["c"]["height"]} {r["c"]["size_sure"]}' for r in R if r["c"]["width"] and r["id"] != "brill-50000"))
sq = [r for r in R if r["c"]["width"] and r["id"] != "brill-50000"]; say("   square", sum(r["c"]["width"] == r["c"]["height"] for r in sq), "of", len(sq))
say("SAME PICTURE ELSEWHERE:", ", ".join(f'{r["name"]} <- {r["c"]["picture_shared"]}' for r in R if r["c"]["picture_shared"]))
say("BY YEAR AND MONTH, first day:", "; ".join(f"{m} {n}" for m, n in sorted(collections.Counter(r["first"][:7] for r in R).items())))
say("LONGER THAN ONE HOUR:", names(lambda r: r["secs"] > 3600))
say("ORDER:"); [say("  ", r["first"], r["last"], r["n"], r["name"], "|", r["length"], "|", r["kind"], "|", r["state"], "|", r["sound"], "|", r["sure"]) for r in R]
open(H + "counts.txt", "w", encoding="utf-8").write("\n".join(T) + "\n"); print("\n".join(T))
