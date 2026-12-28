import sys,numpy as np
exec(open('dump.py').read().split("if __name__")[0])
np.set_printoptions(linewidth=200,suppress=True)
for k,enc in (('8f9439bb','u8'),('d66ea459','u8'),('fa8ce465','alaw'),('d23dbbbe','s16'),('ff765913','s16')):
    a=get('inputs/noise.pkl',k).astype('f8');st=not(a.shape[1]==1 or abs(a[:,0]-a[:,1]).max()<1e-4)
    o=1595;s=(a[o:].reshape(-1) if st else a[o:,0])*128+(128 if enc!='s16' and enc!='alaw' else 0)
    print(k,'stereo' if st else 'mono','index0 = sample',o)
    n=330 if enc!='s16' else 200
    for i in range(0,n,20):print('%4d'%i,' '.join('%4d'%v for v in s[i:i+20].round()),'  ',''.join(chr(int(v)) if 32<=v<127 else '.' for v in s[i:i+20].round()))
