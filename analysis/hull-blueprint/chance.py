"""chance.py HEADS URLS : numbers of three common names in public Blueprints of version 434, pairs of files. Run: python3 -I chance.py HEADS URLS"""
import sys, os, struct, random, importlib.util
sp = importlib.util.spec_from_file_location("u", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "season15", "ue4", "uasset.py")); u = importlib.util.module_from_spec(sp); sp.loader.exec_module(u)
H = sys.argv[1]; own = {l.split()[0]: "/".join(l.split()[1].split("/")[3:5]) for l in open(sys.argv[2])}; L = []; so = 0
for f in os.listdir(H):
    if "." in f: continue
    b = open(H+"/"+f, "rb").read()
    if b[:4] != b"\xc1\x83\x2a\x9e" or struct.unpack_from("<i", b, 12)[0] != 434 or b"K2Node" not in b: continue
    try: o = u.parse(b)
    except Exception: continue
    N = o["names"]
    if all(a in N for a in ("NameProperty", "ObjectProperty", "StructProperty")): L.append((own.get(f, f), *(N.index(a) for a in ("NameProperty", "ObjectProperty", "StructProperty")), len(N))); so += all(N[i].lower() <= N[i+1].lower() for i in range(len(N)-1))
print("Blueprints of version 434 with all three names:", len(L), "| list sorted by letter in", so)
for d in (2, 4, 6):
    same = [0, 0]; diff = [0, 0]
    for i in range(len(L)):
        for j in range(i):
            k = same if L[i][0] == L[j][0] else diff; k[1] += 1; k[0] += all(abs(L[i][q]-L[j][q]) <= d for q in (1, 2)) and min(L[i][3], L[j][3]) >= 0
    print("NameProperty and ObjectProperty both within %d: other projects %d of %d pairs (%.2f%%), same project %d of %d (%.1f%%)" % (d, *diff, 100*diff[0]/diff[1], *same, 100*same[0]/max(1, same[1])))
near = [l for l in L if abs(l[1]-143) <= 6 and abs(l[2]-151) <= 6]; print("files with numbers like HULL's (143, 151 within 6):", len(near), "| their lists hold", sorted(l[4] for l in near), "names; StructProperty at", sorted(l[3] for l in near))
