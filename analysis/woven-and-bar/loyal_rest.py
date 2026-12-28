"""L3, rest: the 60 pictures that were left out of the list.  PYTHONPATH=analysis/woven-and-bar python -uB loyal_rest.py WORK > loyal_rest.txt"""
import loyal_search
from loyal_search import *
if __name__=="__main__":
    r=both([views(PA),views(PB)],{k:P[k] for k in out_}); print("60 pictures:",len([k for k in out_ if k in H]),"composites and panels:",[k for k in out_ if k in H])
    for n,l,x in zip(("even","odd"),(.378,.287),r): print("  ",n,"%.3f"%x[0],x[1:],"LEAD" if x[0]>l else "under the limit %.3f"%l)
