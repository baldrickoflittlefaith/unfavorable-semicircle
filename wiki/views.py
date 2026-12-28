"""The timeline and the wall of clips: what build.py puts on their pages. viewer/timeline.py makes the data they draw. b is the running build."""
import datetime as D, html, json, re

import videolist

# The dates that get a name on the timeline: (name, from, to), UTC. The text of each comes from pages/start/timeline.md.
MAIN = {
    "2015-04-22": ("First pause begins", "2015-04-22", "2015-04-23"),
    "2016-02-25": ("First channel suspended", "2016-02-25T15:49:48", "2016-02-25T18:54"),
    "2017-09-15": ("Accounts closed", "2017-09-15", "2017-09-16"),
    "2019-03-28": ("List of real accounts", "2019-03-27T14:28:19", "2019-03-28T20:33:37"),
    "2022-06-09": ("The 2022 answers", "2022-06-09", "2022-06-10"),
}
LANES = {"first": "First channel", "second": "Second channel", "twitter": "Twitter", "stabilitory-newing": "Stabilitory Newing", "ot": "OT channel", "twitter2": "Twitter, second account (disputed)", "third": "Third channel (disputed)"}
utc = lambda s: int(D.datetime.fromisoformat(s).replace(tzinfo=D.timezone.utc).timestamp())


def data(b, name):
    f = b.ROOT / "viewer/timeline" / name
    if not f.exists():
        b.problems.append(f"{name} is missing: run nice python3 viewer/{'wall' if name == 'wall-more.json' else 'timeline'}.py")
        return None
    return f


def parts(b, names):
    """Each series of short clips -> its parts -> the address of the part's list."""
    out = {}
    for name in names:
        if queue := (b.picker(name)[0] or ("",))[0]:
            rows = json.loads(html.unescape(re.search(r'data-parts="([^"]+)"', queue)[1]))
            out[name] = {re.search(r"/series/" + re.escape(name) + r"-?([^/]*)\.json", r[1])[1]: r[1] for r in rows}
    return out


MONTHS = "January February March April May June July August September October November December".split()
KINDS = {"videos": "Named videos", "uploads": "Series: beginnings, pauses and ends", "accounts": "The accounts", "community": "The community and the press", "project": "This project"}   # whose events they are. A line of the Timeline page that begins with "Video:", "Upload:", "Community:" or "This project:" is of that kind, any other of the accounts. The viewer counts videos and uploads as events of the accounts
DATED = r"- \*\*([\d-]+)(?: to ([\d-]+))?\*\* (?:(Video|Upload|Community|This project): )?(.+)"


def dated(b, text):
    """Every dated line of the Timeline page: its place in the text, first and last day, the date in words, its address on the page, its kind and its text."""
    out, year, seen = [], None, {}
    whole = lambda d: [int(x) for x in (d if re.match(r"\d{4}", d) else f"{year}-{d}").split("-")]
    words = lambda d, full: " ".join([MONTHS[d[1] - 1]] + ([str(d[2]) + "," * full] if len(d) > 2 else []) + ([str(d[0])] if full else []))
    for n, line in enumerate(text.splitlines()):
        if m := re.match(r"## (\d{4})", line):
            year = m[1]
        elif line.startswith("## "):
            year = None
        elif year and (m := re.match(DATED, line)):
            lo, hi = whole(m[1]), whole(m[2] or m[1]); id = "-".join(f"{x:02}" for x in lo); seen[id] = seen.get(id, 0) + 1
            begin = D.date(*lo, *[1] * (3 - len(lo))); end = D.date(*hi) + D.timedelta(1) if len(hi) > 2 else D.date(hi[0] + hi[1] // 12, hi[1] % 12 + 1, 1)
            said = lambda full: words(lo, full) + (f" to {words(hi, True)}" if hi != lo else "")
            out.append(dict(line=n, begin=begin, end=end, words=said(True), short=said(len(m[1]) == 7), id=id if seen[id] == 1 else f"{id}-{seen[id]}", kind={"Video": "videos", "Upload": "uploads", "Community": "community", "This project": "project"}.get(m[3], "accounts"), text=m[4]))
        elif year and line.startswith("- "):
            b.problems.append(f"timeline.md: no date can be read from {line[:60]}")
    return out


def events(b):
    """The dated lines of the Timeline page, for the viewer."""
    out = []
    for e in dated(b, b.pages["timeline"]["body"]):
        day = str(e["begin"]); name, lo, hi = MAIN.get(day, (None, day, None))
        kind = "accounts" if e["kind"] in ("videos", "uploads") else e["kind"]
        first = name and kind == "accounts" and not any(o.get("main") == name for o in out)
        out.append({"id": e["id"], "kind": kind, "when": e["words"], "from": utc(lo if first else day), "to": utc(hi) if first else utc(str(e["end"])), "html": b.outside(b.inline(b.wikilinks(e["text"], "timeline.md")))} | ({"main": name} if first else {}))
    for name, *_ in MAIN.values():
        if not any(o.get("main") == name for o in out):
            b.problems.append(f"views.py: timeline.md has no line for {name}")
    return out


def dates(b, text):
    """The Timeline page itself: each date leads to its place in the viewer, and the kinds of event can be hidden without a script (assets/timeline.css). Uploads are hidden until their box is checked; one that an address leads to is shown."""
    lines, every = text.splitlines(), dated(b, text)
    for e in every:
        who = f'<span class="t-who" data-kind="{e["kind"]}">{"Community" if e["kind"] == "community" else "This project"}:</span> ' if e["kind"] in ("community", "project") else f'<span data-kind="{e["kind"]}"></span>'
        lines[e["line"]] = f'- <a class="t-day" id="{e["id"]}" href="/wiki/timeline-viewer#event={e["id"]}" title="Show in the timeline viewer">{e["short"]}</a> {who}{e["text"]}'
    count = lambda k: sum(e["kind"] == k for e in every)
    pick = "".join(f'<label><input type="checkbox" id="show-{k}"{"" if k == "uploads" else " checked"}> {n} <small>{count(k)}</small></label>' for k, n in KINDS.items())
    at = next(i for i, l in enumerate(lines) if re.match(r"## \d{4}", l))
    lines[at:at] = [b.assets("timeline")[0], f'<div class="t-links t-kinds t-page" role="group" aria-label="Events to show"><span class="dim">Show:</span>{pick}</div>', ""]
    return "\n".join(lines) + "\n"


def timeline(b):
    if not (f := data(b, "uploads.json")) or not (raw := data(b, "uploads.bin")):
        return ""
    series = json.loads(f.read_text(encoding="utf-8"))
    for s in series:
        if s["page"] not in b.pages:
            b.problems.append(f"viewer/timeline.py: no page called {s['page']}")
    out = b.SITE / "timeline.json"
    out.write_text(json.dumps(dict(series=series, events=events(b), parts=parts(b, dict.fromkeys(s["clips"][0] for s in series if s.get("clips"))), titles={s["page"]: b.pages[s["page"]]["title"] for s in series if s["page"] in b.pages}), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    known = {s["id"]: {t: how for _, t, how, _ in ups} for s, ups in videolist.uploads(b.ROOT)}   # a time that is only a day, or spaced evenly between others, is shown as a date
    when = lambda s, t: D.datetime.fromtimestamp(t, D.timezone.utc).strftime("%Y-%m-%d" if known[s["id"]].get(t) in ("day", "between") else "%Y-%m-%d %H:%M")
    rows = "".join(f'<tr><td><a href="/wiki/{s["page"]}">{b.esc(s["name"])}</a></td><td>{LANES[s["lane"]]}</td><td>{s["n"]:,}</td><td>{s["held"]:,}</td><td>{when(s, s["first"])}</td><td>{when(s, s["last"])}</td></tr>' for s in series)
    css, js = b.assets("timeline")
    return (f'{css}<div class="timeline" data-list="{b.publish("/wiki/timeline.json", out)}" data-uploads="{b.publish("/wiki/uploads.bin", raw, "application/octet-stream")}"><p>Loading. The drawing needs JavaScript; the table below does not.</p></div>'
            f'<details><summary>The same series as a table</summary><table><thead><tr><th>Series</th><th>Channel</th><th>Numbers</th><th>Held as separate videos</th><th>First, UTC</th><th>Last, UTC</th></tr></thead><tbody>{rows}</tbody></table></details>{js}')


def wall(b):
    if not (f := data(b, "wall.json")) or not (raw := data(b, "wall.rgb")):
        return ""
    walls = json.loads(f.read_text())
    for w in walls:   # the calculated characters, shown for clips that are not held. Those of 10 April are the first of NIL
        if said := b.calculated("nil" if w["id"] == "april-10" else w["id"]):
            w["said"] = said
    more = {}   # what viewer/wall.py knows beside the colours. Without it the wall still works, with less to say about a clip
    if f := data(b, "wall-more.json"):
        about = json.loads(f.read_text()); folder = f.parent
        for w in walls:
            w |= about.get(w["id"], {})
            if w.get("ids"):
                w["ids"] = b.publish(f"/wiki/wall-ids/{w['id']}.txt", folder / "wall-ids" / f"{w['id']}.txt", "text/plain; charset=utf-8")
        more = {k: b.publish(f"/wiki/wall-{k}.bin", folder / f"wall-{k}.bin", "application/octet-stream") for k in ("times", "dots", "made")}
    out = b.SITE / "wall.json"
    out.write_text(json.dumps(dict(walls=walls, more=more, parts=parts(b, dict.fromkeys(w["clips"][0] for w in walls))), separators=(",", ":")), encoding="utf-8")
    css, js = b.assets("clipwall")
    return (f'{css}<div class="clipwall" data-list="{b.publish("/wiki/wall.json", out)}" data-colours="{b.publish("/wiki/wall.rgb", raw, "application/octet-stream")}"><p>Loading. The wall needs JavaScript. Without it, the clips can be played from the lists on '
            f'<a href="/wiki/original-series">The original series</a>, <a href="/wiki/brill">BRILL</a> and the pages about <a href="/wiki/twitter">Twitter</a>.</p></div>{js}')
