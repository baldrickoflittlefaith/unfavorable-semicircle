"""How the kinds of sound are spread over time. Run from the project folder, after table.py:
  nice python3 -B analysis/soundtracks-page/overtime.py
Input: table.html (the entries and their kinds) and viewer/timeline/uploads.json (first and last upload of every series, UTC).
Writes overtime.png and overtime.txt beside this script. An entry stands in the year of its first upload, and under each of its kinds.
FEND has three entries with one span of dates, that of the whole series, because the timeline does not divide it. In the picture every season has its own bar, at least 11 days wide."""
import collections, datetime as D, html, json, re, sys; sys.path.insert(0, "analysis/diagrams-sound")
from look import *
O = "analysis/soundtracks-page/"; U = json.load(open("viewer/timeline/uploads.json", encoding="utf-8"))
def when(names): s = [u for u in U if u["name"] in names]; assert len(s) == len(names), names; return [(u["first"], u["last"]) for u in s]
season = lambda *n: [f"Season {i}" for i in n]
SPECIAL = {"Seasons 2 to 11, 13, 14, 16 to 19, 24 and 25": season(*range(2, 12), 13, 14, *range(16, 20), 24, 25), "Seasons 1, 22 and 23": season(1, 22, 23), "Season 15, the fire effect": season(15), "Season 15, 14 other noises": season(15),
  "Season 15, the last 4 noises": season(15), "♐400074": season(23), "The nameless video": ["♐ (no name)"], "BRILL": ["BRILL", "BRILL 50000 on"], "BRILL 49999, the long video": ["BRILL 49999 (long)"], "SQEN and RESQEN": ["SQEN", "RESQEN"],
  "Ten numbered videos of July 2016": ["Numbered, 2016"], "The 10 April series": ["10 April 2016"], "SECOND": ["SECOND, first run", "SECOND, second run"], "N* BRILL": ["N* BRILL"]}
KINDS = ["Voice", "Handshake", "Computer file", "Text", "Music", "DEPTH recording", "Other speech", "Replayed samples", "Static", "Silence", "Unidentified"]
E = []
for r in open(O + "table.html", encoding="utf-8").read().split("<tr>")[2:]:
    name = html.unescape(re.sub("<[^>]+>", "", re.search(r'<th scope="row">(.*?)</th>', r)[1])); g = lambda k: html.unescape(re.sub("<[^>]+>", "", re.search(rf'data-k="{k}"[^>]*>(.*?)</td>', r)[1]))
    S = when(SPECIAL.get(name) or (["FEND"] if name.startswith("FEND") else [name])); E.append((name, g("channel"), [k for k in g("kind").split("; ") if k != "Not held"], min(a for a, b in S), max(b for a, b in S), S))
assert len(E) == 92
year = lambda t: D.datetime.fromtimestamp(t, D.timezone.utc).year; col = lambda t: min(year(t), 2018)
cnt = {k: collections.Counter(col(a) for _, _, ks, a, _, _ in E if k in ks) for k in KINDS}
out = ["Entries by kind and by the year of the first upload", "kind | 2015 | 2016 | 2017 | 2018 to 2020 | together"] + [f"{k} | " + " | ".join(str(cnt[k][y]) for y in (2015, 2016, 2017, 2018)) + f" | {sum(cnt[k].values())}" for k in KINDS]
out += ["all entries | " + " | ".join(str(sum(col(a) == y for *_, a, _, _ in E)) for y in (2015, 2016, 2017, 2018)) + f" | {len(E)}", "", "first and last upload of each kind; the last on a channel accepted as genuine"]
day = lambda t: f"{D.datetime.fromtimestamp(t, D.timezone.utc):%Y-%m-%d}"
for k in KINDS:
    L = [e for e in E if k in e[2]]; G = [e for e in L if "disputed" not in e[1]]; f, l, q = min(L, key=lambda e: e[3]), max(L, key=lambda e: e[4]), max(G, key=lambda e: e[4]); out.append(f"{k}: {day(f[3])} {f[0]}; {day(l[4])} {l[0]}; accepted: {day(q[4])} {q[0]}; disputed entries {len(L) - len(G)}")
open(O + "overtime.txt", "w", encoding="utf-8").write("\n".join(out) + "\n"); print("\n".join(out))
plt.rcParams["font.family"] = ["Noto Sans", "DejaVu Sans"]; plt.rcParams["font.size"] = 25
fig = plt.figure(figsize=(10, 9.4)); ax = fig.add_axes([.335, .13, .645, .85]); X = lambda t: year(t) + (t - D.datetime(year(t), 1, 1, tzinfo=D.timezone.utc).timestamp()) / 31557600
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
for i, k in enumerate(KINDS):
    if i % 2: ax.axhspan(i - .5, i + .5, color="#17171a", lw=0)
    for n, c, ks, _, _, S in E:
        if k in ks:
            disputed = "disputed" in c; w = .03
            for x, z in [(X(a), X(b)) for a, b in S]: ax.fill_betweenx([i - .3, i + .3], x - w / 2, max(z, x) + w / 2, facecolor=ORANGE if disputed else BLUE, alpha=.75, lw=0)
ax.set_ylim(len(KINDS) - .5, -.5); ax.set_xlim(2015.15, 2020.3); ax.set_yticks(range(len(KINDS)), KINDS); ax.set_xticks([2016, 2017, 2018, 2019, 2020]); ax.tick_params(length=0, colors=INK); ax.grid(axis="x", color="#3a3a3f", lw=1.5); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
fig.text(.14, .025, "■ accepted channels", color=BLUE); fig.text(.56, .025, "■ disputed accounts", color=ORANGE)
fig.savefig(O + "overtime.png", dpi=100, facecolor=BG)
