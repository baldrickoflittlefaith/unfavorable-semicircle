import sys; from common import *; T=sys.argv[2]; np.set_printoptions(precision=2,suppress=True,linewidth=200)
print("clip share", [round(float((np.abs(x[int(s*44100):int((s+5)*44100)])>.95).mean()),3) for s in (200,300,500,700,850)], "max", float(np.abs(x[::50]).max()))
C=white(EC-47*131072,EC).reshape(47,64,128,16); D=white(ED-51*32768,ED).reshape(51,32,64,16); B=np.asarray(x[EB-46*131072:EB],float).reshape(46,128,128,8)
np.savez(T+"/cd.npz",C=C.astype("f4"),D=D.astype("f4"),B=B.astype("f4"))
for n,Q in (("C",C),("D",D)):
    M=Q.mean(0); print(n,"mean per sample",M.mean((0,1)),"sd of mean",M.std((0,1)),"sd frame", Q.std((0,1,2)))
    sheet([("sample %d"%j,g(M[:,:,j],(4,4) if n=="C" else (6,6))) for j in range(16)],4,T+"/s_%s.png"%n)
u=np.linalg.svd((C.mean(0)-C.mean((0,1,2))).reshape(-1,16),full_matrices=False); print("C pc",u[1],u[2][:3])
