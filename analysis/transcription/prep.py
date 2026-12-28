import pickle,sys,csv,json,shutil,collections,os,subprocess
S,V=sys.argv[1:]; A,lab,mem,path=pickle.load(open(S+"/clips.pkl","rb")); R=pickle.load(open(S+"/rec.pkl","rb"))
rows=list(csv.DictReader(open(V+"/../transcripts/retranscribed.csv",encoding="utf-8")))
g=collections.defaultdict(list); [g[r["audio_md5"]].append(r["title"]) for r in rows if r["status"]=="unresolved"]
for h,t in g.items(): print("unresolved",h[:8],t,path[mem[h][0]].split("/")[-1])
for h in lab:
    if lab[h]=="3" or lab[h] in("buzz","loud tone"): print(lab[h],h[:8],len(mem[h]),len(A[h])/16000,round(A[h].std(),4),path[mem[h][0]].split("/")[-1])
one=sorted([r for r in R if r[0][1]>.95 and r[0][3]<1],key=lambda r:r[0][0])
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
old=collections.defaultdict(collections.Counter)
for r in rows:
    if r["old_transcript"] and r["transcript"] in AL and r["transcript"] and r["status"] in("corrected","confirmed"): old[r["transcript"]][r["old_transcript"]]+=1
tot=collections.Counter(r["transcript"] for r in rows if r["status"]!="kept (not checked)")
seg=[dict(letter=c,start=round(r[0][0],3),length=round(r[0][3],3),videos=tot[c],old=dict(old[c])) for c,r in zip(AL,one)]
json.dump(seg,open(V+"/review/segments.json","w"),indent=1)
print([ (s["letter"],s["videos"],s["old"]) for s in seg if set(s["old"])!={s["letter"]}])
al=[h for h in lab if len(lab[h])==36][0]; p=[q for i,q in path.items() if i=="9zdcg1wzGYU"][0]; shutil.copy2(p,V+"/review/source/"); print(p)
subprocess.run(["ffprobe","-v","error","-select_streams","a","-show_entries","stream=sample_rate,channels,codec_name","-of","csv",p])
