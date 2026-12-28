"""The frozen score on the held-out joins. python3 -I heldout.py CODEDIR EDGES FOLD EVENTS"""
import sys;sys.path.insert(0,sys.argv.pop(1));sys.argv.insert(4,"none");from score2 import *
off=~np.eye(N,dtype=bool);z=lambda M:(M-M[off].mean())/M[off].std();h,r=z(hum(200,.1,1e-2)),z(rhythm());M=h+r
show("tuning",M);show("HELD OUT",M,held);q=[a for a,_ in rank(M,held)];print("in the top 5 of 99:",sum(a<=5 for a in q),"of 4 | mark 3 |","PASS" if sum(a<=5 for a in q)>=3 else "FAIL")
show("hum alone, held out",h,held);show("rhythm alone, held out",r,held)
