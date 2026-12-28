"""Where does one series end and the next begin?
Run: nice python3 -I analysis/original-series/parts/breaks.py > analysis/original-series/parts/breaks.txt

Places tested: every join between the community's seasons; every pause of 20 minutes or more inside a season; every place inside a
season where the kind of sound changes for good; and the biggest colour jump inside each season of 400 or more videos.
Signs at a place:
  PAUSE    at least 20 minutes AND at least 30 times the run's usual step, in BOTH clocks (upload time and file time)
  SOUND    the kinds of sound differ (0/1 only, digits only, all characters, silence, noise ...), up to 100 videos each side
  PACE     the usual step (median) changes by more than half as much again
  MIX      the mix of colours (up to 100 videos each side) differs more than at 99% of ordinary places in the same seasons ("jump").
           Below 95% is "carries on". Under 20 videos on a side: "few"
  PALETTE  what share of the next videos (up to 200) have a colour already used, within 15 levels, anywhere earlier in the run before?
           "new" when that is under 95% and also lower than at 95% of ordinary places in the run before (only earlier videos count there too);
           "reused" when it is 95% or more; otherwise "unclear"
  ROWS     does the piece after the place match an earlier row before it? Only shown where ordinary places pass that test clearly
VERDICT
  break        PAUSE and PALETTE new; or PAUSE and SOUND; or SOUND and PALETTE new
  no break     sound the same and PALETTE reused, whatever the pause; or no pause and no change of sound (one picture can hold an edge)
  can't tell   anything else
A slowdown is never a break by itself, and a jump in MIX is not either: it is shown for information.

HISTORY: the first version of this rule was written before its results and used MIX where PALETTE now stands (output: breaks-first-pass.txt).
It left 13 places undecided, because streaky pictures jump all the time and small pieces are too few to compare. PALETTE was added after
seeing that. The new rule changes these verdicts: see the end of the output.
"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
R,late=load(); n=len(R); X=np.array([r["rgb"] for r in R],float); S=np.array([r["season"] for r in R])
print("videos",n,"; files rewritten later, put back by upload time:",[(r["title"],"season",r["season"],f(r["up"])) for r in late])
def pauses(key):
    t=np.sort([r[key] for r in R]); return [(int(a),int(b)) for a,b in zip(t,t[1:]) if b-a>=1200]
A,B=pauses("up"),pauses("file"); both=[(max(a,c),min(b,d)) for a,b in A for c,d in B if min(b,d)-max(a,c)>=1200]
lone=[(f(a),f(b)) for a,b in A if not any(min(b,d)-max(a,c)>=1200 for c,d in B)]+[(f(a),f(b),"file clock") for a,b in B if not any(min(b,d)-max(a,c)>=1200 for c,d in A)]
print("pauses of 20 min or more: upload clock",len(A),"file clock",len(B),"in both",len(both),"; in one clock only:",lone)
# Where each pause falls in our order: after the last video whose file time is before it
F=np.array([r["file"] for r in R]); place={}
for a,b in both: place[int((F<=(a+b)/2).sum())]=(b-a)
joins=[i for i in range(1,n) if S[i]!=S[i-1]]
def mix(v): return {k for k,c in C.Counter(r["kind"] for r in v).items() if c>=max(1,.02*len(v))}
def group(m):
    if m&{"letter"}: return "all characters"
    if m=={"01"}: return "0 and 1"
    if m<={"01","digit"}: return "digits"
    return "+".join(sorted(m))
def side(i,k=100):
    s0,s1=S[i-1],S[i]; a=max(np.flatnonzero(S==s0)[0],i-k); b=min(np.flatnonzero(S==s1)[-1]+1,i+k); return a,b
sound=[]   # inside a season: does the run of one kind end for good?
for s in sorted(set(S)):
    j=np.flatnonzero(S==s)
    if len(j)<80: continue
    g=[group(mix([R[q] for q in j[p-40:p]]))!=group(mix([R[q] for q in j[p:p+40]])) for p in range(40,len(j)-39)]
    k=[p+40 for p,x in enumerate(g) if x]
    if k:
        last=[p for p in range(40,len(j)-39) if len({group(mix([R[q] for q in j[a:a+40]])) for a in (p-40,)}|{group(mix([R[q] for q in j[p:p+40]]))})>1]
        first_new=next((int(j[q]) for q in range(len(j)) if R[j[q]]["kind"] in("letter","whole","digit") and R[j[0]]["kind"]=="01"),None)
        print("season",s,"sound groups change near positions",k[0],"to",k[-1]); 
        if first_new: sound.append(first_new)
def D(i,k): a,b=max(0,i-k),min(n,i+k); return energy(X[a:i],X[i:b])
special=set(joins)|set(place)|set(sound)
import functools
@functools.lru_cache(None)
def ordinary(s,k):
    j=np.flatnonzero(S==s); lo,hi=j[0]+k,j[-1]+1-k; q=[p for p in range(lo,hi+1,max(1,(hi-lo)//400)) if all(abs(p-x)>=k for x in special if x not in(j[0],j[-1]+1))]
    return [(p,D(p,k)) for p in q]
jump=[]
for s in sorted(set(S)):
    if (S==s).sum()>=400:
        j=np.flatnonzero(S==s); q=[(D(p,100),p) for p in range(j[0]+100,j[-1]-98,3)]; d,p=max(q); p=max((D(x,100),x) for x in range(max(j[0]+100,p-3),min(j[-1]-98,p+4)))[1]
        if not any(abs(p-x)<60 for x in special): jump.append(int(p))
# Row test: 60 videos after the place against those before, at every distance 15 to 200; how much better is the best distance than the middling one?
def rows(i,src=None,m=60):
    s=src if src is not None else i; c=[]
    for L in range(15,201):
        k=min(L,m)
        if i-L<0 or s+k>n: continue
        d=((X[s:s+k]-X[i-L:i-L+k])**2).sum(1); c.append(np.minimum(d,d2).mean())
    c=np.array(c); return (np.median(c)-c.min())/max(np.median(c),1e-9)
def share(a,b): return float(np.mean([(((b-x)**2).sum(1)<=225).any() for x in a]))
@functools.lru_cache(None)
def earlier(s,end,m):
    """ordinary places in the run before: share of the next m colours seen earlier in that run"""
    lo=np.flatnonzero(S==s)[0]; q=np.unique(np.linspace(lo+max(20,(end-lo)//4),end-m,40).astype(int)) if end-m>lo+20 else []
    return [share(X[p:p+m],X[lo:p]) for p in q]
rowref={}
rng=np.random.default_rng(1)
for s in sorted(set(S)):
    j=np.flatnonzero(S==s)
    if len(j)<500: continue
    d2=2*X[j].var(0).sum(); q=np.arange(j[0]+200,j[-1]-61,max(1,(len(j)-261)//300)); real=[rows(p) for p in q]; far=[]
    for p in q:
        o=[x for x in q if abs(x-p)>=min(400,len(j)//3)]
        if o: far.append(rows(p,int(rng.choice(o))))
    a=np.mean([[x>y for y in far] for x in real]) if far else .5; rowref[s]=(a,np.array(real),np.array(far),d2)
print("\nROWS: how often the true next piece fits an earlier row better than a piece from elsewhere in the same season (50% = no use, over 80% = usable)")
print("  ",{int(s):f"{100*v[0]:.0f}%" for s,v in rowref.items()})
out=[]
for i in sorted(special|set(jump)):
    s0,s1=int(S[i-1]),int(S[i]); a,b=side(i); k=min(i-a,b-i,100); pre,post=R[a:i],R[i:b]
    step=lambda v:float(np.median(np.diff(sorted(r["up"] for r in v)))) if len(v)>2 else None
    p0,p1=step(pre),step(post); gap=place.get(i,0); st=max([p for p in(p0,p1) if p] or [1]); pause=bool(gap>=1200 and gap>=30*max(st,1))
    g0,g1=group(mix(pre)),group(mix(post)); snd=g0!=g1
    pace=bool(p0 and p1 and max(p0,p1)/max(min(p0,p1),.5)>1.5)
    if k>=20:
        d=D(i,k); ref=[v for s in {s0,s1} for _,v in ordinary(s,k)]; pc=100*np.mean([v<d for v in ref]) if len(ref)>=20 else None
    else: d,pc=None,None
    col="few" if pc is None else "jump" if pc>=99 else "carry on" if pc<95 else "unclear"
    row="";
    for s in {s0,s1}:
        if s in rowref and rowref[s][0]>=.8 and b-i>=60 and i-a>=60:
            d2=rowref[s][3]; w=rows(i); row+=f"{'fits' if w>np.quantile(rowref[s][1],.05) and w>np.median(rowref[s][2]) else 'no fit'} ({w:.2f}; usual {np.median(rowref[s][1]):.2f}, elsewhere {np.median(rowref[s][2]):.2f}) "
    J=col=="jump"; lo=int(np.flatnonzero(S==s0)[0]); hi=int(np.flatnonzero(S==s1)[-1])+1; m=min(200,hi-i); fw=share(X[i:i+m],X[lo:i]); bw=share(X[max(lo,i-200):i],X[i:hi]); er=earlier(s0,i,m) if i-lo-m>=20 else earlier(s0,i,max(1,(i-lo)//4)) if i-lo>=30 else []
    pal="reused" if fw>=.95 else "new" if (not er or fw<np.quantile(er,.05)) else "unclear"; new=pal=="new"; first=v0=None
    v1="break" if (pause and (J or snd)) or (snd and J) else "no break" if (col=="carry on" and not snd) or (J and not pause and not snd) else "can't tell"
    v="break" if (pause and (new or snd)) or (snd and new) else "no break" if not snd and (pal=="reused" or not pause) else "can't tell"
    row=f"{pal}: {100*fw:.0f}% (back {100*bw:.0f}%; usual {100*np.median(er):.0f}%, lowest twentieth {100*np.quantile(er,.05):.0f}%)\t"+row if er else f"{pal}: {100*fw:.0f}% (back {100*bw:.0f}%)\t"+row
    out.append((i,s0,s1,i-int(np.flatnonzero(S==s0)[0]),R[i-1],R[i],gap,p0,p1,g0,g1,snd,pace,d,pc,col,row,v,pause,v1,pal,fw,pace))
print("\nplace\tseasons\tafter video no.\tlast before\tfirst after\tpause min\tsteps s\tsound before > after\tpace\tcolour distance\tthan ordinary\tmix\tpalette\trows\tVERDICT")
for i,s0,s1,w,a,b,gap,p0,p1,g0,g1,snd,pace,d,pc,col,row,v,pause,*_ in out:
    print(f"{i}\t{s0}>{s1}\t{w}\t{a['title']} {f(a['up'])}\t{b['title']} {f(b['up'])}\t{gap/60:.0f}{'*' if pause else ''}\t{p0}/{p1}\t{g0+' > '+g1 if snd else 'same ('+g0+')'}\t{'changes' if pace else 'same'}\t{'' if d is None else round(d,1)}\t{'' if pc is None else f'{pc:.1f}%'}\t{col}\t{row}\t{v}")
print("\nplaces tested",len(out),C.Counter(o[17] for o in out))
print("\nchanged by the PALETTE rule:"); [print("  place",o[0],f"{o[1]}>{o[2]}",o[19],"->",o[17]) for o in out if o[19]!=o[17]]
import json; json.dump([dict(place=o[0],before=o[1],after=o[2],inside=o[3],verdict=o[17],pause=round(o[6]/60,1),colours=o[15],pct=o[14],sound=bool(o[11]),palette=o[20],reused=round(100*o[21]),pace=o[22],step_before=o[7],step_after=o[8],before_sound=o[9],after_sound=o[10],is_pause=o[18]) for o in out],open(os.path.dirname(os.path.abspath(__file__))+"/breaks.json","w"),indent=0)
