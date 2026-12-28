import sys,numpy as np
S=sys.argv[1]; H=np.load(S+'/parts.npz')['half'].mean((0,2)); Z=np.load(S+'/cubes.npz'); 
for n in (192,):
    for k in Z.files:
        M=Z[k].mean(1)[:n]; X=H[:n]; a,b=X-X.mean(0),M-M.mean(0); u,s,v=np.linalg.svd(b.T@a); g=np.array([1,1,np.sign(np.linalg.det(u@v))]); sc=(s*g).sum()/(b**2).sum(); print(k,'first 192, no thickness: miss %.3f explained %.3f'%(np.sqrt((((b@(u*g@v))*sc-a)**2).sum(1).mean()),1-(((b@(u*g@v))*sc-a)**2).sum()/(a**2).sum()))
G=np.load(S+'/pointgrid.npz'); R,c,L=G['R6'],G['c6'],float(G['L6']); np.set_printoptions(precision=3,suppress=True)
print('POINT cube axes in r g b (columns)\n',R,'\n0.9 of the side',.9*L,'0.99',.99*L)
sys.path[:0]=['analysis/blender-steps']; from point_tree import P
q=(P-c)@R; print('extent in cube axes',np.percentile(q,[0,1,50,99,100],axis=0)); u=np.array([0,0,0.]); 
print('colour cube corners in cube axes',((np.array([[x,y,z] for x in (0,255) for y in (0,255) for z in (0,255)])-c)@R).round(0)); print('min max of colours',P.min(0),P.max(0),'share at 0..2:',(P<=2).mean(0))
