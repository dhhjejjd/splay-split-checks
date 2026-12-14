"""Local path accounting and a chronological matching bound."""
from check_cut import path,split,size,shapes
from check_dual import certificate
from itertools import permutations

def run(t,x):
    p=path(t,x)
    out=[p[0]]
    for a,b in zip(p,p[1:]):
        if (a<b)!=(p[0]<x):break
        out.append(b)
    return out

def local(t,x):
    n=size(t)
    _,l,r=split(t,x)
    V=run(t,x)
    old=[set(path(t,i-.5)) for i in range(n+1)]
    new=[set(path(l,i-.5) if i<=x else path(r,i-.5,x+1)) for i in range(n+1)]
    for a in range(n):
        for b in range(a+1,n+1):
            keys=set(range(a,b))
            before=(old[a]|old[b])&keys
            after=(new[a]|new[b])&keys
            if x in keys:
                assert len(after-before)<=2
            else:
                m=len(keys.intersection(V))
                assert after<=before and max(0,m-3)<=2*len(before-after)
    return n*(n+1)//2

def rows(t,o,base=0):
    if not t:return {}
    x=o[0]
    _,l,r=split(t,x)
    V=run(t,x)
    return {base+x:[range(base+min(a,b)+1,base+max(a,b)+1)
                    for a,b in zip(V,V[1:])]} | rows(l,[k for k in o if k<x],base) | rows(r,[k-x-1 for k in o if k>x],base+x+1)

def audit(t,o):
    A=rows(t,o)
    edges={}
    for x,row in A.items():
        for i,J in enumerate(row[:-1]):
            E=edges[x,i]=[]
            for y in J:
                assert o.index(y)>o.index(x)
                E.extend((y,j) for j in range(len(A[y])))
    match={}
    def augment(u,seen):
        for v in edges[u]:
            if v in seen:continue
            seen.add(v)
            if v not in match or augment(match[v],seen):
                match[v]=u
                return True
        return False
    for u in edges:augment(u,set())
    pairs=[(x,y) for (y,j),(x,i) in match.items()]
    assert len(set(pairs))==len(pairs)
    n=len(o)
    assert certificate(t,o,False)[0]<=n+len(pairs)
    for a in range(n):
        for b in range(a+1,n+1):
            block=range(a,b)
            assert sum(max(0,sum(y in block for z,y in pairs if z==x)-4)
                       for x in o if x not in block)<=6*(b-a)
    return len(pairs)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    count=hist=M=0
    for n in range(1,9):
        for t in shapes(n):
            for x in range(n):count+=local(t,x)
            if n<=5:
                for o in permutations(range(n)):
                    M+=audit(t,o)
                    hist+=1
    print(count,hist,M)
    for k in range(1,8):
        n=2**k
        out=[{x-2**j for j in range(k) if x>=2**j} for x in range(n)]
        assert sum(map(len,out))==(k-1)*n+1
        for a in range(n):
            for b in range(a+1,n+1):
                B=set(range(a,b))
                extra=sum(max(0,len(out[x]&B)-1) for x in range(b,n))
                assert extra<=2*len(B)
    print('abstract graphs through 128 vertices passed')
