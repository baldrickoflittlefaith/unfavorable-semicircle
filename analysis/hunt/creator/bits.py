# 0/1 seasons, digit season, and Base64/Base32/Base36 readings. Statistic: longest printable-ASCII run and local English likelihood ratio.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; from lm import *
import zlib,string
N=0;res=[]
def lng(ok):  # longest true run
    e=np.flatnonzero(np.r_[True,~ok,True]); return int(np.diff(e).max()-1), int(e[np.argmax(np.diff(e))])
def bytes_try(b,label):
    """text test: letters/space/digits/.,'! run. Chance under uniform bytes: n*p^L"""
    global N
    N+=1; b=np.asarray(b,np.uint8); good=np.zeros(256,bool); good[[ord(c) for c in string.ascii_letters+string.digits+' .,!?\'-\n']]=True
    L,s=lng(good[b]); p=good.mean(); res.append((np.log(max(len(b),1))+L*np.log(p),L,label,bytes(b[s:s+L]).decode('latin1')))
def eng(x,q,label):
    global N
    N+=1; s,a,b=best(x,q); res.append((np.log(max(len(x),1))-s,round(s,1),label,''.join(AL[c] for c in x[max(0,a-3):b][:60])))
SIG=[b'PK\x03\x04',b'Rar!',b'7z\xbc\xaf',b'\x89PNG',b'\xff\xd8\xff',b'GIF8',b'%PDF',b'\x1f\x8b\x08',b'RIFF',b'OggS',b'ID3',b'BZh',b'http',b'www.',b'\x7fELF',b'MZ\x90']
def sig(by_,label):
    b=bytes(np.asarray(by_,np.uint8)); 
    h=[(s,b.find(s)) for s in SIG if len(s)>=4 and s in b]; 
    if h: print('SIGNATURE',label,h)
def pack(bits,n,off=0,lsb=False):
    m=(len(bits)-off)//n; g=bits[off:off+m*n].reshape(m,n); 
    if lsb: g=g[:,::-1]
    return g@(1<<np.arange(n)[::-1])
B={f's{s}':''.join(r['c'] for r in by[s]) for s in(6,9,10)}; B['s7a']=''.join(r['c'] for r in by[7][:270]); B['all01']=B['s6']+B['s7a']+B['s9']+B['s10']
num={}
b64=string.ascii_uppercase+string.ascii_lowercase+string.digits+'+/'
for n,s in B.items():
    x=np.array([int(c) for c in s])
    for d in(1,-1):
      for inv in(0,1):
        z=x[::d]^inv
        for tr in('raw','xor1','cumxor','deint','man'):
            y={'raw':z,'xor1':z[1:]^z[:-1],'cumxor':np.cumsum(z)&1,'deint':np.r_[z[::2],z[1::2]],'man':z[::2]}[tr]
            for lsb in(0,1):
                for off in range(8):
                    v=pack(y,8,off,lsb)
                    for shf in(0,3,-3): bytes_try((v+shf)%256,f'{n} dir{d} inv{inv} {tr} 8bit lsb{lsb} off{off} shift{shf}')
                    sig(v,f'{n} {d} {inv} {tr} {lsb} {off}')
                    if off<7:
                        v=pack(y,7,off,lsb)
                        for shf in(0,3,-3): 
                            w=(v+shf)%128; N+=1; good=np.zeros(128,bool); good[[ord(c) for c in string.ascii_letters+string.digits+" .,!?'-\n"]]=True; L,s0=lng(good[w]); res.append((np.log(len(w))+L*np.log(good.mean()),L,f'{n} {d} {inv} {tr} 7bit {lsb} {off} {shf}',bytes(w[s0:s0+L].astype(np.uint8)).decode('latin1')))
                    if off<6: # Base64 values -> base64 characters, case-folded; and -> A-Z0-9 directly
                        v=pack(y,6,off,lsb)
                        t=v[v<62]; f_=np.array([AL.index(c.upper()) for c in b64[:62]]); q=np.log(np.r_[np.full(26,2/62),np.full(10,1/62)])
                        for k in(0,3,-3): eng(f_[(t+k)%62],q,f'{n} {d} {inv} {tr} b64chars {lsb} {off} {k}')
                        t=v[v<36]
                        for k in range(36): eng((t+k)%36,U36,f'{n} {d} {inv} {tr} 6bit->A-Z0-9 {lsb} {off} +{k}')
                    if off<5:
                        v=pack(y,5,off,lsb); t=v[v<26]
                        for k in range(26): eng((t+k)%26,U26,f'{n} {d} {inv} {tr} 5bit A-Z {lsb} {off} +{k}')
                        bau='_E_A_SIU_DRJNFCKTZLWHYPQOBG_MXV_'; t=np.array([AL.index(bau[c]) for c in v if bau[c]!='_']); 
                        q=np.full(36,-20.); q[:26]=-np.log(26); eng(t,q,f'{n} {d} {inv} {tr} baudot {lsb} {off}')
                        bac='ABCDEFGHIKLMNOPQRSTUWXYZ'; t=np.array([AL.index(bac[c]) for c in v if c<24]); q=np.full(36,-20.); q[[AL.index(c) for c in bac]]=-np.log(24); eng(t,q,f'{n} {d} {inv} {tr} bacon24 {lsb} {off}')
# digits season
x=np.array([int(r['c']) for r in by[17]])
q10=lambda codes,p: None
for d in(1,-1):
    z0=x[::d]
    for tr in('raw','diff','comp')+tuple(f'+{K}' for K in range(1,10)):
        z=z0 if tr=='raw' else (z0[1:]-z0[:-1])%10 if tr=='diff' else 9-z0 if tr=='comp' else (z0+int(tr))%10
        for off in(0,1):
            m=(len(z)-off)//2; v=z[off:off+2*m].reshape(-1,2)@[10,1]
            for base,name in((1,'A=01'),(0,'A=00')):
                t=(v-base); t=t[(t>=0)&(t<26)]
                for k in range(26): eng((t+k)%26,U26,f's17 {d} {tr} pairs {name} off{off} +{k}')
            t=(v%26); q=np.log(np.bincount(np.arange(100)%26,minlength=26)/100)
            for k in range(26):
                qq=np.full(36,-20.); qq[(np.arange(26)+k)%26]=q; eng((t+k)%26,qq,f's17 {d} {tr} pairs%26 off{off} +{k}')
            t=v%36; q=np.log(np.bincount(np.arange(100)%36,minlength=36)/100)
            for k in range(36):
                qq=np.zeros(36); qq[(np.arange(36)+k)%36]=q; eng((t+k)%36,qq,f's17 {d} {tr} pairs%36 off{off} +{k}')
            t=v[(v>=65)&(v<=90)]-65; eng(t,U26,f's17 {d} {tr} ascii2 off{off}')
            pol='ABCDEFGHIKLMNOPQRSTUVWXYZ'; r_,c_=v//10,v%10; ok=(r_>=1)&(r_<=5)&(c_>=1)&(c_<=5); q=np.full(36,-20.); q[[AL.index(c) for c in pol]]=-np.log(25)
            for tt in(0,1): 
                a_,b_=(r_,c_) if not tt else (c_,r_); eng(np.array([AL.index(pol[(p-1)*5+q_-1]) for p,q_ in zip(a_[ok],b_[ok])]),q,f's17 {d} {tr} polybius off{off} t{tt}')
        for off in range(3):
            m=(len(z)-off)//3; v=z[off:off+3*m].reshape(-1,3)@[100,10,1]; w=v[v<256]; bytes_try(w,f's17 {d} {tr} dec bytes off{off}'); bytes_try(v%256,f's17 {d} {tr} %256 off{off}')
# alphanumeric seasons as Base64 / Base32 / Base36 numbers
b32='ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'; b64i={c:i for i,c in enumerate(b64)}
for s in(2,3,4,5,7,8,11,13,14,16,24,25,19):
    L=by[s][270:] if s==7 else by[s]
    st=''.join(r['c'] for r in L if r['c'] in AL)
    for d in(1,-1):
        for k in range(36):
            u=''.join(AL[(AL.index(c)+k)%36] for c in st[::d])
            for nm,tab,n in(('b64up',{c:b64i[c] for c in AL},6),('b64low',{c:b64i[c.lower()] for c in AL},6),('b32',{c:b32.index(c) for c in b32},5)):
                v=np.array([tab[c] for c in u if c in tab]); bits=((v[:,None]>>np.arange(n)[::-1])&1).ravel()
                for off in range(0,8): 
                    w=pack(bits,8,off); 
                    if len(w): 
                        # non-uniform bytes: use empirical printable rate from bit pattern -> estimated p from the data itself
                        N+=1; good=np.zeros(256,bool); good[[ord(c) for c in string.ascii_letters+string.digits+" .,!?'-\n"]]=True; g=good[w]; p=max(g.mean(),1/len(g)); Ln,s0=lng(g); res.append((np.log(len(w))+Ln*np.log(min(p,.99)),Ln,f's{s} {d} +{k} {nm} off{off}',bytes(w[s0:s0+Ln].astype(np.uint8)).decode('latin1'))); sig(w,f's{s} {d} +{k} {nm} {off}')
            c=[AL.index(a) for a in u]
            for off in(0,1):
                w=np.array([c[i]*36+c[i+1] for i in range(off,len(c)-1,2)]); w8=w[w<256]
                if len(w8)>4: bytes_try(w8,f's{s} {d} +{k} base36 pair<256 off{off}')
                bytes_try(w%256,f's{s} {d} +{k} base36 pair%256 off{off}') if len(w) else 0
res.sort(key=lambda r:r[0]); print('tries',N)
for r in res[:14]: print('E=%.3g'%(np.exp(r[0])*N),r)
