"""Threshold accounting for standard bottom-up splits. Python 3.10+."""
from check_sizes import size, shapes, split
from functools import cache
from random import Random

@cache
def counts(t,b,side=-1):
    if size(t)<b:
        return 0,0
    high=[i for i in (0,1) if size(t[i])>=b]
    a=int(bool(high))
    u=int(side!=-1 and len(high)==1 and high[0]!=side)
    for i in high:
        da,du=counts(t[i],b,i)
        a+=da
        u+=du
    return a,u

def verify(t,k,b):
    path=[]
    v=t
    i=k
    while size(v[0])!=i:
        d=int(i>size(v[0]))
        path.append((d,size(v[1-d]),size(v)))
        if d:i-=size(v[0])+1
        v=v[d]
    c,l,r=split(t,k)
    assert len(path)==c
    a,u=counts(t,b)
    aa,uu=counts(l,b)
    ar,ur=counts(r,b)
    da=aa+ar-a
    du=uu+ur-u
    h=clean=turns=debt=0
    for j in range(len(path)-2,-1,-2):
        d,g,_=path[j]
        e,p,s=path[j+1]
        if s<b:continue
        h+=1
        if d==e:
            clean+=int(max(g,p)<b)
            debt+=int(p>=b)
        else:
            turns+=int(p<b)
    assert da+clean<=1,(t,k,b,da,clean)
    assert du+turns<=5+2*debt,(t,k,b,du,turns,debt)
    assert h+da+du<=6+(h-clean-turns)+2*debt
    return h,clean,turns,debt

def random_tree(n,rng):
    if not n:return None
    a=rng.randrange(n)
    return random_tree(a,rng),random_tree(n-1-a,rng)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    total=0
    for n in range(1,10):
        for t in shapes(n):
            for k in range(n):
                for b in range(1,n+2):
                    verify(t,k,b)
                    total+=1
    print('exhaustive split-threshold pairs',total)
    rng=Random(231)
    for _ in range(200):
        n=rng.randint(10,100)
        t=random_tree(n,rng)
        b=rng.choice([1,2,3,5,7,11,15])
        pending=[t]
        H=D=P=C=0
        while pending:
            v=pending.pop()
            k=rng.randrange(size(v))
            h,g,z,d=verify(v,k,b)
            H+=h
            D+=h-g-z
            P+=d
            c,l,r=split(v,k)
            C+=c
            pending.extend(s for s in (l,r) if s)
        assert H<=sum(counts(t,b))+6*n+D+2*P
        assert C<=2*H+b*n
        counts.cache_clear()
    print('200 complete histories passed')
