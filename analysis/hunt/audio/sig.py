exec(open('d6.py').read().split("if __name__")[0])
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
SIG=[b'\x0e\x1f\xba\x0e\x00\xb4\x09\xcd\x21\xb8\x01\x4c\xcd\x21This program cannot be run in DOS mode.\r\r\n$',
 b'\xba\x10\x00\x0e\x1f\xb4\x09\xcd\x21\xb8\x01\x4c\xcd\x21\x90\x90This program must be run under Win32\r\n$',
 b'This program cannot be run in DOS mode.',b'MZ\x90\x00\x03\x00\x00\x00\x04\x00\x00\x00\xff\xff\x00\x00\xb8\x00\x00\x00\x00\x00\x00\x00@',
 b'KERNEL32.dll\x00',b'KERNEL32.DLL\x00',b'LoadLibraryA\x00',b'GetProcAddress\x00',b'ExitProcess\x00',b'GetModuleHandleA\x00',b'VirtualProtect\x00',b'MSVCRT.dll\x00',b'msvcrt.dll\x00',b'USER32.dll\x00',b'mscoree.dll\x00',b'_CorDllMain\x00',b'_CorExeMain\x00',b'DisableThreadLibraryCalls\x00',b'libSystem.B.dylib',b'__mh_execute_header',b'/usr/lib/dyld\x00',b'__TEXT\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00',b'__LINKEDIT\x00\x00\x00\x00\x00\x00',
 b'V\x00S\x00_\x00V\x00E\x00R\x00S\x00I\x00O\x00N\x00_\x00I\x00N\x00F\x00O\x00',b'S\x00t\x00r\x00i\x00n\x00g\x00F\x00i\x00l\x00e\x00I\x00n\x00f\x00o\x00',b'C\x00o\x00m\x00p\x00a\x00n\x00y\x00N\x00a\x00m\x00e\x00',b'F\x00i\x00l\x00e\x00V\x00e\x00r\x00s\x00i\x00o\x00n\x00',
 b'M\x00i\x00c\x00r\x00o\x00s\x00o\x00f\x00t\x00',b'<?xml version="1.0" encoding=',b'urn:schemas-microsoft-com:asm.v1',b'http://www.w3.org/',b'http://ns.adobe.com/xap/1.0/',b'Adobe Photoshop',b'<rdf:RDF xmlns:rdf=',b'http://crl.verisign.com/',b'http://schemas.microsoft.com/',b'Copyright (c) ',b'All rights reserved',b'Microsoft Corporation',b'.text\x00\x00\x00',b'\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR',b'JFIF\x00\x01',b'PK\x03\x04\x14\x00\x00\x00\x08\x00',b'%PDF-1.4',b'/Type /Page',b'/Filter /FlateDecode',b'java/lang/Object',b'\x7fELF\x01\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00',b'Lavc',b'LAME3.9',b'ID3\x03\x00',b'BlizzardEntertainment',b'UnityEngine',b'Assembly-CSharp',b'Hearthstone',b'com.apple.',b'NSObject',b'Content-Type: text/',b'function(',b'0123456789ABCDEF',b'0123456789abcdef',b'ABCDEFGHIJKLMNOPQRSTUVWXYZ',b'abcdefghijklmnopqrstuvwxyz',b'\x10\x11\x12\x13\x14\x15\x16\x17\x18\x19\x1a\x1b\x1c\x1d\x1e\x1f\x20\x21\x22\x23']
def ncc(x,t):
    n=len(t);t=t-t.mean();tn=np.sqrt((t*t).sum())
    if tn<1e-6 or len(x)<n:return None
    N=1<<int(np.ceil(np.log2(len(x)+n)))
    c=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(t,N)),N)[:len(x)-n+1]
    cs=np.concatenate([[0],np.cumsum(x,dtype='f8')]);c2=np.concatenate([[0],np.cumsum(x.astype('f8')**2)])
    v=(c2[n:]-c2[:-n])-(cs[n:]-cs[:-n])**2/n
    r=c/(np.sqrt(np.maximum(v,1e-3))*tn);return r
if __name__=='__main__':
    nt=0;H=[]
    for m,o in d.items():
        if 15 not in o['seasons'] :continue
        a=o['a'];st={}
        mono=a.shape[1]==1 or np.abs(a[:,0]-a[:,1]).max()<1e-4
        st['L']=a[1500:,0]
        if not mono: st['R']=a[1500:,1];st['LR']=a[1500:].reshape(-1)
        for cn,x in st.items():
            x=x[:np.nonzero(np.abs(x)>.012)[0][-1]+1]
            for sg in SIG:
                b=np.frombuffer(sg,'u1')
                if len(b)<10: continue
                for en,T in ENC.items():
                    r=ncc(x,T[b]);nt+=1
                    if r is None:continue
                    i=int(np.argmax(r));z=np.arctanh(min(r[i],.9999))*np.sqrt(len(b)-3)
                    H.append((z,round(float(r[i]),3),m[:8],cn,en,i,sg[:40]))
                for w in(0,1): # s16le: high byte of each pair
                    q=b[w:][:(len(b)-w)//2*2].reshape(-1,2)
                    if len(q)<10:continue
                    v=(q[:,0]+256*q[:,1].astype(int));v=((v+32768)%65536-32768)/32768
                    r=ncc(x,v);nt+=1
                    if r is None:continue
                    i=int(np.argmax(r));z=np.arctanh(min(r[i],.9999))*np.sqrt(len(q)-3)
                    H.append((z,round(float(r[i]),3),m[:8],cn,'s16.%d'%w,i,sg[:40]))
    H.sort(key=lambda t:-t[0]);print('tests',nt)
    for h in H[:45]:print(round(h[0],1),*h[1:])
