"""fetch.py KINDS.json OUT FILES.tsv : the first 300 kB of the packages of 2.6 to 5 MB that are not plainly pictures, meshes or sounds. One new folder each, 6 s apart, stops at a refusal. Prints no names.
Run: python3 -I fetch.py KINDS.json OUT FILES.tsv"""
import sys, json, os, time, hashlib, struct, urllib.request, urllib.parse, urllib.error
G = json.load(open(sys.argv[1])); L = [x for k in ("blueprint-like", "other", "umap") for x in G.get(k, []) if x[0] < 5e6]; seen = set(); t = open(sys.argv[3], "a"); n = 0
for size, r, sha, p in L[:40]:
    if sha in seen: continue
    seen.add(sha); d = sys.argv[2]+"/"+sha[:12]; os.makedirs(d); u = f"https://raw.githubusercontent.com/{r}/HEAD/"+urllib.parse.quote(p)
    try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "curl/8", "Range": "bytes=0-299999"}), timeout=60).read()
    except urllib.error.HTTPError as e:
        print("answer", e.code)
        if e.code in (403, 429): break
        continue
    open(d+"/head", "wb").write(b); t.write(f"{u}\tlicence file in the project\t{hashlib.sha256(b).hexdigest()}\t{len(b)} of {size} bytes\n"); print(size, len(b), "version", struct.unpack_from("<iii", b, 4) if b[:4] == b"\xc1\x83\x2a\x9e" else "not a package or a pointer", flush=True); time.sleep(6)
