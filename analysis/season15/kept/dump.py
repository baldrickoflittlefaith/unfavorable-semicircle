# approx byte dump. usage: dump.py noise.pkl md5prefix enc start end [width] [origin]
import pickle,sys,numpy as np
def alaw():
    t=[]
    for b in range(256):
        i=b^0x55;m=(i&15)<<4;e=(i&0x70)>>4
        v=m+8 if e==0 else (m+0x108)<<(e-1)
        t.append(v if i&0x80 else -v)
    return np.array(t)/32768
def ulaw():
    t=[]
    for b in range(256):
        i=~b&255;v=(((i&15)<<3)+0x84)<<((i&0x70)>>4);t.append((0x84-v) if i&0x80 else (v-0x84))
    return np.array(t)/32768
B=np.arange(256)
ENC={'u8':(B-128)/128,'s8':((B+128)%256-128)/128,'alaw':alaw(),'ulaw':ulaw()}
def get(pkl,k):
    d=pickle.load(open(pkl,'rb'));return [o for m,o in d.items() if m.startswith(k)][0]['a']
def tobytes(x,enc):
    T=ENC[enc];o=np.argsort(T,kind='stable');t=T[o];i=np.clip(np.searchsorted(t,x),1,255)
    j=np.where(np.abs(t[i-1]-x)<np.abs(t[i]-x),i-1,i);return o[j].astype('u1')
if __name__=='__main__':
    a=get(sys.argv[1],sys.argv[2]);enc=sys.argv[3];s,e=int(sys.argv[4]),int(sys.argv[5]);w=int(sys.argv[6]) if len(sys.argv)>6 else 48
    org=int(sys.argv[7]) if len(sys.argv)>7 else 1600
    x=a[org:,0]
    if enc=='s16':
        for i in range(s,e,w):print('%6d'%i,' '.join('%6d'%v for v in np.round(x[i:i+w]*32768)))
    else:
        b=tobytes(x,enc)
        for i in range(s,e,w):print('%5x'%i,' '.join('%02x'%v for v in b[i:i+w]))
