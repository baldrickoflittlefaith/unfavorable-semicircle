"""Test 6, control: do DUAL's and POINT's targets find the same shape entered as a downloaded model would be?   $P $R/t6_dual.py > $R/t6_dual.txt"""
import sys; sys.argv=["t6_models.py","none"]; exec(open("analysis/rerun-shapes/t6_models.py").read())
for n in("dual","point","cullet"):
    V,F=mesh(n); T=Target(solid_of(n)[0]); A=Rotation.random(random_state=5).as_matrix(); S=solids("faces, turned",V@A.T,tri(np.asarray(F)))
    if n=="dual": S+=solid_points("raw points, turned",shape("dual-points")@A.T)
    print(n,[(m["name"],m["fill"],round(T.match(m)[1][0],3)) for m in S],flush=True)
