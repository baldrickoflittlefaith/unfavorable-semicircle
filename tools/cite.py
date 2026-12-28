#!/usr/bin/env python3
"""Adds citations to wiki/cites/PAGE.yaml, and says what is still missing. STYLE.md has the rules, under "Citations".

  python3 tools/cite.py run poem read --program checks/poem/read_poem.py --output analysis/poem-page/read_poem.txt \\
      --input "FEND 12=one-offs/x.webm" --log test-log-sound#ENTRY [--in FOLDER] [--from ADDRESS ...] -- python3 read_poem.py
        Runs the command, and writes down the run under the name "read": the program and the inputs with their SHA-256, the
        command, the output file and today's date. What the command prints is saved as the output file. If that file is there
        already, it is compared and left as it is, and a difference stops the program; --replace writes it again.
        --made: the command writes the output file itself.

  python3 tools/cite.py renew poem read [--input "FEND 12=one-offs/x.webm" ...] [-- COMMAND]
        Runs a noted run again with the present files, and brings its SHA-256 and its date up to date in their place. For a run whose input or
        program has changed, or one from the log whose inputs were not listed: --input adds them, and --program, --output, --written fill the
        other fields. A video that is not kept under the noted name is given by --at NAME=FILE. A result that differs stops it, as with run.

  python3 tools/cite.py log poem scatter test-log-sound#ENTRY
        Writes down a run from an entry of the test log: only what the entry says in so many words. The rest stays empty.

  python3 tools/cite.py add poem "565 of 570 characters are read" --run read [--place "last 19 lines"]
        Adds a citation with the next free number and prints the mark for the text, [@7].

  python3 tools/cite.py draft PAGE        proposals from the page's "evidence:" list and the test log. Prints them, changes nothing
  python3 tools/cite.py draft --all       only counts, for every page: which fields could be filled in this way
  python3 tools/cite.py status            empty fields, programs changed since, pages without programs or citations

Nothing is guessed. A field that the log or the run does not give is left out, and the page says "Not recorded".
"""
import argparse, collections, datetime, json, re, shlex, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "wiki"))
sys.dont_write_bytecode = True
import cites
import yaml

FILE = r"(?:analysis|checks|findings|tools|transcripts|viewer)/[\w./+-]*\w\.\w+"
PROGRAM = r"(?:analysis|checks|findings|tools|transcripts|viewer)/[\w./+-]*\w\.(?:py|sh|c|mjs)\b"
say = lambda s: json.dumps(str(s), ensure_ascii=False)


def headers():
    """Page -> its header, and the page's text."""
    out = {}
    for f in sorted((ROOT / "wiki/pages").glob("*/*.md")):
        _, head, body = f.read_text(encoding="utf-8").split("---\n", 2)
        out[f.stem] = yaml.safe_load(head) | {"body": body}
        w = out[f.stem].get("was") or []
        out[f.stem]["was"] = w if isinstance(w, list) else [str(w)]
    return out


def entries():
    """The test log: address -> (heading, text). The addresses are made as in tools/log_entry.py."""
    import markdown
    out = {}
    for f in sorted((ROOT / "wiki/pages/research").glob("test-log-*.md")):
        body = f.read_text(encoding="utf-8").split("---\n", 2)[2]
        m = markdown.Markdown(extensions=["toc", "md_in_html"])
        m.convert("\n\n".join(re.findall(r"^#{2,3} .+$", re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", body), re.M)))
        names = [c["id"] for t in m.toc_tokens for c in ([t] if t["level"] == 3 else []) + t["children"]]
        parts = re.split(r"^### (.+)$", body, flags=re.M)
        if len(names) != len(parts) // 2:
            sys.exit(f"{f.name}: the headings could not be read")
        for i, name in enumerate(names):
            out[f"{f.stem}#{name}"] = (parts[2 * i + 1], re.split(r"^## ", parts[2 * i + 2], flags=re.M)[0])
    return out


def from_log(at, entry):
    """The fields that an entry states: its date, the one command with the one program in it, the one result file, and the words about the inputs."""
    text = entry[1]
    line = lambda name: (m[1].strip() if (m := re.search(rf"^- \*\*{name}[^*\n]*:\*\* *(.+)$", text, re.M)) else "")
    r = dict(log=at)
    if m := re.search(r"\*\*Date:\*\* *(?:(\d{1,2}) (\w+)|(\w+) (\d{1,2}),) (20\d\d)\b", text):
        r["date"] = str(datetime.datetime.strptime(f"{m[1] or m[4]} {m[2] or m[3]} {m[5]}", "%d %B %Y").date())
    commands = [c for c in re.findall(r"`([^`]+)`", line("Run")) if re.search(PROGRAM, c) and " " in c]
    if len(commands) == 1:   # two commands, or a program without its arguments, would leave a choice
        r["command"] = commands[0]
        found = [p for p in dict.fromkeys(re.findall(PROGRAM, commands[0])) if (ROOT / p).is_file()]
        if len(found) == 1:
            r["program"] = found[0]
    if said := line("Inputs"):
        r["inputs_said"] = said
    out = [f for f in dict.fromkeys(re.findall(FILE, line("Raw results"))) if (ROOT / f).is_file()]
    if len(out) == 1 and not re.search(r"`[^`/]+\.\w+`", line("Raw results")):
        r["output"] = out[0]
    return r


def text_of(page):
    f = cites.KEPT / f"{page}.yaml"
    text = f.read_text(encoding="utf-8") if f.exists() else "inputs:\nruns:\ncites:\n"
    return f, text if re.search(r"(?m)^inputs:", text) else "inputs:\n" + text


def insert(text, part, new):
    """Puts lines at the end of one of the three parts, so that everything written by hand stays as it is."""
    after = {"inputs": "\nruns:", "runs": "\ncites:", "cites": None}[part]
    at = len(text) if after is None else text.index(after) + 1
    return text[:at].rstrip("\n") + "\n" + new.rstrip("\n") + "\n" + text[at:]


def save(page, text):
    d = yaml.load(text, cites.Once)   # an error stops here, before anything is written
    f, _ = text_of(page)
    f.write_text(text, encoding="utf-8")
    return d


def run_lines(name, r):
    order = "program program_sha256 command inputs inputs_said output date log".split()
    return f"  {name}:\n" + "".join(f"    {k}: {r[k] if k in ('date', 'program', 'program_sha256', 'output', 'log') else '[' + ', '.join(map(say, r[k])) + ']' if k == 'inputs' else say(r[k])}\n" for k in order if r.get(k))


def do_run(o):
    f, text = text_of(o.page)
    d = yaml.load(text, cites.Once)
    if o.name in (d["runs"] or {}):
        sys.exit(f"{f.name} has a run called {o.name} already")
    folder = Path(o.folder or ROOT).resolve()
    new, names = "", []
    froms = dict(x.split("=", 1) for x in o.origin)
    for x in o.input:
        name, _, path = x.partition("=")
        p = next((q for q in (Path(path), ROOT / path, folder / path) if q.is_file()), None)
        if not p:
            sys.exit(f"there is no file {path}")
        sha, names = cites.sha256(p.resolve()), names + [name]
        old = (d["inputs"] or {}).get(name)
        if old and old.get("sha256") != sha:
            sys.exit(f"the input {name} stands in {f.name} with another SHA-256")
        if not old:
            shown = str(p.resolve().relative_to(ROOT)) if p.resolve().is_relative_to(ROOT) and name not in froms else p.name
            new += f"  {say(name)}: {{file: {say(shown)}, {f'from: {say(froms[name])}, ' if name in froms else ''}sha256: {sha}}}\n"
    print("$", " ".join(o.command), flush=True)
    out = ROOT / o.output
    before = out.read_bytes() if out.exists() else None
    done = subprocess.run(o.command, cwd=folder, stdout=None if o.made else subprocess.PIPE)
    if done.returncode:
        sys.exit(f"the command ended with code {done.returncode}. Nothing was written down")
    now = out.read_bytes() if o.made else done.stdout.replace(str(folder).encode(), b"FOLDER").replace(str(Path.home()).encode(), b"~")
    if before is not None and now != before:
        if o.made or not o.replace:
            sys.exit(f"the result differs from {o.output}. Nothing was written down" + ("; the file has been written by the command" if o.made else ". --replace takes the new result"))
    if not o.made and (before is None or now != before):
        out.write_bytes(now)
    r = dict(program=o.program, program_sha256=cites.sha256(ROOT / o.program), command=" ".join(o.command) if not o.written else o.written, inputs=names, output=o.output, date=str(datetime.date.today()), log=o.log)
    if new:
        text = insert(text, "inputs", new)
    save(o.page, insert(text, "runs", run_lines(o.name, r)))
    print(f"run {o.name} written into {f.relative_to(ROOT)}. The output is", "new" if before is None else "the same as before" if now == before else "replaced")


def do_renew(o):
    f, text = text_of(o.page)
    d = yaml.load(text, cites.Once)
    if o.name not in (d["runs"] or {}):
        sys.exit(f"{f.name} has no run {o.name}")
    r, known = dict(d["runs"][o.name]), d["inputs"] or {}
    folder, at, froms = Path(o.folder or ROOT).resolve(), dict(x.split("=", 1) for x in o.at), dict(x.split("=", 1) for x in o.origin)
    names, lines = list(r.get("inputs") or []), {}
    for x in o.input:
        name, _, at[name] = x.partition("=")
        names += [name] * (name not in names)
    for name in names:
        path = at.get(name) or known[name]["file"]
        p = next((q for q in (Path(path), ROOT / path, folder / path) if q.is_file()), None)
        if not p:
            sys.exit(f"there is no file {path} for the input {name}. --at {name}=FILE says where it is")
        sha, old = cites.sha256(p.resolve()), known.get(name)
        if old and old.get("sha256") not in (None, sha):
            if other := [n for n, q in d["runs"].items() if n != o.name and name in (q.get("inputs") or [])]:
                sys.exit(f"the input {name} has changed, and the runs {', '.join(other)} name it too. Give the present file another name with --input")
            print(f"the input {name} has changed: {old['sha256'][:12]} is now {sha[:12]}")
        if not old:
            inside = p.resolve().is_relative_to(ROOT) and name not in froms
            old = dict(file=str(p.resolve().relative_to(ROOT)) if inside else p.name) | ({"from": froms[name]} if name in froms else {})
        lines[name] = f"  {say(name)}: {{" + ", ".join(f"{k}: {v if k == 'sha256' else say(v)}" for k, v in (old | {"sha256": sha}).items()) + "}\n"
    r |= {k: v for k in ("program", "output", "log") if (v := getattr(o, k))}
    if gone := [k for k in ("program", "output") if not r.get(k)]:
        sys.exit(f"the run {o.name} has no {' and no '.join(gone)}. Give them")
    command = o.command or shlex.split(r.get("command") or sys.exit(f"the run {o.name} has no command. Give it after --"))
    if set(command) & {">", "|", "&&", ";", "<", "2>&1"}:
        sys.exit("the noted command holds signs of the shell. Give the command itself after --")
    out = ROOT / r["output"]
    before = out.read_bytes() if out.exists() else None
    print("$", " ".join(command), flush=True)
    done = subprocess.run(command, cwd=folder, stdout=None if o.made else subprocess.PIPE)
    if done.returncode:
        sys.exit(f"the command ended with code {done.returncode}. Nothing was written down")
    now = out.read_bytes() if o.made else done.stdout.replace(str(folder).encode(), b"FOLDER").replace(str(Path.home()).encode(), b"~")
    if now != before and not o.replace:
        if o.made and before is not None:
            out.write_bytes(before)
        elif not o.made and o.new:
            Path(o.new).write_bytes(now)
        sys.exit(f"the result differs from {r['output']}. Nothing was written down. --replace takes the new result")
    if now != before and not o.made:
        out.write_bytes(now)
    r |= dict(program_sha256=cites.sha256(ROOT / r["program"]), inputs=names, date=str(datetime.date.today()))
    r["command"] = o.written or (" ".join(command) if o.command or not r.get("command") else r["command"])
    r.pop("reworded", None)
    _, text = text_of(o.page)   # it may have been edited during a long run
    for name, new in lines.items():
        text, n = re.subn(rf"^  (?:{re.escape(say(name))}|{re.escape(name)}|'{re.escape(name)}'): \{{.*\}}\n", lambda _: new, text, count=1, flags=re.M)
        text = text if n else insert(text, "inputs", new)
    text, n = re.subn(rf"^  {re.escape(o.name)}:\n(?:    .*\n)+|^  {re.escape(o.name)}: \{{.*\}}\n", lambda _: run_lines(o.name, r), text, count=1, flags=re.M)
    if n != 1:
        sys.exit(f"the run {o.name} could not be found in the text of {f.name}")
    save(o.page, text)
    print(f"run {o.name} renewed in {f.relative_to(ROOT)}. The output is", "the same as before" if now == before else "replaced" if before is not None else "new")


def do_log(o):
    entry = entries().get(o.entry)
    if not entry:
        sys.exit(f"no entry {o.entry}")
    r = from_log(o.entry, entry)
    _, text = text_of(o.page)
    save(o.page, insert(text, "runs", run_lines(o.name, r)))
    print(run_lines(o.name, r), end="")


def do_add(o):
    f, text = text_of(o.page)
    d = yaml.load(text, cites.Once)
    if o.run not in (d["runs"] or {}):
        sys.exit(f"{f.name} has no run {o.run}. It has: {', '.join(d['runs'] or {}) or 'none'}")
    n = max(d["cites"] or {0: 0}) + 1
    place = f", place: {say(o.place)}" if o.place else ""
    save(o.page, insert(text, "cites", f"  {n}: {{run: {o.run}, says: {say(o.says)}{place}}}"))
    print(f"[@{n}]")


def named(line):
    """The project files in one line of an entry: those with a whole path, and bare names if the line gives one folder."""
    out, folders = set(re.findall(FILE, line)), re.findall(r"`((?:analysis|checks|findings|tools|transcripts|viewer)/[\w./+-]+/)`", line)
    if len(set(folders)) == 1:
        out |= {folders[0] + n for n in re.findall(r"`([\w.+-]+\.\w+)`", line)}
    return {f for f in out if (ROOT / f).is_file()}


def drafts(page, p, log):
    """One proposal for each line of "evidence:". A log entry is taken only if it is the only one that gives the file as its result (Raw results) or as its program (Run)."""
    line = lambda text, name: (m[1] if (m := re.search(rf"^- \*\*{name}[^*\n]*:\*\* *(.+)$", text, re.M)) else "")
    out = []
    for e in p.get("evidence") or []:
        e = e if isinstance(e, str) else ": ".join(map(str, *e.items()))
        rel, _, note = (x.strip() for x in e.partition("|"))
        kind, where = ("program", "Run") if Path(rel).suffix in (".py", ".sh", ".c", ".mjs") else ("output", "Raw results")
        of = [a for a, (_, t) in log.items() if rel in named(line(t, where))]
        r = from_log(of[0], log[of[0]]) if len(of) == 1 else {}
        if r.get(kind) != rel:   # the entry has several programs or results, so which command made which file is not said
            r = {k: v for k, v in r.items() if k in ("log", "date", "inputs_said")}
        r[kind] = rel
        out.append((note, r, len(of)))
    return out


def do_draft(o):
    log, pages = entries(), headers()
    if o.page != "--all" and not o.all:
        for n, (note, r, naming) in enumerate(drafts(o.page, pages[o.page], log), 1):
            print(f"  # {naming} log entries give this file as their program or result")
            print(run_lines(f"draft{n}", r) + f"    # says: {say(note)}")
        return
    have, total, lists = collections.Counter(), 0, 0
    for name, p in pages.items():
        ds = drafts(name, p, log)
        lists += bool(ds)
        for _, r, _ in ds:
            total += 1
            have.update(k for k in r)
    print(f"{lists} pages with an evidence list, {total} lines. Fields that can be filled without a guess:")
    for k in "program output date log command inputs_said".split():
        print(f"  {k:12} {have[k]:5}  {100 * have[k] / total:.0f}%")
    print("  inputs with SHA-256, and the version of the program: none. Only a new run gives them")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="what", required=True)
    r = s.add_parser("run"); r.add_argument("page"); r.add_argument("name")
    r.add_argument("--program", required=True); r.add_argument("--output", required=True); r.add_argument("--log"); r.add_argument("--in", dest="folder")
    r.add_argument("--input", action="append", default=[], metavar="NAME=FILE"); r.add_argument("--from", dest="origin", action="append", default=[], metavar="NAME=ADDRESS")
    r.add_argument("--written", help="the command as the page should show it, if it differs, for example by a folder on this computer")
    r.add_argument("--made", action="store_true"); r.add_argument("--replace", action="store_true"); r.add_argument("command", nargs="+")
    w = s.add_parser("renew"); w.add_argument("page"); w.add_argument("name"); w.add_argument("--in", dest="folder"); w.add_argument("--program"); w.add_argument("--output"); w.add_argument("--log")
    w.add_argument("--input", action="append", default=[], metavar="NAME=FILE"); w.add_argument("--at", action="append", default=[], metavar="NAME=FILE"); w.add_argument("--from", dest="origin", action="append", default=[], metavar="NAME=ADDRESS")
    w.add_argument("--written"); w.add_argument("--new", metavar="FILE", help="where to put a result that differs, for a comparison"); w.add_argument("--made", action="store_true"); w.add_argument("--replace", action="store_true"); w.add_argument("command", nargs="*")
    l = s.add_parser("log"); l.add_argument("page"); l.add_argument("name"); l.add_argument("entry")
    c = s.add_parser("add"); c.add_argument("page"); c.add_argument("says"); c.add_argument("--run", required=True); c.add_argument("--place")
    d = s.add_parser("draft"); d.add_argument("page", nargs="?", default="--all"); d.add_argument("--all", action="store_true")
    s.add_parser("status")
    o = a.parse_args()
    if o.what == "status":
        problems = []
        print(cites.status(headers(), cites.load(problems))[1])
        print("\n".join(["", *problems]) if problems else "", end="")
    else:
        dict(run=do_run, renew=do_renew, log=do_log, add=do_add, draft=do_draft)[o.what](o)


if __name__ == "__main__":
    main()
