from __future__ import annotations

def solve(x,y):
    if len(x)!=len(y) or len(x)<2: raise ValueError("need paired samples")
    mx=sum(x)/len(x); my=sum(y)/len(y); den=sum((v-mx)**2 for v in x)
    if den==0: raise ValueError("x variance is zero")
    slope=sum((a-mx)*(b-my) for a,b in zip(x,y))/den
    return slope,my-slope*mx
