"""The two results that pass, counted again with the standard library only: length against an even draw.   python3 -B coordinator_check.py (from the project folder)"""
import csv,random,glob,re,gzip
T=[r for r in csv.reader(open("analysis/names-page/titles.tsv"),delimiter="\t")]; print("columns:",T[0]); W=sorted({w for r in T[1:] for w in re.findall(r"[A-Z]{2,}",r[0])}); print(len(W),"words in titles.tsv, mean length %.2f"%(sum(map(len,W))/len(W)))
for f in glob.glob("analysis/hunt/kept/dictionary/**",recursive=True):
    try: L=[l.split("/")[0].strip() for l in (gzip.open if f.endswith("gz") else open)(f,"rt",encoding="utf8",errors="ignore")]
    except IsADirectoryError: continue
    L=[l for l in L if re.fullmatch("[a-z]{2,}",l)]
    if len(L)<1000: continue
    random.seed(1); m=sum(map(len,W))/len(W); d=[sum(len(random.choice(L)) for _ in W)/len(W) for _ in range(5000)]; print(f.split("/")[-1],len(L),"entries; draws mean %.2f, lowest %.2f; as short as the titles: %d of 5000"%(sum(d)/5000,min(d),sum(x<=m for x in d)))
