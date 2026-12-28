"""1t: RIA's start from any stretch of its clips, then every held clip of EL and RIA.  Use: python3 -B ria_start.py DEEP_PROGRAM VARIANTS55 > ria_start.txt"""
import sys,subprocess,re; sys.path.insert(0,"analysis/mnat-round3"); from net import *; from seqs import *; S=seqs(); ab=open(sys.argv[2]).read(); G="0123456789ABCDEFGHIJKLMNOP?QRSTUVWXYZ"; f=lambda a:-1 if a<0 else a+(a>=26); v=[f(a) for a in S["RIA"]]; s=None
for i in range(len(v)-12):
    if min(v[i],v[i+1])<0: continue
    w=v[i:i+30]
    if sum(a>=0 for a in w)<14: continue
    r=subprocess.run([sys.argv[1],str(i),str(i),"1","20","0"],input=f"37 {len(w)}\n{' '.join(map(str,w))}\n{ab}",capture_output=True,text=True).stdout; m=re.search(r"start (\d+) variant \d run",r)
    if m: s=int(m[1]); print("RIA: start",s,"from the stretch at clip",i); break
for n,st in (("EL",292334500),("RIA",s)):
    if st is None: print(n,"no start"); continue
    u=[f(a) for a in S[n]]; x=[int(a)*37//M for a in run(st,len(u))]; h=[i for i,a in enumerate(u) if a>=0]; bad=[(i,G[u[i]],G[x[i]]) for i in h if u[i]!=x[i]]; print(n,st,"agree",len(h)-len(bad),"of",len(h),"; moved by one",sum(u[i]==x[i+1] for i in h if i+1<len(x)),"; differ (clip, heard, by the generator):",bad); print("   clips held where the generator gives file 26:",[(i,G[u[i]]) for i in h if x[i]==26][:80]); print("   whole ticks:",-(-st*1000//15625)*15.625,"hours",round(st/3.6e6,1))
