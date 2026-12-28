#!/usr/bin/env python3
"""Rank 2_blend_signs tables: how much better a blend curve fits than a straight line. python3 -I 3_rank.py A.tsv ..."""
import sys,csv
R=[]
for f in sys.argv[1:]:
    for r in csv.DictReader(open(f),delimiter="\t"):
        if r["line"] in("flat",None): continue
        l=float(r["line"]);v={k:float(r[k].split()[0]) for k in("difference","exclusion","multiply","screen","xor")}
        R.append(((l+1.5)/(min(v["difference"],v["xor"],v["exclusion"])+1.5),r["name"],r["n"],r["low"],r["high"],r["pile_at_high/just_below"],r["sd"],l,v,min(v,key=v.get),r[min(v,key=v.get)],r["pairs_adding_to_white"]))
R.sort(key=lambda t:-t[0])
for r in R: print("%.2f"%r[0],*r[1:8],*r[8].values(),r[9],r[10],r[11],sep=" | ")
