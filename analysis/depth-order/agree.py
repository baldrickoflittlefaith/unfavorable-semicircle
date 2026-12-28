"""Check V2: words Whisper and Parakeet (v3 or v2) both give for the same single-word cut and treatment, in two treatments or more. python3 -I agree.py whisper.tsv parakeet.tsv"""
import sys,re,collections as C
rd=lambda p:{l.split("\t")[0]:l.rstrip("\n").split("\t")[1:] for l in list(open(p))[1:]}
w,p=rd(sys.argv[1]),rd(sys.argv[2]);ws=lambda s:set(re.findall(r"[^\W\d_]+(?:'\w+)?",s.lower()))
for src in ("depth","jalv","locus"):
    for d in ("fwd","back"):
        K=[k for k in w if k.startswith(src+"_w") and k.endswith(d+".wav")];H=C.defaultdict(list);cw,cp=C.Counter(),C.Counter()
        for k in K:
            a=ws(w[k][3])|ws(w[k][5]);b=set().union(*(ws(q) for q in p[k]));cw.update(a);cp.update(b)
            for x in a&b:H[(k.split("_")[1],x)].append(k)
        ok={k:len(v) for k,v in H.items() if len(v)>=2};print("==",src,d,"cuts x treatments",len(K),"| any Whisper text",sum(bool(ws(w[k][3])) for k in K),"| any Parakeet text",sum(any(ws(q) for q in p[k]) for k in K),"| agreed at least once",len(H),"| COUNTED (cut, word): treatments",sorted(ok.items(),key=lambda q:-q[1]))
        print("   most common Whisper",cw.most_common(8),"| Parakeet",cp.most_common(10))
    print("   whole piece, Whisper / Parakeet:")
    for k in sorted(w):
        if k.startswith(src+"_all") and k.endswith("fwd.wav") and re.search(r"_s1(\.12)?_|_s0.9_",k):print("     ",k,"|",w[k][5][:110],"|",p[k][0][:110],"|",p[k][1][:110])
