import sys,os,numpy as np; H=os.getcwd(); import new
os.chdir('.'); sys.path.insert(0,'analysis/straighten'); import st
for s in ('4','5','7b','16','17'):
    a=new.read_season('analysis/videos.csv',s); b=st.season(s)[0]; b=b[b[:,0]>=0]; print(s,a.shape,b.shape,a.shape==b.shape and (a==b).all())
