"""Was a fixed list of sounds used again?  Counts identical runs of L letters (L = 6 to 12) between and within seasons, against
the number that chance gives (pairs of places / 37^L, from the letter frequencies), and against a planted copy.
Usage: python3 -I reuse.py real.txt"""
import sys, collections as C, random
R=[l.split() for l in open(sys.argv[1])]
S=C.defaultdict(list)
for s,l,t in R: S[s].append(int(l))
S["7"]=S["7"][270:]                                                 # 7a says only 0 and 1
big=[s for s in S if len(set(x for x in S[s] if x<37))>=30]          # seasons with all characters
dig=['17']
def grams(seq,L,base): return C.Counter(tuple(seq[i:i+L]) for i in range(len(seq)-L+1) if max(seq[i:i+L])<base)
def matches(A,B,L,base,same=False):
    ga=grams(A,L,base); gb=ga if same else grams(B,L,base)
    m=sum(ga[g]*gb[g] for g in ga if g in gb)
    if same: m=(m-sum(ga.values()))//2                               # pairs of different places
    n=sum(ga.values()); nb=n if same else sum(gb.values())
    return m, (n*(n-1)/2 if same else n*nb)/base**L
def report(name,seqs,base,Ls):
    allseq=[]; 
    for s in seqs: allseq+= [99]*12 + S[s]
    for L in Ls:
        between=[0,0.0]
        for i,a in enumerate(seqs):
            for b in seqs[i+1:]:
                m,e=matches(S[a],S[b],L,base); between[0]+=m; between[1]+=e
        within=[0,0.0]
        for a in seqs:
            m,e=matches(S[a],S[a],L,base,True); within[0]+=m; within[1]+=e
        print(f"  {name} L={L}: between seasons {between[0]} (chance {between[1]:.1f}); within seasons {within[0]} (chance {within[1]:.1f})")
print("Seasons with all 37 sounds:",big)
report("letters",big,37,range(5,10))
report("digits, season 17",dig,10,range(9,14))
# planted: the second half of season 16 replaced by a copy of season 4's first part with 30% of videos lost
random.seed(1); src=[x for x in S['4'] if random.random()>=0.3]; h=len(S['16'])//2; S['16']=S['16'][:h]+src[:len(S['16'])-h]
print("CONTROL: season 16's second half = season 4's first part with 30% lost")
report("letters",big,37,range(5,10))
