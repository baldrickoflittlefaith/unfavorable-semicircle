"""The outline of a set of points along blue, by the same steps as analysis/dual-raw/pieces.py (map, holes up to 6 pixels closed), then holes filled."""
import numpy as np; from scipy import ndimage as nd
K=np.array([1.2143,1.2319]); C=np.array([-19.43,-36.95]); off=22; M=300; top=277; disc=lambda r:np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r+.3
def silhouette(U):
    n=np.zeros((M+48,M+48),bool); x=((U[:,0]*K[0]+C[0]).round().astype(int)+off+24).clip(0,M+47); y=(top-(U[:,1]*K[1]+C[1]).round().astype(int)+24).clip(0,M+47); n[y,x]=1; return nd.binary_fill_holes(nd.binary_closing(n,disc(3)))[24:-24,24:-24]
