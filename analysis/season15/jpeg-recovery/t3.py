from joint import *
import itertools
from where import table
def renoise(d,rd,rr,s0=.008):
    d=dict(d);y=d['y']
    sd=np.sqrt(s0**2+1.1*box(rd**2,120)+.08**2*(y**2+box(y**2,2)));w=1/(2*sd**2);w[-14:]*=np.linspace(1,.02,14);d['w']=w
    z=d['wr']==0;yr=d['yr'];sr=np.sqrt(s0**2+1.1*box(rr**2,120));wr=1/(2*sr**2);wr[z]=0;wr[:8]*=.1;d['wr']=wr;return d
if __name__=='__main__':
    k='caf5ccfe';d=setup(k);q=np.load('t2_caf5ccfe.npz');L0=q['L'];e,L0,pad,out,rd,rr=anneal(d,L0,int(q['pad']),0,1,.1);d=renoise(d,rd,rr)
    r=np.load('ref_%s1.npz'%k)['P'][:,:,0].astype(int);r[127,84:]=r[126,84:];lab,sz=regions(r);reg={'topleft':lab[2,2],'top':lab[1,50],'topright':lab[2,120]}
    base=L0.copy();top=np.zeros((128,128),bool);top[:19]=1
    out_=[]
    for a,b,c in itertools.product((0,2),(0,2),(0,2,-2)):
        L=base.copy();L[:20]=1
        for g,v in zip(reg.values(),(a,b,c)):L[lab==g]=v
        S=min((anneal(d,L,p,0,1,.1)[0],p) for p in(5,6,7));R=[]
        for seed in(1,2,3):
            e,L2,pad,out,rd,rr=anneal(d,L,S[1],1.5e6.__int__(),2,.2,seed);R.append((e,seed,pad,out.round(),L2,rd,rr))
        R.sort(key=lambda t:t[0]);m=R[0];out_.append((m[0],a,b,c));print('topleft %d top %d topright %+d'%(a,b,c),'start %.0f'%S[0],'ends',[round(t[0],1) for t in R],'dc %.0f ref %.0f prior %.0f'%tuple(m[3][:3]),'pad',m[2],'bits',m[3][5],'corners now',m[4][2,2],m[4][1,50],m[4][2,120],flush=True)
        if m[0]==min(out_)[0]:np.savez('t3.npz',L=m[4],pad=m[2],e=m[0],rd=m[5],rr=m[6],w=d['w'],wr=d['wr'])
