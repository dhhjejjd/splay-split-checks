"""Measure protected block visits on actual split histories."""
from check_witness import run
from check_cut import path,split,shapes
from random import Random

def history(t,o,a=0):
    if not o:return {}
    x=o[0]
    p=path(t,x)
    v=run(t,x)[:-1]
    _,l,r=split(t,x)
    return {a+x:([a+y for y in v],len(p)-1)} | history(
        l,[y for y in o if y<x],a) | history(
        r,[y-x-1 for y in o if y>x],a+x+1)

def audit(rows,o,cuts):
    region={x:j for j,(a,b) in enumerate(zip(cuts,cuts[1:])) for x in range(a,b)}
    active=set()
    cap={}
    paid=hits=total=0
    for x in o:
        if x not in region:continue
        if region[x] not in active:
            active.add(region[x])
            cap.clear()
        v,c=rows[x]
        groups={}
        for i,y in enumerate(v):
            if y in region:groups.setdefault(region[y],[]).append((i,y))
        ids=list(groups)
        dense=0
        for j in ids[2:-2]:
            assert j not in active
            g=groups[j]
            if j in cap:assert {y for _,y in g}<=cap[j]
            cap[j]={y for i,y in g if (c-i)%2}
            assert len(cap[j])<=(len(g)+1)//2
            dense+=int(len(g)>1 or not cap[j])
        assert len(ids)<=5+2*dense
        paid+=dense
        hits+=len(ids)
        total+=sum(len(g) for j,g in groups.items() if j!=region[x])
    N=cuts[-1]-cuts[0]
    assert paid<=len(active)*sum((b-a-1).bit_length()+1 for a,b in zip(cuts,cuts[1:]))
    assert total<=6*N+3*hits
    return paid

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    from check_gap import chain
    rng=Random(463)
    cases=paid=0
    for n in range(1,8):
        for t in shapes(n):
            o=rng.sample(range(n),n)
            rows=history(t,o)
            for mask in range(1<<(n-1)):
                cuts=[0]+[i for i in range(1,n) if mask>>(i-1)&1]+[n]
                paid+=audit(rows,o,cuts)
                cases+=1
    for n in range(10,111):
        for o in [list(reversed(range(n))),rng.sample(range(n),n)]:
            rows=history(chain(n),o)
            for _ in range(10):
                a,b=sorted(rng.sample(range(n+1),2))
                cuts=[a]+[i for i in range(a+1,b) if rng.randrange(3)==0]+[b]
                paid+=audit(rows,o,cuts)
                cases+=1
    print(cases,paid)
