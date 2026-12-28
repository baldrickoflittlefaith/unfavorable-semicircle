"""python3 -B check_tests.py SAMPLE-AVERAGES.npz ROWS.npz TMP : SIMULATED random dots, never coded, put through links.py four times. How often do the tests give a false alarm?"""
import sys,subprocess,numpy as np
A=np.load(sys.argv[1])['m']; R=np.load(sys.argv[2]); W=sys.argv[3]; n=len(A); np.savez(W+'/dry.npz',num=np.arange(n),char=R['char'][:n])
for s in range(51,55):
    g=np.random.default_rng(s); m=np.zeros_like(A); m[:,2500:]=12800; m[:,:2500]=np.median(A[:,:2500],1)[:,None]
    c=g.integers(0,256,(n,10,3))@[.299,.587,.114]*219/255+16; m[np.arange(n)[:,None],g.integers(0,2500,(n,10))]=np.rint(c*100); np.savez(W+'/syn.npz',m=m)
    print('set',s,*[l for l in subprocess.run([sys.executable,'-B','links.py',W+'/syn.npz',W+'/dry.npz'],capture_output=True,text=True).stdout.split('\n') if 'tests;' in l])
