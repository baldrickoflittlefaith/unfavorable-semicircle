"""Test 3, step 0: the old pairs.py, its text unchanged, on the videos the folder held when it was first run (files of 22 December).   $P $R/t3_repeat.py > $R/t3_repeat.txt"""
import os,datetime; s=open("analysis/hunt/creator/pairs.py").read(); a="D['brine']="; assert a in s
s=s.replace(a,"D={k:v for k,v in D.items() if datetime.datetime.fromtimestamp(os.path.getmtime(P+k+'.rgb')).day==22 and datetime.datetime.fromtimestamp(os.path.getmtime(P+k+'.rgb')).month==12}\n"+a); exec(s)
