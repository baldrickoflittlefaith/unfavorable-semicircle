"T1: is the page of the poem stored three places higher, like the Google+ post of 14 March 2016? Run from the project folder; standard library only."
import csv,re,html,math,collections,random
R=[r for r in csv.DictReader(open("analysis/poem-scatter/table.tsv"),delimiter="\t")]
S=[[float(x) for x in r["measured"].split()] for r in R if r["bytes"] in "23"];print("symbols:",len(S))
for n in ("FEND 12",):
    for l in open("analysis/poem-scatter/read_page.txt"):
        m=re.match(r"\s+(.*): byte = ([\d.]+) x level \+([\d.]+)",l)
        if m:print("  silence (128) on the scale of the letters, %-8s: %.2f; a blank rests at %.2f"%(m[1],float(m[2])*128+float(m[3]),float(m[2])*32+float(m[3])))
W={};[W.setdefault(bytes([b]).decode("cp1252"),b) for b in range(128,256) if b not in(129,141,143,144,157)]
def dec(v,s):
    try:t=bytes(int(round(x+s)) for x in v).decode("utf-8");return t if len(t)==1 else None
    except (UnicodeDecodeError,ValueError):return None
print("a) moved up by s: valid UTF-8 of",len(S))
for s in range(-8,9):print("  s=%+d: %d (%.1f%%)"%(s,k:=sum(dec(v,s) is not None for v in S),100*k/len(S)),end=";")
D=[dec(v,3) for v in S];G=[d for d in D if d]
print("\nb) of the %d valid at +3, moved back by k: signs of Windows-1252 above 127 (kinds)"%len(G))
for k in range(0,9):
    h=[d for d in G if chr(ord(d)-k) in W];print("  k=%d: %d signs, %d of %d kinds; three-byte ones %d of %d"%(k,len(h),len(set(h)),len(set(G)),sum(ord(d)>2047 for d in h),sum(ord(d)>2047 for d in G)))
bad=collections.Counter(d for d in G if chr(ord(d)-3) not in W);print("  not in the list at k=3:",[(hex(ord(d)),n) for d,n in bad.items()])
print("  not valid at +3:",[[round(x+3,2) for x in v] for v,d in zip(S,D) if d is None])
F=collections.Counter(chr(ord(d)-3) for d in G if chr(ord(d)-3) in W)
print("  kinds: %d of 123; "%len(F),"".join(sorted(F,key=W.get)));print("  absent:","".join(repr(c)[1:-1] for c in sorted(W,key=W.get) if c not in F))
import os,sys;os.path.exists("sources/web-finds/reddit-wayback/4ae3kh.md") or sys.exit("The Reddit thread 4ae3kh is missing. To fetch it: python3 tools/get_threads.py 4ae3kh")
post=open("sources/web-finds/reddit-wayback/4ae3kh.md").read()
a="\n".join(l for l in post.split("\n") if re.search(r"itemprop|http|<|>|class=|div|span",l) or any(ord(c)>160 for c in l))
h=html.unescape(open("sources/web-finds/twitter-wayback/20160622013702_unfavorablesemi_status_711024340754669568.html",encoding="utf-8",errors="replace").read())
m=re.search(r'class="TweetTextSize[^"]*tweet-text"[^>]*>(.*?)</p>',h,re.S) or re.search(r'og:description" content="(.*?)">',h,re.S);t=html.unescape(re.sub("<[^>]+>","",m.group(1)))
def kinds(x,skip):return {chr(ord(c)-3) for c in x if ord(c)>126 and c not in skip and chr(ord(c)-3) in W}
P=kinds(a,"·•”“");T=kinds(t,"“”")
def hyp(n,k,N,M):return sum(math.comb(M,j)*math.comb(N-M,n-j) for j in range(k,n+1))/math.comb(N,n)
for nm,Q in(("post",P),("tweet",T)):o=len(Q&set(F));print("c) kinds in the %s also on the page: %d of %d; page has %d of 123; chance %.1e; missing: %s"%(nm,o,len(Q),len(F),hyp(len(Q),o,123,len(F)),"".join(sorted(Q-set(F)))))
o=[r for r in R if r["bytes"]=="1" and not r["number on the poem's path"] and r["certainty"] not in("edge","faint")];v=[int(round(float(r["measured"]))) for r in o]
c=collections.Counter(v);print("d) scattered single bytes: %d, %d kinds, from %d to %d"%(len(v),len(c),min(v),max(v)))
print("  never used between 33 and 126:","".join(chr(i) for i in range(33,127) if i not in c),"; outside:",[(i,c[i]) for i in c if not 33<=i<=126])
p=[r for r in R if r["number on the poem's path"] and r["bytes"] in "23"];e=len(S)-len(p)
print("  rate for a kind: single %.2f (94 kinds), symbols %.2f (123 kinds, %d off the path); ratio %.2f"%(len(v)/94,e/123,e,len(v)/94/(e/123)))
def disp(x,n):x=list(x)+[0]*(n-len(x));m=sum(x)/n;return sum((y-m)**2 for y in x)/m
rng=random.Random(1)
for nm,C,n in(("single",c,94),("symbols",F,123)):
    d=disp([q for i,q in C.items()],n);N=sum(C.values());z=[disp(collections.Counter(rng.randrange(n) for _ in range(N)).values(),n) for _ in range(2000)]
    print("  even use, %s: chi-square %.0f for %d kinds; random %.0f, highest of 2,000 %.0f"%(nm,d,n,sum(z)/2000,max(z)))
print("  commonest signs:",[(k,n) for k,n in F.most_common(16)],[(chr(k),n) for k,n in c.most_common(12)])
print("  commonest in the post:",collections.Counter(chr(ord(x)-3) for x in a if ord(x)>126 and x not in "·•”“" and chr(ord(x)-3) in W).most_common(20));print("  tweet:","".join(sorted(T)))
for r in p:print("  replaced on the poem's path:",r["reading"],repr(dec([float(x) for x in r["measured"].split()],3)),"->",repr(chr(ord(dec([float(x) for x in r["measured"].split()],3) or "\x03")-3)))
