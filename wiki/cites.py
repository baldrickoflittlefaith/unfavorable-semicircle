"""Citations and the box "Check this page", for build.py and tools/cite.py. STYLE.md has the rules for page writers.

wiki/cites/PAGE.yaml     the citations of a page. In the text, [@3] is the citation PAGE-3, and [@holdout-3] one of another page
checks/PAGE/checks.tsv   the programs with which a reader can check the page
wiki/repository.yaml     where the public code stands
"""
import ast, csv, datetime, hashlib, io, re, subprocess, zipfile
from collections import Counter
from functools import cache
from pathlib import Path
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parent.parent
KEPT, CHECKS = ROOT / "wiki/cites", ROOT / "checks"
COLUMNS = "file shows anchor videos other_inputs command expected control seconds megabytes inputs_sha256".split()
MAY_BE_EMPTY = {"other_inputs", "seconds", "megabytes"}   # the box says that time and memory were not measured
ARCHIVES = {"2019": "https://archive.org/download/unfavorablesemicircle_201912/", "2023": "https://archive.org/download/unfavorable-semicircle-archive/Unfavorable%20Semicircle%20Archive.rar/"}   # as in analysis/repeat/files.tsv. The second is one large packed file, from which the Internet Archive hands out single files
PACKAGES = {"numpy": "numpy", "PIL": "Pillow", "torch": "torch", "transformers": "transformers"}   # name in a program -> name by which it is installed
ADDRESS = r"https?://(?:[^\s()]|\([^\s()]*\))+"   # an address in running text: parentheses belong to it only in pairs
LARGE = 3_000_000   # a helper file of more bytes is linked, but is not in the .zip
RUN = {"program", "program_sha256", "reworded", "command", "inputs", "inputs_said", "output", "date", "log"}   # one run of one program. Several citations can share it
OUTSIDE = {"author", "published", "address", "copy"}
ONE = RUN | OUTSIDE | {"says", "run", "place", "retired", "why"}
WANTED = {"program": "program", "program_sha256": "version of the program", "command": "command", "inputs": "input files with SHA-256", "output": "output", "date": "date", "log": "log entry"}
MARK = re.compile(r"\[@([a-z0-9-]+(?:, ?[a-z0-9-]+)*)\]")


class Once(yaml.SafeLoader):
    """YAML, but a name given twice is an error and not the end of the first."""


def _map(loader, node):
    seen = set()
    for k, _ in node.value:
        name = loader.construct_object(k)
        if name in seen:
            raise yaml.YAMLError(f"{name!r} stands there twice, line {k.start_mark.line + 1}")
        seen.add(name)
    return loader.construct_mapping(node, deep=True)


Once.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _map)


@cache
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while part := f.read(1 << 20):
            h.update(part)
    return h.hexdigest()


def git(*a, text=True):
    return subprocess.run(["git", "-C", str(ROOT), "-c", "core.quotepath=off", *a], capture_output=True, text=text).stdout


@cache
def changed():
    """File -> the day of the last commit that touched it, by the clock of the computer that made it, as in the test log."""
    out, day = {}, None
    for line in git("log", "--no-renames", "--format=%x01%cs", "--name-only").split("\n"):
        if line.startswith("\x01"):
            day = line[1:]
        elif line:
            out.setdefault(line, day)
    # The first commit brought every file in at once. For a program not changed since, program-days.tsv keeps the day of its last change
    first = git("rev-list", "--max-parents=0", "HEAD").split()
    later = set(git("diff", "--name-only", "--no-renames", first[0], "HEAD").split("\n")) if len(first) == 1 else set(out)
    for line in (ROOT / "wiki/program-days.tsv").read_text(encoding="utf-8").splitlines():
        name, _, day = line.partition("\t")
        if name in out and name not in later:
            out[name] = day
    return out


@cache
def version(rel, sha):
    """The bytes of a file as it was when it had this SHA-256, from git, or None. A file kept under two names is looked up under both."""
    names = [rel] + [n for n in changed() if n.rpartition("/")[2] == rel.rpartition("/")[2] and n != rel]
    for name in names:
        for line in git("log", "--no-renames", "--format=", "--raw", "--no-abbrev", "--", name).split("\n"):
            if len(p := line.split()) > 4 and set(p[3]) != {"0"} and p[1] != "120000":
                data = git("cat-file", "blob", p[3], text=False)
                if hashlib.sha256(data).hexdigest() == sha:
                    return data
    return None


def load(problems):
    """Every citation: {id: its fields, with those of its run}. "of" is the page's file and "n" the number."""
    out = {}
    for f in sorted(KEPT.glob("*.yaml")):
        where = f"cites/{f.name}"
        try:
            d = yaml.load(f.read_text(encoding="utf-8"), Once) or {}
        except yaml.YAMLError as e:
            problems.append(f"{where}: {' '.join(str(e).split())}")
            continue
        inputs, runs = d.get("inputs") or {}, d.get("runs") or {}
        for k in set(d) - {"inputs", "runs", "cites"}:
            problems.append(f"{where}: unknown part {k}")
        for name, r in runs.items():
            for k in set(r) - RUN:
                problems.append(f"{where}: run {name}: unknown field {k}")
        for n, c in (d.get("cites") or {}).items():
            at = f"{where}: {n}"
            if not isinstance(n, int) or not isinstance(c, dict):
                problems.append(f"{at}: a citation is a number, then its fields")
                continue
            for k in set(c) - ONE:
                problems.append(f"{at}: unknown field {k}")
            if not c.get("says") and not c.get("retired"):
                problems.append(f"{at}: no says")
            if c.get("run") and c["run"] not in runs:
                problems.append(f"{at}: there is no run {c['run']}")
            c = {k: v for k, v in {**runs.get(c.get("run"), {}), **c}.items() if v not in (None, "", [])}
            c["date"] = str(c["date"]) if c.get("date") else None
            if c["date"] and not re.fullmatch(r"20\d\d-\d\d-\d\d", c["date"]):
                problems.append(f"{at}: the date is written 2026-12-25")
            files = []
            for i in c.get("inputs") or []:
                if i in inputs:
                    files.append(dict(name=i, **inputs[i]))
                else:
                    problems.append(f"{at}: the input {i} is not in the list of inputs")
            for k in ("program", "output"):
                if c.get(k) and not (ROOT / c[k]).exists():
                    problems.append(f"{at}: {k} {c[k]} does not exist")
            if c.get("retired") and not c.get("why"):
                problems.append(f"{at}: retired without why")
            out[f"{f.stem}-{n}"] = c | dict(id=f"{f.stem}-{n}", n=n, of=f.stem, files=files)
    # A number is never used again: what the last commit had must still be there, if only as retired.
    for line in git("grep", "-oE", "^  [0-9]+:", "HEAD", "--", "wiki/cites").split("\n"):
        if m := re.fullmatch(r"HEAD:wiki/cites/(.+)\.yaml:\s+(\d+):", line):
            if f"{m[1]}-{m[2]}" not in out:
                problems.append(f"cites/{m[1]}.yaml: citation {m[2]} is gone. An id is never removed or used again: put it back with retired: DATE and why: REASON")
    return out


@cache
def entries():
    """The text of every entry of the test log."""
    return [e for f in sorted((ROOT / "wiki/pages/research").glob("test-log-*.md")) for e in re.split(r"^### ", f.read_text(encoding="utf-8"), flags=re.M)[1:]]


def logged(rel):
    """Whether an entry of the test log names this file, by its whole path or by its folder and its name."""
    folder, _, name = rel.rpartition("/")
    return any(rel in e or f"{folder}/" in e and f"`{name}`" in e for e in entries())


def missing(c):
    """The wanted fields that are empty. A citation of an outside source needs others than one of a program.
    A run made to check a page has no entry in the test log. Its log field is not wanted if all others are filled and no entry names its program or its output."""
    if c.keys() & {"author", "address"}:
        return [k for k in ("author", "published", "address", "copy") if not c.get(k)]
    out = [k for k in WANTED if not c.get(k)]
    if "inputs" not in out and not all(i.get("sha256") for i in c["files"]):
        out.append("inputs")
    if out == ["log"] and not logged(c["program"]) and not logged(c["output"]):
        return []
    return out


def later(c):
    """What is known of the program since the run: "" the same, "changed" (its SHA-256 differs), "perhaps" (no SHA-256 was noted, and git has a later commit).
    "reworded": the field of that name holds the SHA-256 of the present file, because somebody compared the two versions and found only words, comments or paths changed. Any later change of the file ends this."""
    if not c.get("program") or not (p := ROOT / c["program"]).is_file():
        return ""
    if c.get("program_sha256"):
        return "" if (now := sha256(p)) == c["program_sha256"] else "reworded" if now == c.get("reworded") else "changed"
    day = changed().get(c["program"])
    return "perhaps" if c.get("date") and day and day > c["date"] else ""


COMPARED = 20_000_000   # an input of more bytes is not read at every build. status() counts these


def input_now(i):
    """An input against the file of the project: "" the same or not in the project, "changed" (its SHA-256 differs), "large" (not compared)."""
    if not i.get("sha256") or not (p := ROOT / i["file"]).is_file():
        return ""
    return "large" if p.stat().st_size > COMPARED else "" if sha256(p) == i["sha256"] else "changed"


@cache
def repository():
    r = yaml.safe_load((ROOT / "wiki/repository.yaml").read_text(encoding="utf-8")) or {}
    return (r["files"], r["commit"]) if r.get("files") and r.get("commit") else None


def program(b, c):
    """The link to the program in the version that was run."""
    rel, name = c["program"], f"<code>{b.esc(c['program'].rpartition('/')[2])}</code>"
    if not (ROOT / rel).is_file():
        return name
    if later(c) == "changed":   # the version of that day, from git
        url, sha = f"/wiki/version/{c['program_sha256'][:12]}/{Path(rel).name}", c["program_sha256"]
        if url not in b.routes:
            old = version(rel, sha)
            if old is None:
                b.problems.append(f"cites/{c['of']}.yaml: {c['n']}: {rel} has changed since, and no commit holds the version that was run")
                return b.evidence(rel, name)
            p = b.SITE / "version" / sha[:12] / Path(rel).name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(old.replace(b.HOME.encode(), b"~"))
            b.publish(url, p, "text/plain; charset=utf-8")
        return f'<a href="{b.publish(url, None)}">{name}</a>'
    if repo := repository():
        return f'<a rel="noreferrer" href="{b.esc(repo[0].replace("{commit}", repo[1]).replace("{path}", quote(rel)))}">{name}</a>'
    return b.evidence(rel, name)


def log_link(b, c):
    page, _, at = c["log"].partition("#")
    title = next((t for u, t, _ in b.log if u == f"/wiki/{page}#{at}"), None)
    if title is None:
        b.problems.append(f"cites/{c['of']}.yaml: {c['n']}: no log entry {c['log']}")
        title = at.replace("-", " ")
    return f'<a href="/wiki/{b.esc(c["log"])}">{b.esc(title)}</a>'


def day(d):
    return f"{datetime.date.fromisoformat(str(d)):%B %-d, %Y}" if re.fullmatch(r"\d{4}-\d\d-\d\d", str(d)) else str(d)


def first_line(b, c):
    """The entry in one line: the statement, then where it comes from."""
    said = b.inline(c["says"]).rstrip(".") + ". "
    if c.keys() & {"author", "address"}:
        parts = [b.esc(c["author"])] if c.get("author") else []
        parts += [b.esc(day(c["published"]))] if c.get("published") else []
        if at := c.get("address"):   # one that is gone is struck through. The archived copy stands beside it
            gone = (b.links.get(at) or b.links.get(at.rstrip("/")) or {}).get("status") in ("gone", "no answer", "moved to home page")
            parts += [f'<a{" class=dead" if gone else ""} rel="noreferrer" href="{b.esc(at)}">original</a>']
        parts += [f'<a rel="noreferrer" href="{b.esc(c["copy"])}">archived copy</a>' if str(c["copy"]).startswith("http") else b.evidence(c["copy"], "archived copy")] if c.get("copy") else []
    else:
        parts = [program(b, c)] if c.get("program") else []
        parts += [b.evidence(c["output"], "output" if c.get("program") else None)] if c.get("output") else []
        parts += [day(c["date"])] if c.get("date") else []
        parts = parts or ([f"Test log: {log_link(b, c)}"] if c.get("log") else [])
    return said + ", ".join(parts) + ("." if parts else "")


def details(b, c, inputs_at=""):
    """The other fields, as a list of terms. Fields that nobody recorded are named and not filled."""
    rows = []
    if c.keys() & {"author", "address"}:
        return ""
    if c.get("command"):
        rows.append(("Command", f"<code>{b.esc(c['command'])}</code>"))
    if c.get("files"):
        rows.append(("Input", ", ".join(f'<a href="{inputs_at}#input-{b.slug(i["name"])}">{b.esc(i["name"])}</a>' if inputs_at is not None else b.esc(i["name"]) for i in c["files"])))
    elif c.get("inputs_said"):
        rows.append(("Input, in the words of the log", b.inline(c["inputs_said"])))
    if c.get("place"):
        rows.append(("Place in the output", b.inline(c["place"])))
    if c.get("log"):
        rows.append(("Test log", log_link(b, c)))
    if c.get("program_sha256"):
        rows.append(("SHA-256 of the program as run" if later(c) == "reworded" else "SHA-256 of the program", f"<code>{c['program_sha256']}</code>"))
    if how := later(c):
        rows.append(("Later change", f"The program's wording has been changed since the run (spelling, paths). Its calculation has not. SHA-256 of the present file: <code>{c['reworded']}</code>" if how == "reworded" else "The program has been changed since this run. The link leads to the version that was run." if how == "changed" else "The program was changed after this date, and the version that was run was not noted."))
    if new := [i["name"] for i in c["files"] if input_now(i) == "changed"]:
        rows.append(("Later change of the input", b.esc(", ".join(new)) + ". The SHA-256 in the list is that of the file as it was used, not of the present file."))
    if gone := missing(c):
        rows.append(("Not recorded", ", ".join(WANTED[k] for k in gone)))
        if c.get("why"):   # why no single program, output or list of inputs can be named
            rows.append(("Why", b.inline(c["why"])))
    return "<dl>" + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"


def input_table(b, files, ids=True):
    """The input files with the source of each and its SHA-256."""
    rows = "".join(f'<li{f" id={chr(34)}input-{b.slug(i["name"])}{chr(34)}" if ids else ""}><b>{b.esc(i["name"])}</b>: '
                   + (b.evidence(i["file"], f'<code>{b.esc(i["file"])}</code>') if (ROOT / i["file"]).is_file() and "from" not in i else (f'<a rel="noreferrer" href="{b.esc(i["from"])}">{b.esc(Path(i["file"]).name)}</a>' if i.get("from") else b.esc(i["file"])))
                   + (f'. {b.inline(i["note"])}' if i.get("note") else "")
                   + f'<br><small>SHA-256</small> <code>{i.get("sha256") or "not recorded"}</code></li>' for i in files)
    return f"<ul>{rows}</ul>"


def borrowed(p, cites):
    """The number of the first citation that a page takes from another page: they follow the page's own, withdrawn ones included. It may change as the page grows; the address of the citation does not."""
    return max((c["n"] for c in cites.values() if c["of"] in [p["slug"], *p["was"]]), default=0) + 1


def numbers(b, p, body, cites):
    """Turns [@3] in the finished text into small numbers. Returns the text and the ids in it, in order."""
    used, name = [], p["file"].name
    if "[@" not in body:
        return body, used
    own = {q: s for s in [p["slug"], *p["was"]] for q in cites if q.rpartition("-")[0] == s}   # a page that was renamed keeps the ids of its old name
    far = {}   # citations of other pages: id -> the number it has on this page
    def number(m):
        out = []
        for one in re.split(r", ?", m[1]):
            key = next((q for q in own if q.rpartition("-")[2] == one), one)
            c = cites.get(key)
            if c is None or c.get("retired"):
                b.problems.append(f"{name}: [@{one}] is {'retired' if c else 'no citation'}. Citations stand in wiki/cites/")
                continue
            new = key not in used
            if new:
                used.append(key)
            mine = key in own
            n = c["n"] if mine else far.setdefault(key, borrowed(p, cites) + len(far))
            out.append(f'<a href="#cite-{key}"{f" id={chr(34)}ref-{key}{chr(34)}" if new else ""} aria-label="Source {n}">[{n}]</a>')
        return f'<sup class="cite">{" ".join(out)}</sup>' if out else ""
    parts, deep = re.split(r"(<[^>]*>)", body), 0
    for i, s in enumerate(parts):
        if s.startswith("<"):
            deep += bool(re.match(r"<(pre|code|a)\b", s)) - bool(re.match(r"</(pre|code|a)>", s))
            parts[i] = MARK.sub("", s) if "[@" in s else s   # the text of a picture for the blind, and the like
        elif not deep and "[@" in s:
            parts[i] = re.sub(r"\s*" + MARK.pattern, number, s)
    body = "".join(parts)
    for h in re.findall(r"<h[1-6][^>]*>.*?</h[1-6]>", body, re.S):
        if 'class="cite"' in h:
            b.problems.append(f"{name}: a citation in a heading. Put it into the text below")
    return body, used


def listing(b, p, used, cites):
    """The list "Sources and programs" at the end of a page."""
    own = sorted((k for k in used if cites[k]["of"] in [p["slug"], *p["was"]]), key=lambda k: (cites[k]["of"], cites[k]["n"]))
    for k, c in cites.items():
        if c["of"] in [p["slug"], *p["was"]] and k not in used and not c.get("retired"):
            b.problems.append(f"cites/{c['of']}.yaml: {c['n']} is not cited on the page. Cite it, or retire it")
    others = [k for k in used if k not in own]
    if not used:
        return ""
    rows, files = [], {}
    for k in own:
        c = cites[k]
        files |= {i["name"]: i for i in c["files"]}
        more = details(b, c)
        rows.append(f'<li id="cite-{k}" value="{c["n"]}">{first_line(b, c)} <a href="#ref-{k}" aria-label="Back to the text">↑</a><a class="lasting" href="/wiki/cite/{k}" aria-label="Permanent address">#</a>'
                    + (f"<details><summary>Command, input and log</summary>{more}</details>" if more else "") + "</li>")
    for n, k in enumerate(others, borrowed(p, cites)):   # the entry says whose it is. The command and the rest stand on that page
        c = cites[k]
        q = b.page_called(c["of"])
        at = f'<a href="/wiki/{q["slug"]}#cite-{k}">{b.esc(q["title"])}, source {c["n"]}</a>'
        rows.append(f'<li id="cite-{k}" value="{n}">{first_line(b, c)} From the page {at}. <a href="#ref-{k}" aria-label="Back to the text">↑</a><a class="lasting" href="/wiki/cite/{k}" aria-label="Permanent address">#</a></li>')
    table = f'<details class="data"><summary>The input files, with source and SHA-256</summary>{input_table(b, files.values())}</details>' if files else ""
    where = '<p class="dim">Commands that name a program with its path run in the project\'s folder, the others in the folder of the program. <a href="/wiki/repeat#project-folder">Repeating the work</a> explains how to get it.</p>' if any(cites[k].get("command") for k in own) else ""
    return f'<h2 id="sources-and-programs">Sources and programs<a class="mark" href="#sources-and-programs"></a></h2>{where}<ol class="cites">{"".join(rows)}</ol>{table}'


def records(b, cites, used_on):
    """/wiki/cite/ID: one small page for each citation, which stays when the page is renamed or the citation is withdrawn."""
    for k, c in cites.items():
        on = [b.pages[s] for s in used_on.get(k, [])]
        where = " ".join(f'<a href="/wiki/{p["slug"]}#ref-{k}">{b.esc(p["title"])}</a>' for p in on)
        gone = f'<p><b>Withdrawn on {day(str(c["retired"]))}.</b> {b.inline(c["why"])}</p>' if c.get("retired") else ""
        held = f'<p>{first_line(b, c)}</p><div class="cites">{details(b, c, None)}</div>' if c.get("says") else ""   # a withdrawn one may have lost its content
        body = (f'<article><p class="crumb"><a href="/wiki/">Unfavorable Semicircle</a></p><h1>Citation {k}</h1>{gone}{held}'
                + (f'<h2>Input files</h2>{input_table(b, c["files"])}' if c["files"] else "") + (f"<p>In the text of: {where}</p>" if where else "")
                + f'<p class="dim">This address stays the same when the page is changed or renamed: <code>/wiki/cite/{k}</code></p></article>')
        b.write(f"/wiki/cite/{k}", b.outside(b.bare(f"Citation {k}", body)))


# ---- the box "Check this page" ----------------------------------------------------------------
def checks_of(slug, problems):
    """The rows of checks/PAGE/checks.tsv, or None if the page has no such file."""
    f = CHECKS / slug / "checks.tsv"
    if not f.is_file():
        return None
    where = f"checks/{slug}/checks.tsv"
    lines = f.read_text(encoding="utf-8").rstrip("\n").split("\n")
    heads = lines[0].split("\t")
    if lacking := [c for c in COLUMNS if c not in heads]:
        problems.append(f"{where}: no column {', '.join(lacking)}")
        return []
    rows = []
    for n, line in enumerate(lines[1:], 2):
        cells = line.split("\t")
        if len(cells) != len(heads):
            problems.append(f"{where}:{n}: {len(cells)} cells under {len(heads)} headings")
            continue
        r = dict(zip(heads, (c.strip() for c in cells)))
        for c in COLUMNS:
            if not r[c] and c not in MAY_BE_EMPTY:
                problems.append(f"{where}:{n}: {c} is empty")
        r["path"] = (f.parent / r["file"]).resolve()
        if not r["file"] or not r["path"].is_file() or not r["path"].is_relative_to(CHECKS):
            problems.append(f"{where}:{n}: no file {r['file']} in checks/{slug}")
            continue
        rows.append(r)
    return rows


@cache
def no_program(name="no-program.tsv"):
    """Page -> why it has no program, from checks/no-program.tsv, or why it needs no citation, from checks/no-citation.tsv."""
    with (CHECKS / name).open(encoding="utf-8", newline="") as f:
        return {r["page"]: r["reason"] for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)}


@cache
def unsaid():
    """The pages that claim no result of their own: checks/no-program.tsv has "no" in the column "shown", and the page does not mention that it has no program."""
    with (CHECKS / "no-program.tsv").open(encoding="utf-8", newline="") as f:
        return {r["page"] for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE) if r["shown"] == "no"}


@cache
def public_videos():
    """File name -> (address or None, bytes), from the lists of the long videos and of the clips in the two collections."""
    out = {}
    for list_of in ("clips.tsv", "files.tsv"):
        for r in csv.DictReader((ROOT / "analysis/repeat" / list_of).open(encoding="utf-8", newline=""), delimiter="\t"):
            name = r["path"].rpartition("/")[2]
            if name not in out or r["archive"] == "2019":
                out[name] = (ARCHIVES[r["archive"]] + (quote(r["path"]) if r["archive"] == "2019" else quote("Unfavorable Semicircle Archive/" + r["path"], safe="")), int(r["bytes"]))
    return out


def many(cell):
    return [] if cell.lower() in ("", "-", "none") else [x.strip() for x in cell.split(";") if x.strip()]


def needs(path):
    """(what must be installed to run a program, the modules of checks/ that it imports), read from its import lines and those of these modules."""
    found, own, todo = {"Python 3"}, [], [path]
    while todo:
        q = todo.pop()
        tree = ast.parse(q.read_text(encoding="utf-8"))
        names = {a.name.partition(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} | {n.module.partition(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
        words = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
        found |= {PACKAGES[n] for n in names & PACKAGES.keys()} | ({"ffmpeg"} if words & {"ffmpeg", "ffprobe"} else set())
        for n in sorted(names - PACKAGES.keys()):
            near = [f for f in (q.parent / f"{n}.py", CHECKS / "shared" / f"{n}.py", *sorted(CHECKS.glob(f"*/{n}.py"))) if f.is_file()]
            if near and near[0].resolve() not in own:
                own.append(near[0].resolve())
                todo.append(near[0].resolve())
    order = ["Python 3", *PACKAGES.values(), "ffmpeg"]
    return sorted(found, key=order.index), own


def helpers(b, slug, r):
    """The column other_inputs, entry by entry: (name, file of the project or None, words behind it as HTML, program that writes it or None).

    PATH                                a file: seen from checks/PAGE, or from the project folder if it begins with "/"
    NAME (written by PROGRAM ARGUMENTS) made on the spot by another program of checks/, given by its path. Words after " and " stand behind the command
    NAME (N bytes, WORDS: ADDRESS)      without "N bytes, " if the size is not fixed: somebody else's file, which this site does not offer
    Other words in parentheses are printed as they stand. Modules that the program imports need no entry."""
    out, where = [], f"checks/{slug}/checks.tsv: {r['file']}"
    for x in many(r["other_inputs"]):
        name, _, note = x.partition(" (")
        note = note.removesuffix(")")
        q = ROOT / name[1:] if name.startswith("/") else (CHECKS / slug / name).resolve()
        if q.is_file() and q.resolve().is_relative_to(ROOT):
            out.append((q.name, q, b.esc(note), None))
        elif name.startswith("/sources/community-wiki/") and note == "from the community wiki":   # the pictures are not in the repository
            at = "https://raw.githubusercontent.com/ufscwiki/Unfavorable-Semicircle-Wiki/11faeac78f2c42f5e60aa6acdebf613c1cdb5f5e/" + name.removeprefix("/sources/community-wiki/")
            out.append((q.name, None, f'<a rel="noreferrer" href="{b.esc(at)}">{b.esc(note)}</a>', None))
        elif m := re.fullmatch(r"written by (\S+?\.py)( .*?)?( and .+)?", note):
            p = (CHECKS / slug / m[1]).resolve()
            if not p.is_file():
                b.problems.append(f"{where}: {name} is written by {m[1]}, which does not exist")
                continue
            out.append((name, None, f"written by <code>python3 {b.esc(p.name + (m[2] or ''))}</code>{b.esc(m[3] or '')}", p))
        elif m := re.fullmatch(r"(?:([\d,]+) bytes, )?(.+?): (https?://\S+)", note):
            out.append((name, None, f'{b.size(int(m[1].replace(",", ""))) + ", " if m[1] else ""}not offered here: <a rel="noreferrer" href="{b.esc(m[3])}">{b.esc(m[2])}</a>', None))
        else:
            b.problems.append(f"{where}: the file {name} has no link. Write it in one of the ways described under helpers() in wiki/cites.py")
            out.append((name, None, b.esc(note), None))
    for q in needs(r["path"])[1] + [m for *_, p in out if p for m in needs(p)[1]]:
        if q not in [f for _, f, *_ in out]:
            out.append((q.name, q, "", None))
    return out


def bundle(b, slug, rows):
    """All programs of the page and their helper files in one .zip, with the same bytes at every build: fixed order, fixed date, nothing compressed. They lie in one folder, where the programs look for them."""
    files, large = {}, []
    def put(q):
        if q.stat().st_size > LARGE:
            large.append(q.name)
        elif files.setdefault(q.name, q) != q and files[q.name].read_bytes() != q.read_bytes():
            b.problems.append(f"checks/{slug}/checks.tsv: two different files are called {q.name}")
    for r in rows:
        put(r["path"])
        for _, q, _, p in helpers(b, slug, r):
            for f in filter(None, (q, p)):
                put(f)
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED) as z:
        for name, q in sorted((files | {"checks.tsv": CHECKS / slug / "checks.tsv"}).items()):
            i = zipfile.ZipInfo(f"{slug}-checks/{name}", (2026, 1, 1, 0, 0, 0))
            i.create_system, i.external_attr = 3, 0o100644 << 16
            z.writestr(i, q.read_bytes())
    p = b.SITE / "checks" / f"{slug}-checks.zip"
    p.parent.mkdir(exist_ok=True)
    p.write_bytes(out.getvalue())
    return b.publish(f"/wiki/checks/{slug}-checks.zip", p, "application/zip"), p.stat().st_size, sorted(set(large))


def box(b, p, rows, body):
    """The box itself. Its rows are checked against the page here, because the addresses are known only now."""
    slug, ids, out, listed = p["slug"], set(re.findall(r'\bid="([^"]+)"', body)), [], {}   # listed: files of the long lists already shown in this box, with the program they stand at
    def offer(q, words=None):   # a file of the project, saved under its own name
        if b.HOME.encode() in q.read_bytes():
            b.problems.append(f"{q.relative_to(ROOT)}: is offered in a box and names the home folder")
        return f'<a href="{b.publish("/wiki/file/" + str(q.relative_to(ROOT)), q)}" download="{b.esc(q.name)}">{words or f"<code>{b.esc(q.name)}</code>"}</a> ({b.size(q.stat().st_size)})'
    for r in rows:
        if r["anchor"] and r["anchor"].lstrip("#") not in ids:
            b.problems.append(f"checks/{slug}/checks.tsv: {r['file']}: the page has no address #{r['anchor'].lstrip('#')}")
        films = []
        for v in many(r["videos"]):
            at, n = public_videos().get(v.rpartition("/")[2], (None, 0))
            link = re.search(ADDRESS, v)
            films.append(f'<a rel="noreferrer" href="{b.esc(at)}"><code>{b.esc(v.rpartition("/")[2])}</code></a> ({b.size(n)})' if at else f'<a rel="noreferrer" href="{b.esc(link[0])}">{b.esc(v.replace(link[0], "").strip(" ()=") or link[0])}</a>' if link else b.esc(v))
        rel = str(r["path"].relative_to(ROOT))
        url = b.publish("/wiki/file/" + rel, r["path"], "text/plain; charset=utf-8")
        named = [x.partition("  ") if "  " in x else x.partition(" ") for x in many(r["inputs_sha256"])]
        line = lambda x: f"<li><code>{b.esc(x[2].strip())}</code> <code>{b.esc(x[0])}</code></li>"
        sums = "".join(map(line, named))
        if len(named) > 8:   # a long list, or a long part of one, is shown once
            (first, n), = Counter(listed.get(x) for x in named).most_common(1)
            if first and n > 8:
                sums = "".join(line(x) for x in named if listed.get(x) != first) + f"<li>The other {n} files are the same as for <code>{b.esc(first)}</code>, with the same sums.</li>"
                films = films if n < len(named) or len(films) < 9 else [f"The same {len(films)} videos as for <code>{b.esc(first)}</code>"]
            for x in named:
                listed.setdefault(x, r["path"].name)
        wanted, beside = {tail.strip(): head for head, _, tail in named}, []
        for name, q, words, maker in helpers(b, slug, r):
            if q and wanted.get(name, sha256(q)) != sha256(q):
                b.problems.append(f"checks/{slug}/checks.tsv: {r['file']}: {name} has another SHA-256 than the one noted")
            beside.append((offer(q) if q else f"<code>{b.esc(name)}</code>") + (f", {words}" if words else "") + (f": {offer(maker, 'the program')}" if maker else ""))
        program = (f'<a href="{url}" download="{b.esc(r["path"].name)}">Download {b.esc(r["path"].name)}</a> ({b.size(r["path"].stat().st_size)}) · {b.evidence(rel, "read it here")}')
        facts = [("Needs", ", ".join(needs(r["path"])[0])),
                 ("Videos", ", ".join(films) or "None"), ("Other files", "<br>".join(beside)), ("Command", f"<code>{b.esc(r['command'])}</code>"),
                 ("Expected", b.inline(r["expected"])), ("Control", b.inline(r["control"])),
                 ("Measured", ", ".join(b.esc(r[k]) + (" second" if r[k] == "1" and k == "seconds" else u) for k, u in (("seconds", " seconds"), ("megabytes", " MB of memory")) if r[k]) or "Time and memory not measured")]
        out.append(f'<li><b>{b.inline(r["shows"])}</b> <a href="#{b.esc(r["anchor"].lstrip("#"))}">In the text</a><p>{program}</p><details><summary>Files, command and expected result</summary><dl>' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts if v)
                   + f'</dl><details><summary>SHA-256 of the files</summary><ul><li><code>{b.esc(r["path"].name)}</code> <code>{sha256(r["path"])}</code></li>{sums}</ul></details></details></li>')
    if not out:
        return ""
    url, n, large = bundle(b, slug, rows)
    apart = f". Too large for it, and linked above: {', '.join(f'<code>{b.esc(x)}</code>' for x in large)}" if large else ""
    return (f'<h2 id="check-this-page">Check this page<a class="mark" href="#check-this-page"></a></h2><div class="checks"><p>{"These programs repeat" if len(out) > 1 else "This program repeats"} the results named with {"them" if len(out) > 1 else "it"} on an ordinary computer. Programs in this box are often shorter than those used for the text, so their figures may differ slightly from it. '
            f'<a href="/wiki/repeat">Repeating the work</a> describes the preparation. The program, the videos and the other files are saved in one folder, and their names must stay as shown. Some programs fetch missing videos themselves; a series of clips is fetched with <a href="/wiki/downloading#lists-and-download-program"><code>get_files.py</code></a>.</p><ul>{"".join(out)}</ul>'
            f'<p><a href="{url}" download>All programs of this page and their helper files</a> (.zip, {b.size(n)}){apart}</p></div>')


# ---- addresses that must last ----------------------------------------------------------------
def lost(b, live):
    """Compares the addresses in the last commit with those of the new site. live: page -> its ids. Returns lines that say what is gone."""
    out = []
    names = [n for n in git("ls-tree", "-r", "--name-only", "HEAD", "--", "wiki/pages").split("\n") if n.endswith(".md") and n != "wiki/pages/home.md"]
    touched = {n for n in git("diff", "--name-only", "--no-renames", "HEAD", "--", "wiki/pages").split("\n") if n}
    for n in names:
        slug = Path(n).stem
        if n not in touched:
            continue
        now = b.pages.get(slug) or b.pages.get(b.moved.get(slug))
        if not now:
            out.append(f"{slug}: this page is gone, and its address with it. Put was: [{slug}] into the header of the page that replaces it")
            continue
        text = git("show", f"HEAD:{n}").split("---\n", 2)[-1]
        text = b.checks.fill(text, n, [])
        kept, b.problems = b.problems, []
        old = b.md(b.wikilinks(text))[0]
        b.problems = kept
        old = b.folded(b.entries(old) if slug.startswith("test-log-") else old)
        ids = re.findall(r'<h[23] id="([^"]+)"', old) + re.findall(r'<span id="([^"]+)"', old) + re.findall(r'<details class="data[^"]*" id="([^"]+)"', old)
        for i in dict.fromkeys(ids):
            if i not in live[now["slug"]] and not re.search(r"_\d+$", i):
                out.append(f'{now["file"].name}: the address {slug}#{i} of the last commit is gone. Put <span id="{i}"></span> behind the heading, or into the line, that has taken its place')
    return out


def status(pages, cites):
    """Numbers for the maintainers: (one line, a longer text)."""
    now = [c for c in cites.values() if not c.get("retired")]
    full = [c for c in now if not missing(c)]
    empty = {}
    for c in now:
        for k in missing(c):
            empty[k] = empty.get(k, 0) + 1
    moved = [c for c in now if later(c) in ("changed", "perhaps")]
    without = [s for s in sorted(pages) if not (CHECKS / s / "checks.tsv").is_file()]
    silent = [s for s in without if s not in no_program()]
    bare = [s for s in sorted(pages) if "[@" not in pages[s]["body"] and not any(c["of"] in [s, *pages[s]["was"]] for c in now)]
    open_ = [s for s in bare if s not in no_program("no-citation.tsv")]
    fed = [(c, new) for c in now if (new := [i["file"] for i in c["files"] if input_now(i) == "changed"])]
    large = {i["file"] for c in now for i in c["files"] if input_now(i) == "large"}
    line = f"citations: {len(now)} on {len({c['of'] for c in now})} pages, {len(full)} with all fields, {sum(empty.values())} fields empty; {len(moved)} whose program and {len(fed)} whose input has changed since; {len(pages) - len(without)} pages with programs to check them"
    if n := sum(not (r["seconds"] and r["megabytes"]) for p in CHECKS.glob("*/checks.tsv") for r in csv.DictReader(p.open(encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)):
        line += f"; {n} programs without measured time or memory"
    text = [line, "", "Empty fields: " + (", ".join(f"{k} {n}" for k, n in sorted(empty.items())) or "none"), "", "Programs changed since the run that is cited:"]
    text += [f"  {c['id']}: {c['program']}" + ("" if later(c) == "changed" else " (its version was not noted; git has a commit after that day)") for c in moved] or ["  none"]
    text += ["", "Input files changed since the run that is cited (python3 tools/cite.py renew PAGE RUN):"] + ([f"  {c['id']}: {', '.join(new)}" for c, new in fed] or ["  none"])
    text += [f"  not compared, because they have more than {COMPARED // 1_000_000} MB: {len(large)} files"] if large else []
    text += ["", f"{len(without)} pages without programs (checks/PAGE/checks.tsv):", "  " + ", ".join(without), "", f"{len(silent)} of them without a reason either (checks/no-program.tsv):", "  " + ", ".join(silent), "", f"{len(bare)} pages without citations, of their own or of another page (wiki/cites/PAGE.yaml):", "  " + ", ".join(bare), "", f"{len(open_)} of them without a reason either (checks/no-citation.tsv):", "  " + (", ".join(open_) or "none")]
    return line, "\n".join(text)
