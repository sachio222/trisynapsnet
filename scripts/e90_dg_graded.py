"""E90 arithmetic: does graded (threshold-linear) DG output, rather than on/off, bring the DG exponent toward 1;
and what does a fresh 2% threshold of a random projection give at the low population correlations
Woods 2020 recorded (LEC 0.145 to GC 0.165 same odour; 0.07 to 0.052 different odours).

    ~/dev/.venvs/trisynapsnet-e10/bin/python -I scripts/e90_dg_graded.py
"""
import math, torch
torch.manual_seed(0)
N=4_000_000; P=0.0621; f=0.02
def share(k): return k*(1-P)+P
x=torch.randn(N,dtype=torch.float64); z=torch.randn(N,dtype=torch.float64)
t=torch.quantile(x[:1_000_000].float(),1-f).item()
def pair(q): return q*x+math.sqrt(1-q*q)*z
def binary(q):
    a=(x>t); b=(pair(q)>t); return (a&b).double().sum().item()/a.double().sum().item()
def lin(q):
    a=(x-t).clamp(min=0); b=(pair(q)-t).clamp(min=0)
    return torch.corrcoef(torch.stack([a,b]))[0,1].item()
for name,fn in (("binary share",binary),("threshold-linear rate corr",lin)):
    f0=fn(P); r1=fn(1.0) if name!="binary share" else 1.0
    rep=fn(share(0.8)); lure=fn(share(0.681))
    kr=math.log((rep-f0)/(r1-f0))/math.log(0.8); kl=math.log((lure-f0)/(r1-f0))/math.log(0.681)
    print(f"{name}: foil {f0:.3f} rep0.8 {rep:.3f} lure {lure:.3f} k_rep {kr:.2f} k_lure {kl:.2f}")
print("low-correlation regime (Woods: in 0.145 -> out 0.165; in 0.07 -> out 0.052)")
for q in (0.145, 0.07):
    print(q, "binary overlap-chance /(1-chance):", round((binary(q)-f)/(1-f),4), "rate corr:", round(lin(q),4))
