"""Check contraction of buffered block pairs, outside visits and rich rows."""
from collections import Counter
from random import Random
from check_cut import path,split
from check_multi import history
from check_jumps import mirror,chain

def searches(t,o,a=0):
    if not o:return {}
    x=o[0]
    _,l,r=split(t,x)
    return {a+x:[a+i for i in path(t,x)[:-1]]}|searches(
        l,[i for i in o if i<x],a)|searches(
        r,[i-x-1 for i in o if i>x],a+x+1)

def audit(rows,o,cuts,full=None):
    region={i:j for j,(a,b) in enumerate(zip(cuts,cuts[1:])) for i in range(a,b)}
    q=len(cuts)-1
    N=cuts[-1]-cuts[0]
    prev={}
    freq=Counter()
    scale=Counter()
    total=Counter()
    gone={-1,len(o)}
    for x in o:
        L=max(i for i in gone if i<x)+1
        R=min(i for i in gone if i>x)-1
        gone.add(x)
        if x not in region:continue
        v,c=rows[x]
        if not v:continue
        if v[0]<x:R=x-1
        else:L=x+1
        if full is not None:
            assert len(full[x])==c
            total['cross']+=sum(z in region and region[z]!=region[x] for z in full[x])
        W=[z for z in v if z in region and region[z]!=region[x]]
        hits=Counter(region[z] for z in W)
        A=sorted(hits)
        h=len(A)
        total['entries']+=len(W)
        total['h']+=h
        total['excess']+=sum(max(0,j-3) for j in hits.values())
        if h<16 or len(W)>8*h:continue
        H=1<<(h.bit_length()-1)
        scale[H]+=1
        P=set(v[1-c%2::2])
        for i in A[1:H//4+1]:
            for j in A[-H//4-1:-1]:
                assert L<=cuts[i] and cuts[j+1]-1<=R
                V={z for z in W if i<region[z]<j}
                assert H//4<=len(V)-1<16*H
                if (i,j) in prev:
                    cap,m=prev[i,j]
                    assert V<=cap and 2*(len(V)-1)<=m-1
                    total['repeat']+=1
                prev[i,j]=V&P,len(V)
                freq[H,i,j]+=1
                assert freq[H,i,j]<=6
                total['pairs']+=1
    for H,s in scale.items():assert s*H*H<=48*q*q
    assert total['excess']<=6*N
    assert total['entries']<=6*N+3*total['h']
    if N==len(o) and full is not None:
        assert total['entries']<=total['cross']<=20*N+4*total['h']
    return total

if __name__=='__main__':
    rng=Random(254)
    S=Counter()
    def tree(n):
        if not n:return None
        a=rng.randrange(n)
        return tree(a),tree(n-1-a)
    for j in range(180):
        n=rng.randrange(32,145)
        t=tree(n) if j%3==0 else chain(n)
        o=rng.sample(range(n),n) if j%3!=1 else list(reversed(range(n)))
        if j%2:t,o=mirror(t),[n-1-z for z in o]
        rows=history(t,o)
        full=searches(t,o)
        for a,b in [(0,n),(n//8,n-n//8)]:
            cuts=[a]+[z for z in range(a+1,b) if rng.randrange(3)==0]+[b]
            S.update(audit(rows,o,cuts,full))
    print(S)
    assert S['repeat']>0
from math import isqrt
def distance_check(rows,o,full,b):
    n=len(o)
    leaves=[]
    paid=0
    def visit(a,z):
        nonlocal paid
        N=z-a
        if N<=b:
            leaves.append(a)
            return
        q=isqrt(N-1)+1
        cuts=[a+N*i//q for i in range(q+1)]
        paid+=audit(rows,o,cuts)['entries']
        for l,r in zip(cuts,cuts[1:]):visit(l,r)
    visit(0,n)
    total=audit(rows,o,leaves+[n],full)
    assert paid==total['entries']
    assert sum(abs(x-v)>=b for x in o for v in full[x])<=total['cross']<=20*n+4*paid
    return paid

if __name__=='__main__':
    for n in (17,65,103,152):
        o=list(reversed(range(n)))
        t=chain(n)
        rows=history(t,o)
        full=searches(t,o)
        for b in (2,3,8,16,n):distance_check(rows,o,full,b)
    print('20 distance decompositions passed')
