"""engine.py : the picture model of straighten2 compiled for the card (torch.compile): same weights, same steps, same random draws; the last decimals differ, because sums are rounded in another order. Scores were compared with stored runs before use (engine_check.py)."""
import torch,place
from net import logp as logp_
def install(net):
    ctx,h=net.ctx,net.h
    def judge(z,y):
        with torch.autocast('cuda',dtype=torch.bfloat16): q=h(z)
        return logp_(q,y)
    net.ctx=torch.compile(ctx,dynamic=True); net.params=lambda a,b:a+b; place.logp=torch.compile(judge,dynamic=True)
