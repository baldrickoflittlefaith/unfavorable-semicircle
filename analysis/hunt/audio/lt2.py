exec(open('lt.py').read().split("X=[(o")[0])
import subprocess,glob
S20=[(o['label'],m,o['a'].mean(1),o['count'],[i[0] for i in o['ids']],[i[1] for i in o['ids']]) for m,o in d.items() if 20 in o['seasons']]
S20+=[('char2',m,a,0,[],[]) for m,(v,a) in L.items() if v[1]=='20']
f=glob.glob('PROJECT_FOLDER/one-offs/first-channel/*DELOCK*.mp4')[0]
D=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-f','f32le','-'],capture_output=True).stdout,'<f4')
Dy=bp(D)
def rs(y,q): n=int(len(y)/q);return np.interp(np.arange(n)*q,np.arange(len(y)),y)
sp=[2**(k/24) for k in range(-48,49)]
for lb,m,x,c,ids,num in sorted(S20,key=lambda t:min(t[4] or [0])):
    y=bp(np.ascontiguousarray(x));r=[]
    for q in(1.0,):
        for k,t in T.items():
            for q in sp[24:73:2]: r.append((nc(y,rs(t,q)),k,round(q,3)))
    r.sort(reverse=True)
    # place clip in DELOCK at each speed (middle 1.5 s)
    mid=y[len(y)//4:len(y)//4+6000];w=[]
    for q in sp:
        t=rs(mid,1/q);w.append((nc(Dy,t),round(q,3)))
    w.sort(reverse=True)
    print(lb,m[:8],'n',c,'first',min(ids or [0]),'letters',[(k,q,round(a,2),round(b,1)) for (a,b),k,q in r[:2]],'DELOCK',[(q,round(a,2),round(b,1)) for (a,b),q in w[:2]],flush=True)
