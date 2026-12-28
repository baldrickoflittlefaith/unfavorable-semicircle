# Is 58d1586a the same file as 425f50ca, read as VOX ADPCM (4 bits a sample) instead of u-law (8 bits)? In both, the top bit of each byte is a sign.
# Also compares every pair of clips that has one file byte per sample. usage: same_file.py noise.pkl
import sys,os,pickle,itertools,numpy as np
A=os.path.dirname(os.path.abspath(__file__))+'/../ue4/firbase.npy';d=pickle.load(open(sys.argv[1],'rb'))
g=lambda k:[v for m,v in d.items() if m.startswith(k)][0]['a'][1600:].astype('f8')
def cut(x):return x[:np.nonzero(abs(x)>.02)[0][-1]+1]
def nc(a,b):
    a=a-a.mean();b=b-b.mean();N=1<<21;c=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(b,N)),N);c/=np.sqrt((a*a).sum()*(b*b).sum());o=np.argsort(-abs(c))[:3];return [(int(i if i<N//2 else i-N),round(float(c[i]),4)) for i in o]
dy=np.diff(cut(g('58d1586a')[:,0]),prepend=0)
B={k:np.sign(cut(g(k)[:,0])) for k in('425f50ca','a77b5c54','fa8ce465','d66ea459','caf5ccfe','d7eb3980','06c77a84')}
B['8f9439bb']=np.sign(cut(g('8f9439bb').reshape(-1)))
print('58d1586a sample steps against the sign of each byte clip: (shift in bytes, r); chance about 0.01')
for k,s in B.items():print('  ',k,'first half-byte',nc(dy[0::2],s),'second',nc(dy[1::2],s))
s=B['425f50ca'];print('same test in ten pieces of 425f50ca (shift found, r):',[(nc(dy[0::2],s[a:a+19000])[0][0]-a,nc(dy[0::2],s[a:a+19000])[0][1]) for a in range(0,190000,19000)])
st=[16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552]
def vox(b):
    p=i=0;o=[]
    for v in b.tolist():
        for c in(v>>4,v&15):
            q=st[i];e=q>>3
            if c&1:e+=q>>2
            if c&2:e+=q>>1
            if c&4:e+=q
            p=max(-2048,min(2047,p-e if c&8 else p+e));i=max(0,min(48,i+(-1,-1,-1,-1,2,4,6,8)[c&7]));o.append(p/2048)
    return np.array(o)
f=np.fromfile(sys.argv[2],'u1') if len(sys.argv)>2 else None
if f is not None:   # expected strength, from a real unrelated file put through both formats and the same filter
    H=np.load(A);u=[]
    for b in range(256):
        i=~b&255;t=(((i&15)<<3)+0x84)<<((i&0x70)>>4);u.append((0x84-t if i&0x80 else t-0x84)/32768)
    print('a real file put through both formats:',nc(np.diff(np.convolve(vox(f),H,'same'),prepend=0)[0::2],np.sign(np.convolve(np.array(u)[f],H,'same')))[:1])
R=[]
for a,b in itertools.combinations(B,2):r=nc(B[a],B[b]);R.append((abs(r[0][1])*np.sqrt(min(len(B[a]),len(B[b]))),a,b,r[0]))
print('pairs of byte clips',len(R),'strongest (z, clips, shift and r):');[print('  %.1f'%q[0],*q[1:]) for q in sorted(R,reverse=True)[:5]]
