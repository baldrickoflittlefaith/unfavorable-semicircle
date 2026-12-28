# 4-gram English model over A-Z0-9 (no spaces) -> table lp[a,b,c,d]=ln p(d|abc). Trained on the saved wiki prose + a word list.
import sys,re,glob,html,os,numpy as np
AL='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
def train():
    t=''
    for p in glob.glob('/tmp/work/wk/*.html')+glob.glob(os.path.dirname(os.path.abspath(__file__))+'/w_*.html'):
        x=open(p,errors='replace').read(); x=re.sub(r'<(script|style).*?</\1>','',x,flags=re.S); x=html.unescape(re.sub(r'<[^>]+>',' ',x))
        t+=re.sub(r'https?://\S+|[^A-Z0-9]','',re.sub(r'https?://\S+','',x).upper())
    for d in ('/usr/share/dict/words','/usr/share/dict/american-english','/usr/share/licenses/common/GPL-3.0-only/LICENSE.txt','/usr/share/common-licenses/GPL-3'):
        if os.path.exists(d): t+=re.sub('[^A-Z0-9]','',open(d,errors='replace').read().upper())
    for d in glob.glob('/usr/share/doc/**/*.txt',recursive=True)[:400]:
        try: t+=re.sub('[^A-Z]','',open(d,errors='ignore').read(60000).upper())
        except OSError: pass
    print('training chars',len(t),file=sys.stderr)
    a=np.array([AL.index(c) for c in t]); K=36
    p=np.full(K,1/K); 
    c1=np.bincount(a,minlength=K)+1.; p1=.9*c1/c1.sum()+.1/K
    def step(n,prev,w):
        idx=np.zeros(len(a)-n+1,int)
        for i in range(n): idx=idx*K+a[i:len(a)-n+1+i]
        C=np.bincount(idx,minlength=K**n).reshape(-1,K).astype(float); 
        q=np.tile(prev,(C.shape[0]//prev.shape[0],1)) if prev.ndim==2 else np.tile(prev,(C.shape[0],1))
        return (C+w*q)/(C.sum(1,keepdims=True)+w)
    p2=step(2,p1,5); p3=step(3,p2,8); p4=step(4,p3,10)
    p4=.97*p4+.03/K
    return np.log(p4.ravel()).astype(np.float32)
_f=os.path.dirname(os.path.abspath(__file__))+'/lm4.npy'
if os.path.exists(_f): LP=np.load(_f)
else: LP=train(); np.save(_f,LP)
def best(x,lnq):
    """x: codes 0-35, lnq: ln null prob per code (array36). returns (T,start,end): max local log likelihood ratio, English vs independent draws from q"""
    if len(x)<8: return 0,0,0
    x=np.asarray(x); l=LP[((x[:-3]*36+x[1:-2])*36+x[2:-1])*36+x[3:]]-lnq[x[3:]]
    c=np.r_[0,np.cumsum(l,dtype=np.float64)]; m=np.minimum.accumulate(c); d=c-m; e=int(d.argmax()); s=int(np.flatnonzero(c[:e+1]==m[e])[-1])
    return float(d[e]),s+3,e+3
U36=np.full(36,-np.log(36)); U26=np.r_[np.full(26,-np.log(26)),np.full(10,-np.log(26))]
T=lambda s:np.array([AL.index(c) for c in s])
if __name__=='__main__':
    for s in('THERE IS ALWAYS MORE','FREEBIRD3','HOMESICK DELOCK','I AM NOT H','ART IS A DIVERSE RANGE OF HUMAN ACTIVITIES','JALVINLOVE'): 
        s=s.replace(' ',''); print(s,best(T(s),U36)[0])
