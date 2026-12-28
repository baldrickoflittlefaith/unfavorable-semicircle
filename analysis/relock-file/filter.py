"""h.npy, the restored sound between 50 and 1,250 Hz, from y.npy (rate.py). python -B filter.py"""
from lib import *
from scipy.signal import butter,sosfiltfilt
y=np.load(W+"/y.npy"); hp=butter(4,[50,1250],"band",fs=SR,output="sos"); np.save(W+"/h.npy",np.stack([sosfiltfilt(hp,y[:,c]) for c in (0,1)],1).astype("f4"))
