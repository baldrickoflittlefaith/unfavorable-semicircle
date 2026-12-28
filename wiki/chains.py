"""The tables of proofs.md, "From each claim to its proof", and the word "Proof" beside each finding, for build.py.

analysis/proof-chains/claims.tsv   the claims and the names of their steps. Made by analysis/proof-chains/make.py, which says how to add one
checks/PAGE/checks.tsv             command, time, expected result and control of a step, read here, so that they stand in one place only
"""
import csv, html, re
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAIMS = ROOT / "analysis/proof-chains/claims.tsv"
GROUPS = (("findings", "Texts, letters, accounts, lost videos and files"), ("findings-pictures", "Pictures and shapes"), ("findings-sound", "Sounds and the files in them"))
FILMS = {"read_text.py DIFF": "DIFF", "read_text.py PORT": "PORT", "read_text.py marks": "RUN, NODE", "fresh.py": "LOCK", "lock_icon.py": "LOCK", "one_recording.py, its third result": "♐100453", "azo": "AZO 0 to 4", "harvest-sound": "HARVEST"}   # the videos of a step that stands on a page: by its program or its page, otherwise the title of the page
STATES = {"complete": "", "other file": "Needs a file or program of another maker", "in part": "Not covered: "}


def plain(cell):
    """The letters and figures of a cell, so that marks, links and spaces make no difference."""
    return re.sub(r"\W+", "", html.unescape(re.sub(r"<[^>]+>", "", cell)).lower())


@cache
def claims():
    with CLAIMS.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    for r in rows:
        r["id"] = "chain-" + (r["number"] or "-".join(re.findall(r"[a-z0-9]+", r["claim"].lower())[:6]))
    return rows


@cache
def programs(page):
    f = ROOT / "checks" / page / "checks.tsv"
    return list(csv.DictReader(f.open(encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE)) if f.is_file() else []


def steps(b, r, shown):
    """(the videos, the steps as list items) of one claim. shown: which claim described a step first. There it stands in full, and later claims lead to it."""
    films, items = [], []
    def item(key, link, time, rest):
        first = shown.setdefault(key, r["id"])
        items.append(f'<li>{link} ({time}){f". {rest}" if first == r["id"] else f""", <a href="#{first}">described here</a>"""}</li>')
    for step in filter(None, r["steps"].split("; ")):
        if step[0] == "@":   # a program that stands on a page
            at, program, time, look = (x.strip() for x in step[1:].split("|", 3))
            page = at.partition("#")[0]
            if page not in b.pages:
                b.problems.append(f"claims.tsv, {r['id']}: no page {page}")
            films.append(FILMS.get(program) or FILMS.get(page) or b.pages[page]["title"])
            item(step, f'<a href="/wiki/{at.rstrip("#")}">{b.esc(program)}</a>', b.esc(time), b.esc(look) + ".")
            continue
        at, _, words = step.partition("~")
        page, _, program = at.partition("/")
        found = [c for c in programs(page) if Path(c["file"]).name == program and c["shows"].find(words) >= 0]
        if not found:
            b.problems.append(f"claims.tsv, {r['id']}: checks/{page}/checks.tsv has no row for {step.partition('/')[2]}")
            continue
        c = found[0]
        films += [v.strip() for v in c["videos"].split(";") if v.strip().lower() not in ("", "-", "none")]
        time = f'{c["seconds"]} s' if c["seconds"] else "time not measured"
        text = lambda k: b.inline(c[k].rstrip(".").replace("this page", f"the page [[{page}]]"))   # in the box of a page "this page" is right, and here it is not
        item((program, c["expected"], c["control"]), f'<a href="/wiki/{page}#check-this-page">{b.esc(program)}</a>', time, f'{text("expected")}. <span class="dim">Control: {text("control")}.</span>')
    films = list(dict.fromkeys("the video ♐" if v == "♐.mp4" else re.sub(r"^\W+|(-[\w-]{11})?\.(webm|mp4|mkv)$", "", v).split(", fetched")[0].partition(" (")[0] for v in films))   # the title only; the box on the page has the file names
    if len(films) > 4:
        films = films[:2] + [f"{len(films) - 2} more"]
    return ", ".join(map(b.esc, films)) or "no video", "".join(items)


def starts(r):
    """The line under a chain: which files it begins with, and what a reader cannot derive from them. Both come from
    checks.tsv and claims.tsv: a helper file from the project's own folders is a list or picture that comes with the programs."""
    public, own = [], []
    for step in filter(None, r["steps"].split("; ")):
        if step[0] == "@":
            continue
        at, _, words = step.partition("~")
        page, _, program = at.partition("/")
        for c in programs(page):
            if Path(c["file"]).name != program or words not in c["shows"]:
                continue
            for x in filter(None, (x.strip() for x in c["other_inputs"].split(";"))):
                name = x.partition(" (")[0].rpartition("/")[2]
                if name not in ("", "-", "none") and not name.endswith((".py", ".sh", ".c")) and "(written by" not in x:
                    (public if "http" in x or "community wiki" in x or x.startswith("/sources/") else own).append(name)
            break
    return list(dict.fromkeys(public)), list(dict.fromkeys(own))


def table(b, state):
    """All claims that have a step (state "steps"), or all that have none ("open"), folded by subject. "moved": only the addresses, for repeat.md, where the tables stood before."""
    if state == "moved":
        return "\n<p>" + "".join(f'<span id="{r["id"]}"></span>' for r in claims()) + 'The proof of each finding, with its programs in their order, is on <a href="/wiki/proofs">a page of its own</a>.</p>\n'
    out, shown = [], {}
    for page, title in GROUPS:
        rows = [r for r in claims() if r["page"] == page and (r["state"] == "open") == (state == "open")]
        if not rows:
            continue
        bodies = {}
        for r in rows:
            body = ""
            first = f'<tr id="{r["id"]}"><td><a href="/wiki/{page}">{b.esc(r["claim"])}</a></td>'
            if state == "open":
                log = f'<a href="/wiki/{r["test"]}">Test log</a>' if r["test"] and r["test"].partition("#")[0] in b.pages else "Not logged by itself"
                body += f'{first}<td data-h="Method and results">{log}</td><td data-h="What is missing">{b.inline(r["missing"])}</td></tr>'
            else:
                films, items = steps(b, r, shown)
                public, own = starts(r)
                code = lambda names: ", ".join(f"<code>{b.esc(x)}</code>" for x in names)
                begins = "Starts from: " + "; ".join(filter(None, (films, code(public) and "public files " + code(public)))) + "."
                trust = [f"{code(own)}, which {'come' if len(own) > 1 else 'comes'} with the programs"] if own else []   # the values that every program states as given are named once, above the tables
                needs = r["state"] == "other file" and r["missing"].startswith("Needs ")   # says which file, in place of the general words
                if r["state"] in ("complete", "other file") and r["missing"] and not needs:   # what no program shows, although the chain has no gap
                    trust.append(b.inline(r["missing"]))
                trust = f"Taken on trust: {'. Also: '.join(trust)}." if trust else ""
                left = r["missing"] if needs else STATES[r["state"]] + (r["missing"] if r["state"] == "in part" else "")
                body += f'{first[:-5]}<p class="dim">{begins} {trust}</p></td><td><ol>{items}</ol>{f"<p>{b.inline(left)}.</p>" if left else ""}</td></tr>'
            bodies.setdefault(r["subject"] if state != "open" else title, []).append(body)
        head = ("Claim", "Method and results", "What is missing") if state == "open" else ("Claim", "Programs in their order, what to look for, and the control")
        if state != "open":
            out.append(f'<p id="chains-{page}"><strong>{title}</strong></p>')
        for subject, mine in bodies.items():
            count = f'{len(mine)} claim{"s" if len(mine) > 1 else ""}'
            out.append(f'<details class="data whole"><summary>{b.esc(html.unescape(subject))}: {count}{" without a complete chain" if state == "open" else ""}</summary><table class="stack laid"><thead><tr>{"".join(f'<th style="width:{w}%">{h}</th>' for h, w in zip(head, (46, 14, 40) if state == "open" else (38, 62)))}</tr></thead><tbody>{"".join(mine)}</tbody></table></details>')
    return "\n" + "\n".join(out) + "\n"


def marks(b, p, body):
    """On the pages of findings: a link from each proven or very likely row to its chain."""
    mine = {plain(r["claim"]): r for r in claims() if r["page"] == p["slug"]}
    if not mine:
        return body
    seen = set()
    def mark(m):
        key = plain(m[1])
        if key not in mine:
            return m[0]
        seen.add(key)
        r = mine[key]
        word = "Proof" if r["state"] in ("complete", "other file") else "Proof, in part" if r["state"] == "in part" else "Proof: not yet repeatable"
        return f'<tr>\n<td>{m[1]} <a class="dim" href="/wiki/proofs#{r["id"]}">{word}</a></td>'
    body = re.sub(r"<tr>\s*<td>(.*?)</td>", mark, body, flags=re.S)
    if lost := [mine[k] for k in mine if k not in seen]:
        b.problems.append(f'{p["file"].name}: {len(lost)} findings differ from analysis/proof-chains/claims.tsv, the first: {lost[0]["claim"][:60]}. Run: python3 -B analysis/proof-chains/make.py')
    return body

