# usage: python3 -I prep.py videos.csv titles.txt   (season time_utc number, season/order sorted)
import csv,sys
R=[(int(r['season']),int(r['order']),int(float(r['time_utc_epoch'])),int(r['number'])) for r in csv.DictReader(open(sys.argv[1],newline='')) if r['series']=='unnamed']
with open(sys.argv[2],'w') as f:
    for s,o,t,n in sorted(R): f.write('%d %d %d\n'%(s,t,n))
