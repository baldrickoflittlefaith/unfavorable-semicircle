# find the block of JPEG headers (5 x [FF C4 table, FF DA scan] + FF DA) in 06c77a84 with a template made from the JPEG standard. usage: hdr.py noise.pkl
import sys,os,pickle,numpy as np
A=os.path.dirname(os.path.abspath(__file__))+'/';d=pickle.load(open(sys.argv[1],'rb'));H=np.load(A+'../ue4/firbase.npy')
sys.path.insert(0,A+'../ue4');sys.argv=['x',sys.argv[1]];import clips as C
def seg(tc,cid,ss,se,al):return [255,0xC4,0,20,tc,1]+[0]*15+[0]+[255,0xDA,0,8,1,cid,tc&15,ss,se,al]
T=[]
for tc,cid,ss,se,al in((0x10,1,1,5,2),(0x11,3,1,63,1),(0x11,2,1,63,1),(0x10,1,6,63,2),(0x10,1,1,63,0x21)):T+=seg(tc,cid,ss,se,al)+[127,127]
T+=[255,0xDA,0,12,3,1,0,2,0,3,0,0,0,0x10]
for k,e in(('caf5ccfe','u8'),('d7eb3980','alaw'),('06c77a84','alaw')):
    x=[v for m,v in d.items() if m.startswith(k)][0]['a'][1600:,0].astype('f8')[:12600]
    t=np.convolve(C.TAB[e][T]-C.TAB[e][0],H,'same');t-=t.mean();n=len(t);X=np.lib.stride_tricks.sliding_window_view(x,n);X=X-X.mean(1,keepdims=True)
    r=(X@t)/np.sqrt((X**2).sum(1)*(t@t)+1e-9);o=np.argsort(-r)[:5];print(k,'headers',n,'bytes; best',[(int(i),round(float(r[i]),3)) for i in o],'median |r| %.3f, positions tried %d'%(np.median(abs(r)),len(r)),'=> DC scan ends at',int(o[0]),', refinement starts at',int(o[0])+n)
