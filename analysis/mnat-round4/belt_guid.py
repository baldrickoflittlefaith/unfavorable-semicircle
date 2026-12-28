"""belt_guid.py STRANDS.pkl PUB.pkl : the five numbers of boxes, their order and distances, in BELT and in the five public Blueprints; luck; rare strings"""
import sys, re, pickle, collections, numpy as np
q = pickle.load(open(sys.argv[2], "rb")); H = [380, 444, 915, 1364, 1369]; g = "0D5502754E59C0B2D4920984325328A6 85B233A843C15F3ACC54228E364AB796 CA056A9F4D031477DDF6FB931F865FD2 B5B1DB0D407B8CFA1BFC82A5E207C9F5 BEB828104B6E8317A17AF696508A30EA".split(); T = ("Mouse input", "Movement input", "Spawn projectile", "Stick input", "AdjustIfPossibleButDontSpawnIfColliding", "Only on first touch")
print("BELT and RATE: strand 25: 0D55 at 891, 85B2 at 3116 (2225 on); strand 8: CA05 at 688, B5B1 at 1507 (819 on), BEB8 at 2319 (812 on)")
for i in H:
    s = q[i][1]; o = sorted((m.start(), "BOX " + m.group()[:4].decode() if len(m.group()) == 32 and re.fullmatch(rb"[0-9A-F]{32}", m.group()) else m.group().decode()) for m in re.finditer("|".join(g + [re.escape(t) for t in T]).encode(), s)); allg = [m.group()[:4].decode() for m in re.finditer(rb"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])", s)]
    print(i, "version", q[i][0], "order:", o); print("    box numbers in order, first 6:", allg[:6], "| places of the five in that order:", [allg.index(x[:4]) if x[:4] in allg else None for x in g])
