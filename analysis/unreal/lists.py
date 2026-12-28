"""Pick what to download from the project listings. usage: lists.py TREES_DIR OUT_DIR
starter-mesh.tsv  every different version of every starter-content mesh;  starter-tex.tsv  one copy of every starter-content texture
other-mesh.tsv    meshes that are not starter content (one per file name+version); other-tex.tsv  the same for textures; models.tsv  .fbx/.obj/.stl/.ply/.3ds; jpg.tsv  pictures"""
import sys, os, re, collections
src, out = sys.argv[1:3]; S = {}
for f in sorted(os.listdir(src)):
    for l in open(f"{src}/{f}", errors="replace"):
        p = l.rstrip("\n").split("\t")
        if len(p) < 3 or " blob " not in p[1]: continue
        S.setdefault(p[1].split()[-1], (p[0], p[2].strip('"')))
url = lambda b: "https://raw.githubusercontent.com/%s/HEAD/%s" % S[b]
o = collections.defaultdict(list); vers = collections.Counter(p.split("/")[-1] for _, p in S.values())
have = set(); names = set()
for b, (r, p) in S.items():
    n = p.split("/")[-1]; lo = p.lower(); st = "startercontent/" in lo or "startcontent/" in lo; bad = any(k in lo for k in ("/cooked", "saved/", "intermediate/", "deriveddata"))
    if lo.endswith(".uasset"):
        if st and re.search(r"startercontent/(props/[^/]*|architecture/[^/]*|shapes/[^/]*)$", lo) and not bad: o["starter-mesh"].append(b)
        elif st and not bad and re.search(r"/textures/|/hdri/", lo):
            if n not in have: have.add(n); o["starter-tex"].append(b)
        elif not bad and not st:
            if re.search(r"/textures?/|/t_[^/]*$|_d\.uasset$|_diffuse|_basecolor|_albedo|/images?/", lo) and n not in names: names.add(n); o["other-tex"].append(b)
            elif (re.match(r"(sm|s|sk|mesh)_", n.lower()) or re.search(r"/(static)?mesh(es)?/|/props/|/models?/|/shapes/|/geometry/", lo)) and not re.search(r"/(m|mi|mat|t|a|bp|pa|phys)_[^/]*$|material|skeleton|physics|anim|_mat\.|_n\.|texture", lo) and n not in names: names.add(n); o["other-mesh"].append(b)
    elif re.search(r"\.(fbx|obj|stl|ply|3ds|dae)$", lo) and "/lib/" not in lo: o["models"].append(b)
    elif re.search(r"\.jpe?g$", lo): o["jpg"].append(b)
for k, v in o.items():
    open(f"{out}/{k}.tsv", "w").writelines(f"{b[:12]}_{re.sub(r'[^A-Za-z0-9._-]', '_', S[b][1].split('/')[-1])}\t{url(b)}\n" for b in v); print(k, len(v))
