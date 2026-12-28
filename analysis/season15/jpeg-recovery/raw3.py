from common import *
from PIL import Image
q=np.load('raw2.npz');P=q['425f50ca'];s=int(q['425f50ca_start']);by=np.packbits(P.ravel())
x=clip('58d1586a');dy=np.diff(x,prepend=x[0])
print('C8: bits read from 425f50ca against the step of the VOX copy (bit 1 = step down). positions: byte i is samples 2(i+224), +1')
bits=np.unpackbits(by).reshape(-1,8).astype(float)
def cor(sh,nib,bit):
    i=2*(np.arange(6144)+s+224+sh)+nib;return np.corrcoef(dy[i],bits[:,bit])[0,1]
for nib,bit in((0,0),(1,4)):
    c=np.array([cor(k,nib,bit) for k in range(-300,301)]);o=np.argsort(-abs(c))[:3];print('  half-byte',nib+1,'its sign bit: r at the known shift %.3f'%c[300],'best shifts',[(int(k-300),round(float(c[k]),3)) for k in o],'spread at other shifts %.3f'%np.delete(c,range(290,311)).std())
h0=np.load('ref_d7eb39801.npz')['h'];U=ulaw()
for k in('425f50ca','a77b5c54'):
    st=int(q[k+'_start']);x=clip(k);e=st+6144;print(k,'C7: scan',st,'to',e)
    for nm,T in(('table FF C4',[255,0xC4,0]),('scan FF DA 00 08 01',[255,0xDA,0,8,1])):
        t=np.convolve(np.pad(U[T],20,mode='edge'),h0,'same')[20:-20];n=len(t);w=np.arange(st-40,e+60);r=np.array([np.sqrt(((x[a:a+n]-t)**2).mean()) for a in w]);o=np.argsort(r)[:4];print('   ',nm,'closest places, counted from the scan end:',[(int(w[i]-e),round(float(r[i]),3)) for i in o],'at the end itself %.3f, median %.3f'%(r[list(w).index(e)],np.median(r)))
    Pk=q[k];print('    joins: last block of a row to first of the next, agreement',(Pk[:-1,127]==Pk[1:,0]).mean(0).round(2),'inside rows',(Pk[:,1:]==Pk[:,:-1]).mean((0,1)).round(2))
    for c in range(3):Image.fromarray(Pk[:,:,c]*255).resize((512,512),0).save('new_%s_%s.png'%(k,('Y','Cb','Cr')[c]))
c=np.load('t3.npz')['L'];Y=P[:,:,0].astype(float)
print('425f50ca against caf5ccfe levels: share of set bits by level',{int(v):(round(float(Y[c==v].mean()),2),int((c==v).sum())) for v in np.unique(c) if (c==v).sum()>50})
def eta(M):
    m=Y.mean();return sum((M==v).sum()*(Y[M==v].mean()-m)**2 for v in np.unique(M))/((Y-m)**2).sum()
R=np.array([eta(np.roll(np.roll(c,a,0),b,1)) for a in range(0,128,4) for b in range(0,128,4)]);print('variance explained in place %.3f; at 1023 other placements: median %.3f max %.3f'%(eta(c),np.median(R[1:]),R[1:].max()))
