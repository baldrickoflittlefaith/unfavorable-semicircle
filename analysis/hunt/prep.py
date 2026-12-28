import csv,re,sys
P,S,H=sys.argv[1:]
T={r["youtube_id"]:r for r in csv.DictReader(open(P+"/transcripts/retranscribed.csv",encoding="utf-8"))}
path={}
for l in open(S+"/fp.tsv"): i,h,p=l.rstrip("\n").split("\t"); path[i]=p
w=csv.writer(open(H+"/videos.csv","w",newline="",encoding="utf-8")); w.writerow("series,order,season,time_utc_epoch,title,number,char,r,g,b,youtube_id,audio_md5,path".split(","))
n=0
for m in csv.reader(l for l in open(P+"/transcripts/original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")):
    if len(m)<8: continue
    i=re.sub(r"(\.f\d+)?\.\w+$","",m[7])[-11:]; r=T[i]; w.writerow(["unnamed",int(m[0]),int(m[1]),m[2],r["title"],r["title"][1:],r["transcript"],*m[3:6],i,r["audio_md5"],path[i]]); n+=1
b=sorted((int(m[1]),r) for r in T.values() for m in [re.fullmatch(r"♐BRILL (\d+)",r["title"])] if m)
for k,r in b: w.writerow(["brill",k,"","",r["title"],k,r["transcript"],"","","",r["youtube_id"],r["audio_md5"],path[r["youtube_id"]]])
print(n,len(b))
# Then run analysis/original-series/fix_season_26.py on the copy in analysis/: the community's season 26 is wrong.
