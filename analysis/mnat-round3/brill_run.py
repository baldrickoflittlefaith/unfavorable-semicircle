"""1i: does one generator run on through BRILL's letters and dots?  Dots enter as sums of ten arrows, because their order is unknown."""
import sys; sys.path.insert(0,"analysis/mnat-round3"); from triples import *; from seqs import seqs
def cen(F): return np.array([np.where(np.abs(f)>0,f-f[np.abs(f)>0].mean(),0)/np.sqrt((np.abs(f)**2).sum()/max((np.abs(f)>0).sum(),1)) for f in F])
lab=["letter","column","row"]
def fields(L,num,x,y,n):
    X=np.zeros(n,complex); Y=np.zeros(n,complex); np.add.at(X,num,e((x+.5)/50)); np.add.at(Y,num,e((y+.5)/50)); return cen([np.where(L>=0,e((L+.5)/36),0),X,Y])
def plant(n,d,order):                    # order: place of letter, first dot, step of a dot, column, row
    u=(run(4242,n*d)/M).astype(float).reshape(n,d); l,s,p,cx,cy=order; num=np.repeat(np.arange(n),10); j=np.tile(np.arange(10),n); k=g.random(len(num))<.9
    return fields((u[:,l]*36).astype(int),num[k],(u[num,s+p*j+cx][k]*50).astype(int),(u[num,s+p*j+cy][k]*50).astype(int),n)
if __name__=="__main__":
    search(plant(8000,51,(0,1,5,0,1)),"planted 51",lab,12); search(plant(8000,62,(0,2,6,0,1)),"planted 62",lab,12); search(plant(8000,21,(0,1,2,0,1)),"planted 21",lab,12)
    z=np.load("analysis/brill-dots/dots.npz"); num=np.repeat(z["num"].astype(int),z["count"]); L=seqs()["BRILL"]; F=fields(L,num,z["place"].astype(int)%50,z["place"].astype(int)//50,len(L)); search(F,"BRILL",lab,60)
