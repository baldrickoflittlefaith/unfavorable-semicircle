"""Checks that the orders written in cullet_order.py are those of analysis/cullet-blender/inside.py (the rule read in Blender's source, and OpenSubdiv's).
Run from the project folder: python3 -B analysis/programs-page/walk/same_rule.py"""
import numpy as np
src = open('analysis/programs-page/walk/cullet_order.py').read(); g = {"np": np}; exec(src[src.index('# 2.'):src.index('# 3.')], g)
ins = open('analysis/cullet-blender/inside.py').read().replace('import bpy', ''); h = {}; exec(ins.split('def new(')[0], h); exec('def nested' + ins.split('def nested')[1].split('def best')[0], h)
def names(F): r = {}; return [r.setdefault(tuple(map(float, c)), len(r)) for f in F for c in f]
for n, a, b in (("Blender 2.78", g['blender'](), h['ccg']()), ("OpenSubdiv", g['orders']['OpenSubdiv'], h['nested'](True)), ("corner first", g['orders']['cut in four, corner first'], h['nested'](False))): print(n, "the same list:", names(a) == names(b))
