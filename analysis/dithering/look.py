"C, first part: the pair measures of the real panels (lit dots), and the gap between their own halves."
from neigh import *
np.set_printoptions(precision=2,suppress=True,linewidth=200)
for k,a in P.items():
    m=dots(a);s=smooth(m,4.);q=squares(*m.shape[:2]);f,t,al=pairs(m,s,q),pairs(m,s,~q),pairs(m,s,q|True)
    print("==",k,"share of dots on",m.mean((0,1)),"gap between halves %.3f"%gap(f,t),"colours together",al[336:351:5])
    d=dict(zip(OFF,al[3*84:4*84]))
    for dy in range(4): print("   ",dy,"down:"," ".join("  -- " if (dy,dx) not in d else "%5.2f"%d[(dy,dx)] for dx in range(-6,7)))
