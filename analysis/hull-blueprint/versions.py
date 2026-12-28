"""versions.py HEADS : how many public packages of each file version are held, and how many are Blueprints. Run: python3 -I versions.py HEADS"""
import sys, os, struct, collections
H = sys.argv[1]; C = collections.Counter(); B = collections.Counter(); full = collections.Counter()
for f in os.listdir(H):
    if "." in f: continue
    b = open(H+"/"+f, "rb").read()
    if len(b) < 24 or b[:4] != b"\xc1\x83\x2a\x9e": C["not a package"] += 1; continue
    v = struct.unpack_from("<i", b, 12)[0]; C[v] += 1
    if b"EdGraphPin" in b or b"K2Node_" in b: B[v] += 1; full[v] += len(b) < 90000
for v in sorted(C, key=str): print(v, C[v], "Blueprints", B[v], "whole", full[v])
