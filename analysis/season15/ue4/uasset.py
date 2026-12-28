# minimal UE4 package reader: summary, names, imports, exports. usage: parse.py file...
import sys,struct
class R:
    def __init__(s,b):s.b=b;s.p=0
    def i(s):v=struct.unpack_from('<i',s.b,s.p)[0];s.p+=4;return v
    def q(s):v=struct.unpack_from('<q',s.b,s.p)[0];s.p+=8;return v
    def s(s):
        n=s.i()
        if n==0:return ''
        if n<0:v=s.b[s.p:s.p-2*n].decode('utf-16le');s.p-=2*n;return v[:-1]
        if n>2000:raise ValueError('str %d'%n)
        v=s.b[s.p:s.p+n].decode('latin1');s.p+=n;return v[:-1]
def parse(b):
    r=R(b);o={'size':len(b)}
    tag=r.i()&0xffffffff
    if tag!=0x9E2A83C1:raise ValueError('tag %x'%tag)
    leg=r.i();ue3=r.i() if leg!=-4 else 0;v=r.i();lic=r.i();o['legacy']=leg;o['ver']=v
    if leg<=-2:
        n=r.i()
        for _ in range(n):
            if leg==-2:r.p+=8
            elif leg>=-5:r.p+=20;r.s()
            else:r.p+=20
    o['hdr']=r.i();o['folder']=r.s();o['flags']=r.i()
    nc,no=r.i(),r.i()
    if v>=459:gt=(r.i(),r.i())
    ec,eo,ic,io,dp=r.i(),r.i(),r.i(),r.i(),r.i()
    o.update(nc=nc,no=no,ec=ec,eo=eo,ic=ic,io=io,dep=dp)
    if v>=384:o['sar']=(r.i(),r.i())
    if v>=510:o['srch']=r.i()
    o['thumb']=r.i();o['guid']=1
    r.p=no;N=[];ends=[]
    for _ in range(nc):
        N.append(r.s())
        if v>=504:r.p+=4
    o['names']=N;o['names_end']=r.p
    o['isz']=(eo-io)/ic if ic else 0;o['esz']=(dp-eo)/ec if ec else 0
    return o
if __name__=='__main__':
    for f in sys.argv[1:]:
        b=open(f,'rb').read()
        try:o=parse(b)
        except Exception as e:print(f,len(b),'ERR',e);continue
        N=o['names'];srt=all(N[i].lower()<=N[i+1].lower() for i in range(len(N)-1))
        print(f.split('/')[-1],o['size'],'ver',o['ver'],'names',o['nc'],'@%d-%d'%(o['no'],o['names_end']),'sorted' if srt else 'unsorted','imp',o['ic'],'@%d x%.2f'%(o['io'],o['isz']),'exp',o['ec'],'@%d x%.2f'%(o['eo'],o['esz']),'dep',o['dep'],'thumb',o['thumb'],'hdr',o['hdr'])
