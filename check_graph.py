"""Audit the decomposition using rows of blocks and deletion times."""
from check_links import marks
from check_gap import shapes, chain
from random import Random

def audit(t,order):
    n=len(order)
    time={v:i for i,v in enumerate(order)}
    rows,parent=marks(t,order)
    groups={}
    edges=set()
    fresh=set()
    colors={}
    lca={}
    inc=set()
    comp=set()
    for row in rows:
        for (y,a,p),(z,q,b) in zip(row,row[1:]):
            assert p+1==q
            edge=(y,z)
            edges.add(edge)
            w=min(range(y,z+1),key=time.get)
            assert w in (y,p,z)
            if w==p:
                inc.add(edge)
                lca[edge]=p
                assert p==next(v for v in range(y+1,n) if time[v]<time[y])
                assert p==next(v for v in range(z-1,-1,-1) if time[v]<time[z])
                if p in groups:
                    u,v=groups[p]
                    assert y<=u and z>=v
                    if edge==(u,v):continue
                token=(y,1) if p not in groups or y<groups[p][0] else (z,-1)
                assert token not in fresh
                fresh.add(token)
                groups[p]=edge
            else:
                comp.add(edge)
                u=z if w==y else y
                while u!=w:u=parent[u]
    assert inc.isdisjoint(comp) and len(fresh)==len(inc)
    assert sum(map(len,rows))<=2*len(edges)+2*n
    for p in order:
        forbidden={colors[lca[e]] for e in inc if p in e}
        assert len(forbidden)<=2
        colors[p]=min({0,1,2}-forbidden)
    for a,b in inc:
        for c,d in inc:
            if a<c<b<d:
                p,q=lca[a,b],lca[c,d]
                assert (p in (c,d) or q in (a,b)) and colors[p]!=colors[q]
    ancestors={}
    for v in order:
        par=parent[v]
        ancestors[v]=set() if par is None else ancestors[par]|{par}
    sizes=[1]*n
    for v in reversed(order[1:]):sizes[parent[v]]+=sizes[v]
    for k in (1,2,4):
        near=set()
        small=far=0
        for y,z in comp:
            v,u=sorted((y,z),key=time.get)
            r=sum(y<x<z for x in ancestors[u])
            if r<k:
                slot=(u,1 if v>u else -1,r)
                assert slot not in near
                near.add(slot)
            elif sizes[u]<=k:small+=1
            else:far+=1
        assert small<=2*k*n+2*n
        assert len(edges)<=(4+4*k)*n+far
    return len(inc),len(comp)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    example=[9,8,2,7,4,0,5,1,3,6]
    data,_=marks(chain(10),example)
    assert [[y for y,a,b in row] for row in data[:2]]==[[1,3,5,7],[0,4]]
    audit(chain(10),example)
    rng=Random(93)
    I=J=num=0
    for n in range(1,10):
        for t in shapes(n):
            a,b=audit(t,rng.sample(range(n),n))
            I+=a
            J+=b
            num+=1
    for n in range(10,101):
        for _ in range(10):
            a,b=audit(chain(n),rng.sample(range(n),n))
            I+=a
            J+=b
            num+=1
    print(num,I,J)
