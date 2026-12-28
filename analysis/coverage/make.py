"""Makes the grid, the counts and the lists of the page "What was tried on what" from the four hand-kept tables beside it. Run from the project folder after every change:
python3 analysis/coverage/make.py
coverage.tsv    one row for each pair of video and technique that has evidence: state, the part that was covered, the tests (page#heading, several with "; "), and the limit or the find in a few words
techniques.tsv  the techniques. needs says what a video must have for the technique to apply ("|" means or)
videos.tsv      the videos and series, in the order of analysis/compared-page/series.csv, and what each has
promising.tsv   the pairs that should be tried first, best first
Written: table.html, counts.txt, and the marked blocks in wiki/pages/research/coverage.md. A pair without a row is "not tried", or "does not apply" if the video lacks what the technique needs.
Names of videos, techniques, pages and headings that do not exist are printed as WARNING, and the program ends with an error."""
import csv, collections, html, json, re, sys
from pathlib import Path
from markdown.extensions.toc import slugify, unique
HERE = Path(__file__).parent; ROOT = HERE.parent.parent; PAGES = ROOT / "wiki/pages"; PAGE = PAGES / "research/coverage.md"
STATES = ("found", "nothing found", "undecided", "not tried", "does not apply")
# one box above the table for each group of techniques.tsv. wiki/assets/compared.js reads them from data-groups
BOX = {"Picture": "picture", "3D shape": "shape", "Sound": "sound", "Speech and text in the sound": "speech", "Computer files as sound": "files", "Order and numbers": "order", "Comparison between videos": "between"}
warned = []; warn = lambda *a: (warned.append(a), print("WARNING:", *a))
sys.path.insert(0, str(ROOT / "tools"))
import american   # the tables keep the words of the records; the page shows them in American spelling
shown = lambda t: american.convert(t, lambda *_: None, own=True) if t else t
read = lambda f: [{k: v if k in ("id", "technique", "tests", "needs", "page", "has", "state") else shown(v) for k, v in r.items()} for r in csv.DictReader(open(HERE / f, encoding="utf-8"), delimiter="\t")]
esc = lambda s: html.escape(s, quote=True)

techniques, videos, cells, promising = (read(f + ".tsv") for f in ("techniques", "videos", "coverage", "promising"))
T = {t["id"]: t for t in techniques}; V = {v["video"]: v for v in videos}
files = {f.stem: f for f in PAGES.rglob("*.md")}; found = {}
def anchors(page):
    """Every heading of a page as the builder names it, and the marks set by hand."""
    if page not in found:
        text = re.sub(r"^```.*?^```", "", files[page].read_text(encoding="utf-8"), flags=re.S | re.M); used = set()
        for h in re.findall(r"^#{2,3} (.+)$", text, re.M):
            h = re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]|\[([^]]*)\]\([^)]*\)", lambda m: m[1] or m[2] or "", h)
            unique(slugify(html.unescape(re.sub(r"<[^>]+>|[`*]", "", h)).strip(), "-"), used)
        found[page] = used | set(re.findall(r'id="([^"]+)"', text))
    return found[page]
def test(t, where):
    page, _, at = t.partition("#")
    if page not in files: warn("unknown page", t, "in", where)
    elif at and at not in anchors(page): warn("unknown test", t, "in", where)

series = [shown(r["name"]) for r in csv.DictReader(open(ROOT / "analysis/compared-page/series.csv", encoding="utf-8"))]
if series != list(V): warn("videos.tsv and series.csv differ:", sorted(set(series) ^ set(V)) or "order")
for v in videos:
    if v["page"] not in files: warn("unknown page", v["page"], "of", v["video"])
for t in techniques:
    if t["group"] not in BOX: warn("unknown group", t["group"])
C = {}
for c in cells:
    key = (c["video"], c["technique"]); where = " / ".join(key)
    if key in C: warn("two rows for", where)
    if c["video"] not in V: warn("unknown video", where); continue
    if c["technique"] not in T: warn("unknown technique", where); continue
    if c["state"] not in STATES[:3]: warn("unknown state", c["state"], "in", where)
    if not c["tests"]: warn("no test for", where)
    if c["state"] == "nothing found" and not c["note"]: warn("nothing found without a limit:", where)
    for t in filter(None, c["tests"].split("; ")): test(t, where)
    C[key] = c
def state(v, t):
    if (v, t) in C: return C[v, t]["state"]
    has = set(V[v]["has"].split())
    return "not tried" if has & set(T[t]["needs"].split("|")) else "does not apply"
first = {}
for p in promising:
    for v in p["videos"].split("; "):
        if v not in V or p["technique"] not in T: warn("unknown pair in promising.tsv:", v, p["technique"]); continue
        if state(v, p["technique"]) != "not tried" and not p["also"]: warn("promising.tsv names a pair that is no longer untried:", v, p["technique"], state(v, p["technique"]))
    first.setdefault(p["technique"], []).append(p)

best = [p for p in promising if p["technique"] in T and any(v in V and state(v, p["technique"]) == "not tried" or p["also"] for v in p["videos"].split("; "))][:20]

# counts
count = collections.Counter(state(v, t) for v in V for t in T); total = len(V) * len(T); by = {t: collections.Counter(state(v, t) for v in V) for t in T}
lines = [f"{len(V)} videos and series x {len(T)} techniques = {total:,} pairs"] + [f"{s}: {count[s]:,}" for s in STATES] + ["", "technique\t" + "\t".join(STATES)] + ["\t".join([T[t]["name"], *(str(by[t][s]) for s in STATES)]) for t in T]
lines += ["", "video\t" + "\t".join(STATES)] + ["\t".join([v, *(str(n[s]) for s in STATES)]) for v in V for n in [collections.Counter(state(v, t) for t in T)]]
(HERE / "counts.txt").write_text("\n".join(lines) + "\n", encoding="utf-8"); print("\n".join(lines[:6]))

# the grid, which wiki/assets/compared.js sorts and filters, and under it one folded list for each video and one for each technique. A cell links to its line in the list of its video
heads = {}
def link_to(t):
    """A link to a test, with the title of its entry."""
    if t not in heads:
        page, _, at = t.partition("#"); heads[t] = page
        if page in files:
            text = files[page].read_text(encoding="utf-8"); heads[t] = re.search(r"^title: *(.+)$", text, re.M)[1].strip('"')
            for h in re.findall(r"^#{2,3} (.+)$", text, re.M):
                old = re.findall(r'id="([^"]+)"', h); h = re.sub(r"<[^>]+>|`", "", h).strip()   # a heading may keep an earlier address behind it
                if at and (at in old or slugify(h, "-") == at): heads[t] = h
    return f'<a href="/wiki/{t}">{esc(heads[t])}</a>'
short = {"found": "f", "nothing found": "n", "undecided": "u", "not tried": "o"}; cap = lambda s: s[0].upper() + s[1:]
VI = {v: i for i, v in enumerate(V)}; TI = {t: i for i, t in enumerate(T)}
limit = {t: collections.Counter((c["note"], c["tests"]) for (v, u), c in C.items() if u == t and c["state"] == "nothing found").most_common(1) for t in T}
limit = {t: x[0][0] if x and x[0][1] > 2 else ("", "") for t, x in limit.items()}   # the limit and the tests that most cells of a technique share are told once, with the technique
def cell(v, t):
    s = state(v, t)
    if s == "does not apply": return "<td></td>"
    if s == "not tried" and (v, t) in mark: return f'<td class="o p"><a href=#first-{mark[v, t]}>{s}</a></td>'
    return f"<td class={short[s]}><a href=#{f'v{VI[v]}-{TI[t]}' if (v, t) in C else f't{TI[t]}'}>{s}</a></td>"
mark = {(v, p["technique"]): i for i, p in reversed(list(enumerate(best, 1))) for v in p["videos"].split("; ")}   # the pairs to try first have a sign of their own
page = ["<style>" + (HERE / "grid.css").read_text(encoding="utf-8").strip() + "</style>",
    '<ul class="legend" aria-label="Signs in the table">' + "".join(f'<li><span class="{c}" aria-hidden="true"></span>{w}</li>' for c, w in (("f", f"found ({count['found']:,})"), ("u", f"undecided ({count['undecided']:,})"), ("n", f"nothing found ({count['nothing found']:,})"), ("o", f"not tried ({count['not tried']:,})"), ("o p", f"not tried, and among the first to try ({sum(state(*k) == 'not tried' for k in mark)} of these)"), ("e", f"empty: does not apply ({count['does not apply']:,})"))) + "</ul>",
    f'<div class="compared" id="compared" data-lists data-on="picture shape|picture" data-empty="does not apply" data-groups="{esc(json.dumps({BOX[g]: g for g in BOX}))}"><table><thead><tr><th scope="col" data-k="name" data-g="" data-t="text">Video or series</th>' + "".join(f'<th scope="col" data-k="{t}" data-g="{BOX[d["group"]]}" data-t="pick">{esc(d["name"])}</th>' for t, d in T.items()) + "</tr></thead><tbody>"]
page += [f'<tr><th scope="row"><a href="#v{VI[v]}">{esc(v)}</a></th>' + "".join(cell(v, t) for t in T) + "</tr>" for v in V] + ["</tbody></table></div>"]
page += ['<h2 id="one-video">One video at a time</h2>', '<p>Where a technique found nothing with its usual limit, only its name is given. It links to the limit and the tests, which are stated once for each technique.</p>', f'<details class="data lists"><summary>All {len(V)} videos and series</summary>']
for v in V:
    n = collections.Counter(state(v, t) for t in T)
    page.append(f'<details class="data" id="v{VI[v]}"><summary>{esc(v)} <small>{n["found"]} found, {n["undecided"]} undecided, {n["nothing found"]} nothing, {n["not tried"]} not tried</small></summary><p><a href="/wiki/{V[v]["page"]}">The page about this video or series</a></p>')
    for s in ("found", "undecided", "nothing found"):
        lines, plain = [], []
        for t in T:
            if state(v, t) != s: continue
            c = C[v, t]; at = f"v{VI[v]}-{TI[t]}"
            if s == "nothing found" and (c["note"], c["tests"]) == limit[t]: plain.append(f'<span id="{at}"><a href="#t{TI[t]}">{esc(T[t]["name"])}</a>{" (" + esc(c["part"]) + ")" if c["part"] else ""}</span>'); continue
            lines.append(f'<li id="{at}"><b>{esc(T[t]["name"])}</b>. <span class="d">' + (f'Covered: {esc(c["part"])}. ' if c["part"] else "") + (esc(c["note"]) + ". " if c["note"] else "") + "<small>" + "; ".join(link_to(x) for x in c["tests"].split("; ")) + "</small></span></li>")
        if lines: page.append(f"<p><b>{cap(s)}</b></p><ul>" + "".join(lines) + "</ul>")
        if plain: page.append(f"<p><b>{cap(s)}, with the usual limit:</b> " + "; ".join(plain) + ".</p>")
    left = [T[t]["name"] for t in T if state(v, t) == "not tried"]
    if left: page.append("<p><b>Not tried:</b> " + esc("; ".join(left)) + ".</p>")
    page.append("</details>")
page += ["</details>", '<h2 id="one-technique">One technique at a time</h2>', f'<details class="data lists"><summary>All {len(T)} techniques</summary>']
for t, d in T.items():
    names = lambda s, linked: ", ".join(f"<a href=#v{VI[v]}-{TI[t]}>{esc(v)}</a>" if linked else esc(v) for v in V if state(v, t) == s)
    page.append(f'<details class="data" id="t{TI[t]}"><summary>{esc(d["name"])} <small>{by[t]["found"]} found, {by[t]["undecided"]} undecided, {by[t]["nothing found"]} nothing, {by[t]["not tried"]} not tried</small></summary><p>{esc(d["about"])}</p>' + (f"<p class=limit><b>Usual limit of a search that found nothing:</b> {esc(limit[t][0])}. <small>{'; '.join(link_to(x) for x in limit[t][1].split('; '))}</small></p>" if limit[t][0] else "")
        + (f'<p class=wait><b>Why the pairs that were not tried can wait:</b> {esc(d["why the rest can wait"])}</p>' if d["why the rest can wait"] and by[t]["not tried"] else "")
        + "".join(f"<p><b>{cap(s)}:</b> {names(s, s != 'not tried')}.</p>" for s in ("found", "undecided", "nothing found", "not tried") if by[t][s]) + "</details>")
page.append("</details>")
(HERE / "table.html").write_text("\n".join(page) + "\n", encoding="utf-8")

# the blocks in the article
def block(name, text):
    global article
    article, n = re.subn(rf"(<!-- {name}: written by analysis/coverage/make.py -->\n).*?(<!-- end of {name} -->)", lambda m: m[1] + "\n" + text + "\n\n" + m[2], article, flags=re.S)
    if n != 1: warn(f"coverage.md has no block {name}")
say = {"found": "The technique brought something to light", "nothing found": "It was tried and showed nothing, within the limit stated in its card", "undecided": "It was tried, and the result does not settle the question", "not tried": "No test is recorded, although the video has what the technique needs", "does not apply": "The video lacks what the technique needs, such as a sound"}
link = lambda v: f"[[{V[v]['page']}|{v}]]"
article = PAGE.read_text(encoding="utf-8") if PAGE.is_file() else ""
block("counts", "| State | Pairs | Meaning |\n| --- | ---: | --- |\n" + "\n".join(f"| {s[0].upper() + s[1:]} | {count[s]:,} | {say[s]} |" for s in STATES) + f"\n\nThe table has {len(V)} rows and {len(T)} techniques, which makes {total:,} pairs.")
if f"One table of {len(V)} videos and series against {len(T)} techniques" not in article or f"the {len(T)} techniques" not in article: warn("the header of coverage.md gives other numbers of videos or techniques")
block("first", "\n".join(f'{i}. <span id="first-{i}"></span>**{T[p["technique"]]["name"]}: {", ".join(map(link, p["videos"].split("; ")))}**{" (" + p["also"] + ")" if p["also"] else ""}. {p["reason"]}. *Proposed test:* {p["settle"][0].lower() + p["settle"][1:]}.' for i, p in enumerate(best, 1)))
out = []
for g in dict.fromkeys(t["group"] for t in techniques):
    mine = [t for t in T if T[t]["group"] == g]; n = sum(by[t]["not tried"] for t in mine)
    if not n: out.append(f"Nothing is left in the group \"{g}\".\n"); continue
    out.append(f'<details class="data whole" markdown="1"><summary>{g}: {n:,} pairs in {sum(by[t]["not tried"] > 0 for t in mine)} techniques</summary>\n')
    for t in mine:
        left = [v for v in V if state(v, t) == "not tried"]
        if not left: continue
        out.append(f'**{T[t]["name"]}**, {len(left)} not tried.\n'); named = set()
        for p in first.get(t, []):
            vs = [v for v in p["videos"].split("; ") if v in left]
            if vs: named |= set(vs); out.append(f'- {", ".join(map(link, vs))}: {p["reason"][0].lower() + p["reason"][1:] if p["reason"].split()[0] in ("The", "Their", "It", "Its", "In", "Only", "Several", "They", "Up", "Bursts") else p["reason"]}.')
        rest = [v for v in left if v not in named]
        if rest: out.append(f'- {"The others: " if named else ""}{", ".join(rest)}.' + (f' {T[t]["why the rest can wait"]}' if T[t]["why the rest can wait"] else ""))
        out.append("")
    out.append("</details>\n")
block("never tried", "\n".join(out).rstrip())
if article: PAGE.write_text(article, encoding="utf-8")
print(f"{len(cells):,} rows, {len(warned)} warnings"); sys.exit(bool(warned))
