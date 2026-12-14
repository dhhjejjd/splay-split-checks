"""Exact small checks for the split range argument."""
from functools import cache
from collections import Counter

@cache
def shapes(n):
    if not n:
        return (None,)
    return tuple((a,b) for i in range(n) for a in shapes(i)
                 for b in shapes(n-i-1))

@cache
def size(t):
    return 0 if not t else 1+size(t[0])+size(t[1])

@cache
def product(t):
    return 1 if not t else size(t)*product(t[0])*product(t[1])

def power(t):
    n=size(t)
    return product(t)*n**(2*n)

def rotate(t,d):
    l,r=t
    if d==0:
        a,b=l
        return (a,(b,r))
    a,b=r
    return ((l,a),b)

def put(t,d,v):
    return (t[0],v) if d else (v,t[1])

def split(t,k):
    path=[]
    while k!=size(t[0]):
        d=int(k>size(t[0]))
        path.append((t,d))
        if d:
            k-=size(t[0])+1
        t=t[d]
    cost=len(path)
    while len(path)>=2:
        p,e=path.pop()
        g,d=path.pop()
        p=put(p,e,t)
        if d==e:
            t=rotate(rotate(put(g,d,p),d),d)
        else:
            t=rotate(put(g,d,rotate(p,e)),d)
    if path:
        p,d=path.pop()
        t=rotate(put(p,d,t),d)
    return cost,t[0],t[1]

def path(n):
    t=None
    for i in reversed(range(n)):
        t=(t,None) if i%2 else (None,t)
    return t

def profile(t):
    # Twice the mirror-averaged histogram, without rounding.
    result=Counter()
    stack=[(t,0)]
    while stack:
        v,d=stack.pop()
        if v:
            a,b=map(size,v)
            result[d,size(t),a,b]+=1
            result[d,size(t),b,a]+=1
            stack.extend((u,d+1) for u in v)
    return result

def check():
    count=0
    for n in range(1,10):
        for t in shapes(n):
            for k in range(n):
                c,l,r=split(t,k)
                assert (size(l),size(r))==(k,n-k-1)
                assert 2**c*power(l)*power(r)<=2*power(t)
                count+=1
    total=0
    for h in range(1,10):
        n=2**h-1
        c,l,r=split(path(n),n//2)
        assert c==n-1 and profile(l)==profile(r)==profile(path(n//2))
        total=2*total+c
        assert total==h*2**h-2*n
    print(count,'splits, alternating paths through',n,'keys, total comparison cost',total)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check()
