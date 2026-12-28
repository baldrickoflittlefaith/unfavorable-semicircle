"""python3 -B rows.py VIDEOS.csv ROWS.npz LIST.txt : number and character of each BRILL video, in number order, and the list of files"""
import csv,sys,numpy as np
R=sorted((int(r['title'].split()[-1]),r['char'],r['path']) for r in csv.DictReader(open(sys.argv[1])) if r['series']=='brill')
np.savez_compressed(sys.argv[2],num=np.array([r[0] for r in R]),char=np.array([r[1] for r in R])); open(sys.argv[3],'w').writelines(r[2]+'\n' for r in R); print(len(R),len({r[0] for r in R}),len({r[1] for r in R}))
