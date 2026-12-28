#!/usr/bin/env python3
"""Sun sign of the posting date of each single video, from the dates on the wiki's pages, against good-sad's list of May 2021.   python3 -B analysis/history-pages/signs.py"""
import pathlib, re
P = pathlib.Path(__file__).resolve().parents[2] / "wiki/pages"
S = [("01-20", "Capricorn"), ("02-18", "Aquarius"), ("03-20", "Pisces"), ("04-19", "Aries"), ("05-20", "Taurus"), ("06-20", "Gemini"), ("07-22", "Cancer"), ("08-22", "Leo"), ("09-22", "Virgo"), ("10-22", "Libra"), ("11-21", "Scorpio"), ("12-21", "Sagittarius"), ("12-31", "Capricorn")]
sign = lambda d: next(n for end, n in S if d[5:] <= end)
L = dict(Aries="lone wingset retio limit hull", Taurus="resqen lanyard rate", Gemini="crem love 574016 bring", Cancer="lock jalvinsach max-tend holdout", Libra="recover harvest rapid", Sagittarius="crimp fold stem ddr-done",
         Capricorn="delock upright diagonal revi", Aquarius="per brill-b", Pisces="redloc zufcho relock quot sqen golden", unlisted="reset-strange-yd")
D = {f.stem: m[1] for f in P.glob("*/*.md") if (m := re.search(r"^date: *\"?(\d{4}-\d\d-\d\d)", f.read_text(), re.M))}
D["resqen"] = "2016-05-12"
n = {}
for s, names in L.items():
    for x in names.split():
        t = sign(D[x]); n[t] = n.get(t, 0) + 1; print(f"{x:18}{D[x]}  {t:12}", "" if t == s else "listed: " + s)
print(n, "| last day of each sign as used here:", S)
