#!/usr/bin/env python3
"""Counts entries.tsv and checks that every heading of the test log has a row. From the project folder: python3 -B analysis/reconcile/count.py > analysis/reconcile/count.txt
A new log entry shows here as "not checked" until it gets a row."""
import csv, glob, re, collections
rows = list(csv.DictReader(open("analysis/reconcile/entries.tsv", encoding="utf-8"), delimiter="\t"))
heads = {(re.findall(r"(test-log-.*)\.md", f)[0], re.sub(r" *<span[^>]*></span>", "", l[4:]).strip()) for f in glob.glob("wiki/pages/research/test-log-*.md") for l in open(f, encoding="utf-8") if l.startswith("### ")}
have = {(r["page"], r["entry"]) for r in rows}; n = collections.Counter(r["decision"] for r in rows)
print(len(heads), "entries in the log,", len(rows), "checked:", dict(n)); print("in progress:", sum(bool(r["in_progress"]) for r in rows if r["decision"] in ("run again", "dead end reopened")), "; corrected in place:", sum(bool(r["corrected_now"]) for r in rows))
for k in sorted({(r["page"]) for r in rows}): print("  ", k, dict(collections.Counter(r["decision"] for r in rows if r["page"] == k)))
d = collections.Counter(x for r in rows if r["decision"] != "unaffected" for x in r["discovery"].split(" + ") if x); print("by discovery:", dict(d.most_common()))
print("not checked:", sorted(heads - have) or "none"); print("no longer in the log:", sorted(have - heads) or "none")
