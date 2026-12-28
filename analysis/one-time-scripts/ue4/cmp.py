import pickle,collections,math
T,voc=pickle.load(open('vocab.pkl','rb'));df=collections.Counter(n for t in T.values() for n in set(t[4]));N=len(T)
url={l.split()[0]:'/'.join(l.split()[1].split('/')[3:]) for l in open('urls.txt')}
for f,lim in(('fa',7),('d6',12.5),('8f',99)):
    D=[w[0] for p,L,w in pickle.load(open('final_%s.pkl'%f,'rb')) if w and w[2]<lim];S=set(D);print('==',f,len(S))
    w=lambda n:math.log(N/(df[n]+1))
    R=[]
    for k,t in T.items():
        t4=set(x for x in t[4] if not x.startswith('/'));
        if len(t4)<40:continue
        i=sum(w(n) for n in S&t4);R.append((i/(sum(w(n) for n in S|t4)),len(S&t4),k,t))
    R.sort(key=lambda r:-r[0])
    for r in R[:7]:print('%.2f shared %d of %d, ver %d imp %d exp %d'%(r[0],r[1],len(r[3][4]),r[3][0],r[3][2],r[3][3]),url[r[2]])
    # version
    vs=collections.defaultdict(lambda:[0,collections.Counter()])
    for t in T.values():
        if len(t[4])>100 and 'SimpleConstructionScript' in t[4] and 'K2Node_Event' in t[4]:vs[t[0]][0]+=1;vs[t[0]][1].update(t[4])
    for v,(n,c) in sorted(vs.items()):
        if n>20:
            core=[x for x in c if c[x]>.97*n and not x.startswith('/')];mis=[x for x in core if x not in S];print(' ver',v,'n',n,'core names',len(core),'missing in clip',len(mis),mis[:9])
