"""Separate check of the rule of pieces, sharing only the measured places with the other programs.   python3 -B analysis/poem-blocks/coordinator_check.py > analysis/poem-blocks/coordinator_check.txt
Each border between two neighbouring characters of the poem has a block of 235 blanks or none. A piece is what lies between two blocks. Counted: borders that must change so that every piece is one character, a line end, or a run that ends with the first space it meets after its first character (or before a line end).
Where a space was passed and one block found, the block may stand before or after the space: the cheaper place is taken, for the poem and for the shuffles alike. Mark, set before running: at most 15 for the poem, at least 60 in every one of 1,000 shuffles."""
import csv,random
ENDS=('␍','␊')   # a line end is two characters, CR and LF. The first version of this program asked for a block between them, and so counted 18 borders wrongly (32 in all, over the mark of 15)
R=[r for r in csv.DictReader(open('analysis/poem-scatter/table.tsv'),delimiter='\t') if r["number on the poem's path"]!='']; R.sort(key=lambda r:int(r["number on the poem's path"]))
pl=[int(r['place']) for r in R]; ad=[r['to'] for r in csv.DictReader(open('analysis/poem-blocks/steps_table.tsv'),delimiter='\t')]
ch=[R[0]['reading']]+[r['to'] for r in csv.DictReader(open('analysis/poem-blocks/steps_table.tsv'),delimiter='\t')]
st=[]
E=lambda c: c in ENDS
for a,b in zip(pl,pl[1:]):
    d=b-a; q=[(s,(d-s)//235) for s in (1,2) if (d-s)%235==0]; assert len(q)==1,d; st.append(q[0])
def cost(st):
    INF=10**9; S={1:0}   # state: 1 = the piece so far has one character, 2 = more
    def border(S,c,n,cut):   # c before the border, n after it
        T={}
        for k,v in S.items():
            if cut: w=v+(k==2 and c!=' ' and not E(n)); m=1
            else: w=v+(0 if E(c) and E(n) else (E(c) or E(n) or (k==2 and c==' '))); m=2
            if E(c) and cut: w=v
            T[m]=min(T.get(m,INF),w)
        return T
    for i,(s,b) in enumerate(st):
        a,z=ch[i],ch[i+1]
        if s==1: S=border(S,a,z,b>0)
        else:
            opts=[(1,1)] if b>=2 else [(0,0)] if b==0 else [(1,0),(0,1)]; U={}
            for x,y in opts:
                for k,v in border(border(S,a,' ',x),' ',z,y).items(): U[k]=min(U.get(k,INF),v)
            S=U
    return min(S.values())
print('steps',len(st),'; places 1 or 2:',sum(s==1 for s,_ in st),sum(s==2 for s,_ in st)); print('borders against the rule, poem:',cost(st))
random.seed(5); z=[]
for _ in range(1000):
    o=[b for s,b in st if s==1]; t=[b for s,b in st if s==2]; random.shuffle(o); random.shuffle(t); o,t=iter(o),iter(t); z.append(cost([(s,next(o) if s==1 else next(t)) for s,_ in st]))
print('1,000 shuffles: least %d, mean %.1f'%(min(z),sum(z)/1000))
