"""python3 -I fields.py LIST.txt OUT.tsv : one row a file, read straight from the MP4 boxes and the H.264 headers. LIST is one path a line."""
import sys,struct,os
class Bits:
    def __init__(s,b): s.v=int.from_bytes(b,'big'); s.n=len(b)*8; s.p=0
    def u(s,k):
        s.p+=k; return (s.v>>(s.n-s.p))&((1<<k)-1)
    def ue(s):
        z=0
        while s.u(1)==0: z+=1
        return (1<<z)-1+(s.u(z) if z else 0)
    def se(s): k=s.ue(); return (k+1)//2 if k%2 else -(k//2)
def raw(b):   # drop emulation-prevention bytes
    o=bytearray(); z=0
    for c in b:
        if z>=2 and c==3: z=0; continue
        o.append(c); z=z+1 if c==0 else 0
    return bytes(o)
def boxes(b,p,e):
    while p+8<=e:
        n,t=struct.unpack('>I4s',b[p:p+8]); h=8
        if n==1: n=struct.unpack('>Q',b[p+8:p+16])[0]; h=16
        if n==0: n=e-p
        if n<h: return
        yield t.decode('latin1'),p+h,min(p+n,e); p+=n
def get(b,s,path):
    for t in path.split('/'):
        s=next(((x,y) for k,x,y in boxes(b,*s) if k==t),None)
        if not s: return None
    return s
I=lambda b,p,f='>I': struct.unpack_from(f,b,p)[0]
def desc(b,p,e):   # MPEG-4 descriptors: object type, average bitrate
    r={}
    while p<e:
        t=b[p]; p+=1; n=0
        while 1:
            c=b[p]; p+=1; n=n<<7|c&127
            if not c&128: break
        if t==3: p+=3; continue
        if t==4: r['oti']=b[p]; r['maxbr']=I(b,p+5); r['avgbr']=I(b,p+9); p+=13; continue
        if t==5: r['asc']=b[p:p+n].hex()
        p+=n
    return r
def sps(b):
    x=Bits(raw(b[1:]).ljust(64,b'\0')); o={'prof':x.u(8),'compat':x.u(8),'level':x.u(8)}; x.ue()
    if o['prof'] in (100,110,122,244):
        o['chroma']=x.ue(); x.ue(); x.ue(); x.u(1)
        if x.u(1): raise ValueError('scaling')
    o['fnbits']=x.ue()+4; o['poc']=x.ue()
    if o['poc']==0: o['pocbits']=x.ue()+4
    o['refs']=x.ue(); x.u(1); w=x.ue()+1; h=x.ue()+1; o['mbs']='%dx%d'%(w*16,h*16); f=x.u(1)
    if not f: x.u(1)
    o['d8']=x.u(1); o['vui']=0
    if x.u(1): x.ue(); x.ue(); x.ue(); x.ue()
    o['vui']=x.u(1)
    if o['vui']:
        if x.u(1):
            if x.u(8)==255: x.u(32)
        if x.u(1): x.u(1)
        if x.u(1):
            x.u(4); o['colour']=''
            if x.u(1): o['colour']='/'.join(str(x.u(8)) for _ in range(3))
        if x.u(1): x.ue(); x.ue()
        if x.u(1): o['tick']='%d/%d'%(x.u(32),x.u(32))
    return o
def pps(b):
    x=Bits(raw(b[1:]).ljust(32,b'\0')); x.ue(); x.ue(); o={'cabac':x.u(1)}; x.u(1); x.ue(); o['l0']=x.ue()+1; x.ue(); o['wp']=x.u(1); o['wb']=x.u(2)
    o['iqp']=26+x.se(); x.se(); o['cqp']=x.se(); o['dbc']=x.u(1); o['cip']=x.u(1); x.u(1); o['pps_t8']=''; return o
def slicehead(b,s,p):   # slice type, quality step
    idr=b[0]&31==5; x=Bits(raw(b[1:40]).ljust(48,b'\0')); x.ue(); t=x.ue()%5; x.ue(); x.u(s['fnbits'])
    if idr: x.ue()
    if s['poc']==0: x.u(s['pocbits'])
    if t in (0,1): return 'PB'[t],None
    x.u(1); x.u(1)
    if not idr: return 'I',None
    return 'I',p['iqp']+x.se()
def one(f):
    b=open(f,'rb').read(); r={'size':len(b)}; top=list(boxes(b,0,len(b))); r['order']=' '.join(k for k,_,_ in top)
    k,x,y=top[0]; r['brand']=b[x:x+4].decode('latin1')+':'+b[x+8:y].decode('latin1') if k=='ftyp' else ''
    m=next((q for q in top if q[0]=='moov'),None)
    if not m: r['note']='no moov'; return r
    m=m[1:]; q=get(b,m,'mvhd'); v=b[q[0]]; r['created']=I(b,q[0]+4,'>Q' if v else '>I'); ts,du=(I(b,q[0]+20),I(b,q[0]+24,'>Q')) if v else (I(b,q[0]+12),I(b,q[0]+16)); r['mdur']=round(du/ts,4); r['mts']=ts
    u=get(b,m,'udta'); r['tags']=''
    if u:
        i=get(b,(u[0],u[1]),'meta'); 
        if i:
            l=get(b,(i[0]+4,i[1]),'ilst')
            if l: r['tags']='; '.join(k+'='+b[x+16:y].decode('utf8','replace')[:60].replace('\t',' ').replace('\n',' ') for k,x,y in boxes(b,*l))
        r['udta']=' '.join(k for k,_,_ in boxes(b,*u))
    for k,x,y in boxes(b,*m):
        if k!='trak': continue
        md=get(b,(x,y),'mdia'); h=get(b,md,'hdlr'); ty=b[h[0]+8:h[0]+12].decode(); nm=b[h[0]+24:h[1]].split(b'\0')[0].decode('latin1').lstrip('\x1f\x0c'); d=get(b,md,'mdhd'); v=b[d[0]]
        ts,du=(I(b,d[0]+20),I(b,d[0]+24,'>Q')) if v else (I(b,d[0]+12),I(b,d[0]+16)); c='v' if ty=='vide' else 'a' if ty=='soun' else 'x'
        r[c+'name']=nm; r[c+'ts']=ts; r[c+'dur']=round(du/ts,4); r[c+'created']=I(b,d[0]+4,'>Q' if v else '>I'); r[c+'elst']=int(get(b,(x,y),'edts') is not None)
        st=get(b,md,'minf/stbl'); z=get(b,st,'stsz'); fx,n=I(b,z[0]+4),I(b,z[0]+8); sz=[fx]*n if fx else list(struct.unpack_from('>%dI'%n,b,z[0]+12)); r[c+'n']=n; r[c+'bytes']=sum(sz); r[c+'kbps']=round(sum(sz)*8/1000/(du/ts),1) if du else 0
        tt=get(b,st,'stts'); r[c+'deltas']=' '.join('%dx%d'%struct.unpack_from('>II',b,tt[0]+8+8*i) for i in range(min(4,I(b,tt[0]+4))))
        sd=get(b,st,'stsd'); e=next(boxes(b,sd[0]+8,sd[1])); r[c+'codec']=e[0]
        if c=='a':
            r['ach']=I(b,e[1]+16,'>H'); r['arate']=I(b,e[1]+24)>>16; es=get(b,(e[1]+28,e[2]),'esds')
            if es: r.update(('a'+k,v) for k,v in desc(b,es[0]+4,es[1]).items())
        if c=='v':
            r['w'],r['h']=struct.unpack_from('>HH',b,e[1]+24); r['ctts']=int(get(b,st,'ctts') is not None); ss=get(b,st,'stss'); r['keys']=I(b,ss[0]+4) if ss else n; r['vext']=' '.join(k for k,_,_ in boxes(b,e[1]+78,e[2]))
            a=get(b,(e[1]+78,e[2]),'avcC')
            if not a: continue
            a=a[0]; ns=I(b,a+6,'>H'); S=b[a+8:a+8+ns]; j=a+8+ns+1; np=I(b,j,'>H'); Pp=b[j+2:j+2+np]; r['sps']=S.hex(); r['pps']=Pp.hex(); s=sps(S); p=pps(Pp); r.update(s); r.update(p)
            # samples in file order, for the first quality step and the slice types
            co=get(b,st,'stco'); cs=[I(b,co[0]+8+4*i) for i in range(I(b,co[0]+4))]; sc=get(b,st,'stsc'); E=[struct.unpack_from('>III',b,sc[0]+8+12*i) for i in range(I(b,sc[0]+4))]
            i=0; T=''
            for ci,o in enumerate(cs,1):
                spc=[q[1] for q in E if q[0]<=ci][-1]
                for _ in range(spc):
                    if i>=n or i>=200: break
                    u=b[o+4:o+4+I(b,o)]; hq=slicehead(u,s,p); T+=hq[0]
                    if i==0: r['qp']=hq[1]
                    o+=sz[i]; i+=1
            r['nB']=T.count('B'); r['nI']=T.count('I')
    return r
C='size order brand created mdur mts tags udta note vname vts vdur vcreated velst vn vbytes vkbps vdeltas vcodec w h ctts keys vext prof compat level refs mbs d8 poc vui colour tick chroma cabac l0 wp wb iqp cqp dbc cip qp nB nI aname ats adur acreated aelst an abytes akbps adeltas acodec ach arate aoti amaxbr aavgbr aasc sps pps'.split()
if __name__=='__main__':
    with open(sys.argv[2],'w') as o:
        print('path',*C,sep='\t',file=o)
        for f in open(sys.argv[1]).read().split('\n'):
            if not f: continue
            try: r=one(f)
            except Exception as e: r={'note':'ERR %r'%e}
            print(f,*[r.get(c,'') for c in C],sep='\t',file=o)
