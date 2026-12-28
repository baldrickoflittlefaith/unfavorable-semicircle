import csv,re,collections,sys
S,D=sys.argv[1:]; fp={}; path={}
for l in open(S+"/fp.tsv"):
    i,h,p=l.rstrip("\n").split("\t"); fp[i]=h; path[i]=p
tr={r[0]:(r[1],r[2]) for r in csv.reader(open(D+"/tomasf-transcription-with-audio-hashes.csv",encoding="utf-8"))}
c=[i for i in tr if i in fp]; print("transcribed+fingerprinted",len(c),"hash identical to tomasf",sum(fp[i]==tr[i][0] for i in c))
lab=collections.defaultdict(collections.Counter)
for i in c: lab[fp[i]][tr[i][1]]+=1
print("our distinct clips among transcribed",len(lab),"conflicting",sum(len(x)>1 for x in lab.values()))
un=[i for i in fp if i not in tr]; k=collections.Counter(fp[i] for i in un); print("untranscribed",len(un),"distinct",len(k),"exact match to labelled",sum(n for h,n in k.items() if h in lab)); print("sizes",[n for _,n in k.most_common(40)],"singletons",sum(n==1 for n in k.values()))
