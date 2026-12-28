from common import *
h0=np.load('ref_d7eb39801.npz')['h'];U=ulaw();q=np.load('raw2.npz')
def rm(x,T,w):
    t=np.convolve(np.pad(U[T],20,mode='edge'),h0,'same')[20:-20];t=t[1:-1];n=len(t);return np.array([np.sqrt(((x[a+1:a+1+n]-t)**2).mean()) for a in w])
SOS=[255,0xDA,0,12,3,1,0,2,0,3,0,0,0,0x10]
for k,c in(('425f50ca',113069),('a77b5c54',70799)):
    x=clip(k);w=np.arange(c-1500,c+1500);r=rm(x,SOS,w);o=np.argsort(r)[:4];print(k,'raw-bit scan header, start of data:',[(int(w[i])+14,round(float(r[i]),3)) for i in o],'median %.2f'%np.median(r))
    for cid in(1,2,3):
        w=np.arange(c+5500,c+7000);r=rm(x,[255,0xDA,0,8,1,cid,0 if cid==1 else 1,1,63,0x10],w);o=np.argsort(r)[:3];print('   next scan header, component',cid,[(int(w[i]),'end of raw scan + %d'%(w[i]-c-6144),round(float(r[i]),3)) for i in o])
    w=np.arange(c+5500,c+7000);r=rm(x,[255,0xC4,0],w);o=np.argsort(r)[:4];print('   table marker',[(int(w[i]-c-6144),round(float(r[i]),3)) for i in o])
# steadier version of C8: bits with the average of their byte column (3-byte pattern) removed; only shifts that are multiples of 3
P=q['425f50ca'];s=113069;b=np.unpackbits(np.packbits(P.ravel())).reshape(-1,8).astype(float);x=clip('58d1586a');dy=np.diff(x,prepend=x[0])
def res(v):v=v.copy();[v.__setitem__(slice(j,None,3),v[j::3]-v[j::3].mean()) for j in range(3)];return v
Z=[]
for sh in range(-900,901,1):
    z=0
    for nib,bit in((0,0),(1,4)):
        a=res(dy[2*(np.arange(6144)+s+224+sh)+nib]);c=res(b[:,bit]);z+=(a@c)/np.sqrt((a@a)*(c@c))
    Z.append(z/2)
Z=np.array(Z);print('C8 again: r %.4f at the known shift; spread elsewhere %.4f; rank %d of %d'%(Z[900],np.delete(Z,range(895,906)).std(),(abs(Z)>=abs(Z[900])).sum(),len(Z)))
