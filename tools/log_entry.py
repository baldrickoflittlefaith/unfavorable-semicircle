#!/usr/bin/env python3
"""Adds one entry to the test log: to its log page, to the list of all tests (test-log.md) at the same place, to
analysis/reconcile/entries.tsv (as "unaffected") and to analysis/reconcile/count.txt.

The numbers of tests on the ledger and on "Older tests affected by newer results" follow by themselves: those pages say
{count:log}, and the builder fills it in. Only the date in the summary of the second is set here.

Example, from the project folder. entry.txt holds the entry WITHOUT its heading. Its first paragraph is the answer:

    None was found among 452 repositories.

    **Question:** does a public project hold a box number that [[belt|BELT]] plays?

    - **Date:** December 25, 2026. **Status:** run once.
    - **Inputs:** ...

  python3 tools/log_entry.py files "Is a public project the source of BELT's Blueprint?" \\
      --before "Which version of Unreal saved the Blueprint in HULL?" \\
      --text entry.txt --answer "None among 452 repositories"

It prints the link for other pages, [[test-log-files#is-a-public-project-...|...]]. Build the wiki afterward. Everything is
checked before anything is written, so after an error nothing has changed. It does not touch analysis/coverage/coverage.tsv,
findings*.md or the questions in ledger.md: these need a person's words.
"""
import argparse, datetime, os, re, subprocess, sys
from pathlib import Path

import markdown

PAGES = "original letters colours pictures sizes dots single-videos sound soundtracks files".split()


def ids(line):
    """The addresses of a heading: the one the builder makes, and those written into it as <span id>."""
    m = markdown.Markdown(extensions=["toc", "md_in_html"])
    m.convert(line)
    return [m.toc_tokens[0]["id"]] + re.findall(r'\bid="([^"]+)"', line)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("page", choices=PAGES, help="the log page, without test-log-")
    a.add_argument("heading", help="the question, without ###")
    where = a.add_mutually_exclusive_group(required=True)
    where.add_argument("--before", metavar="HEADING", help="the entry on the same page that the new one goes in front of")
    where.add_argument("--last-in", metavar="SUBJECT", help="instead: put it at the end of this subject (a ## heading of the page)")
    a.add_argument("--text", required=True, type=Path, help="file with the entry, without the heading")
    a.add_argument("--answer", required=True, help="the short answer in the list of all tests")
    a.add_argument("--reason", help='why no later result touches it (default: "New on <today>; nothing later touches it")')
    a.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent, help="another project folder, to try it on a copy")
    o = a.parse_args()
    today = f"{datetime.date.today():%B %-d, %Y}"
    page, head, answer = f"test-log-{o.page}", o.heading.strip().removeprefix("### "), o.answer.strip()
    log, index, table, reconcile = (o.root / p for p in (f"wiki/pages/research/{page}.md", "wiki/pages/research/test-log.md", "analysis/reconcile/entries.tsv", "wiki/pages/research/reconcile.md"))
    old = {f: f.read_text(encoding="utf-8") for f in (log, index, table, reconcile)}
    bare = lambda s: re.sub(r"<[^>]+>", "", s).strip()

    text = o.text.read_text(encoding="utf-8").strip("\n")
    if text.startswith("### "):
        first, _, text = text.partition("\n")
        if first[4:].strip() != head:
            sys.exit(f"The text begins with another heading: {first}")
        text = text.strip("\n")
    for wrong, why in ((re.search(r"[|\n\t]|\[\[", head), "The heading may not hold | or [[ or a tab"), (re.search(r"\n|\t|(?<!\\)\|(?![^\[]*\]\])", answer), "The answer may not hold | outside a link, a tab or a new line"),
                       (not answer, "The answer is empty"), (re.search(r"[\t\n]", o.reason or ""), "The reason may not hold a tab or a new line"),
                       (re.search(r"^#{1,3} ", text, re.M), "The text holds a second heading"), ("**Inputs" not in text, "The text has no **Inputs:** line, without which the builder does not take it for a test"),
                       (re.match(r"\s*(\*\*(Question|Date|Inputs)|- |\||::|$)", text), "The text has to begin with a paragraph that gives the answer")):
        if wrong:
            sys.exit(why)

    lines = old[log].split("\n")
    entries = [n for n, l in enumerate(lines) if l.startswith("### ")]
    if any(bare(lines[n][4:]) == bare(head) for n in entries) or set(ids("### " + head)) & {i for n in entries for i in ids(lines[n])}:
        sys.exit(f"{page} has an entry with this heading, or with the same address, already")
    rows = old[index].split("\n")
    row_of = lambda n: [r for r, l in enumerate(rows) if l.startswith("| ") and any(f"[[{page}#{i}|" in l.split(" | ")[0] for i in ids(lines[n]))]
    if o.before:
        want, kind, beside = bare(o.before.removeprefix("### ")), "entry", 0
        found = [n for n in entries if bare(lines[n][4:]) == want]
        at = found[0] if len(found) == 1 else None
        near = at
    else:
        want, kind, beside = bare(o.last_in.removeprefix("## ")), "subject", 1
        found = [n for n, l in enumerate(lines) if l.startswith("## ") and bare(l[3:]) == want]
        at = near = None
        if len(found) == 1:
            at = next((n for n in range(found[0] + 1, len(lines)) if lines[n].startswith("## ")), len(lines))
            near = max((n for n in entries if found[0] < n < at), default=None)
            if near is None:
                sys.exit(f'"{want}" has no entry yet. Put the first one there, and its table in test-log.md, by hand')
    if len(found) != 1:
        sys.exit(f"{page} has {len(found) or 'no'} {kind} called: {want}")
    row = row_of(near)
    if len(row) != 1:
        sys.exit(f"{index.name} has {len(row) or 'no'} rows for the entry beside the new one: {lines[near][4:]}")

    link = f"[[{page}#{ids('### ' + head)[0]}|{head}]]"
    before, after = "\n".join(lines[:at]).rstrip("\n"), "\n".join(lines[at:])
    new = {log: f"{before}\n\n### {head}\n{text}\n" + (f"\n{after}" if after else "")}
    rows.insert(row[0] + beside, f"| {link} | {answer} |")
    new[index] = "\n".join(rows)
    columns = old[table].split("\n", 1)[0].count("\t") + 1
    cells = [page, head, "unaffected", "", o.reason or f"New on {today}; nothing later touches it"]
    new[table] = old[table].rstrip("\n") + "\n" + "\t".join(cells + [""] * (columns - len(cells))) + "\n"
    new[reconcile], n = re.subn(r"(tests in the log up to )(?:\d+ \w+|\w+ \d+,) \d{4}", rf"\g<1>{today}", old[reconcile], count=1)
    if n != 1:
        sys.exit(f'{reconcile.name}: the summary has no "tests in the log up to <date>"')

    for f, t in new.items():
        part = f.with_name(f.name + ".new")
        part.write_text(t, encoding="utf-8")
        os.replace(part, f)
    count = subprocess.run([sys.executable, "-B", "analysis/reconcile/count.py"], cwd=o.root, capture_output=True, text=True, check=True).stdout
    (o.root / "analysis/reconcile/count.txt").write_text(count, encoding="utf-8")
    print(count.split("\n")[0])
    print("link:", link)


if __name__ == "__main__":
    main()
