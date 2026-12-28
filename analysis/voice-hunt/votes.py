"""votes.py CODEDIR ITEMS.tsv PARAKEET.tsv OUT.tsv: per window and recogniser, share of the 30 treatments with any text, and the most repeated content words (4+ letters) with their share"""
import sys,re,collections
I={l.split("\t")[0]:l.split("\t")[5] for l in open(sys.argv[2])}; W=[l.rstrip("\n").split("\t") for l in open(sys.argv[1]+"/vote-windows.tsv")]; T=collections.defaultdict(list)
for l in open(sys.argv[3]).readlines()[1:]:
    f,a,b=l.rstrip("\n").split("\t"); m=re.match(r"(\w{8})_(\w+?)_([\d.]+)_s",f); T[m.group(1),m.group(2),float(m.group(3))].append((a,b))
ST=set("yeah that this with have just like what know your they there going gonna thank about because".split()); o=open(sys.argv[4],"w"); o.write("kind\tname\tch\tstart\tn\tv3_text\tv3_top\tv2_text\tv2_top\tboth\n")
for k,i,c,s,l,sp in W:
    t=T.get((i,c,float(s)),[]); r=[k,I[i][:22],c,s,str(len(t))]; S=[]
    if not t: continue
    for q in (0,1):
        C=collections.Counter(w for x in t for w in set(re.findall(r"[a-z']{4,}",x[q].lower()))-ST); S.append(C); r+=[f"{sum(bool(x[q].strip()) for x in t)/len(t):.2f}"," ".join(f"{w}:{n/len(t):.2f}" for w,n in C.most_common(5))]
    r.append(" ".join(f"{w}:{(S[0][w])/len(t):.2f}/{S[1][w]/len(t):.2f}" for w in sorted(set(S[0])&set(S[1]),key=lambda w:-min(S[0][w],S[1][w]))[:5])); o.write("\t".join(r)+"\n"); print(" | ".join(r))
