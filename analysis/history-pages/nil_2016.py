#!/usr/bin/env python3
"""Compares tomasfra's NIL transcript, as the Wayback Machine saved it on 26 June 2016, with transcripts/nil.txt.   python3 -B analysis/history-pages/nil_2016.py"""
import html, pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
old = "".join(html.unescape(re.sub(r"<[^>]+>", "", (R / "sources/web-finds/tomasf.se/20160626220952_nil_.html").read_text(errors="replace"))).split())
new = "".join((R / "transcripts/nil.txt").read_text().split())
i = old.find(new[:50]); old = old[i:i + len(new)]
print("characters compared", len(old), "of", len(new), "| different:", [(n, a, b) for n, (a, b) in enumerate(zip(old, new)) if a != b][:20])
print("blanks in numbers 0 to 6423: 2016 copy", old[:6424].count("-"), "| held copy", new[:6424].count("-"), "| same places:", [n for n in range(6424) if old[n] == "-"] == [n for n in range(6424) if new[n] == "-"])
