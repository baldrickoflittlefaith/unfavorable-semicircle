from joint import *
def table(k,L,pad,d,rd,rows):
    # residual per picture row, in units of the assumed noise; columns: row, start byte, energy with nothing, energy left, codes
    U=L>>1;f=U.reshape(-1);v=np.diff(f,prepend=f[0]).reshape(128,128);n=np.array([384+2*sum(len(code(int(a)))-1>>1 for a in q if a) for q in v]);e=d['E']*8-pad;end=e-np.r_[np.cumsum(n[::-1])[::-1][1:],0];st=end-n
    for R in rows:
        a,b=max(0,st[R]//8),max(0,end[R]//8)
        if b<=a:continue
        print(R,'%.1f'%(st[R]/8),'nothing %.0f left %.0f of %d'%((d['y'][a:b]**2*d['w'][a:b]).sum(),(rd[a:b]**2*d['w'][a:b]).sum(),b-a),[(int(c),int(v[R,c]),'%.1f'%((st[R]+3*c+2*(np.abs(v[R,:c])>0).sum())/8)) for c in np.nonzero(v[R])[0]],'levels',' '.join('%d:%d'%(c,L[R,c]) for c in [0]+[c for c in range(1,128) if L[R,c]!=L[R,c-1]]))
if __name__=='__main__':
    k=sys.argv[1];q=np.load(sys.argv[2]);d=setup(k);L=q['L'];e,L,pad,out,rd,rr=anneal(d,L,int(q['pad']),0,1,.1);print(e,out)
    table(k,L,pad,d,rd,range(128))
