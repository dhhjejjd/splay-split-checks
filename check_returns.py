"""Check strict exits and next visits by explicit bottom-up rotations."""
from check_sizes import size, shapes, split
from check_rim import rim
from functools import cache

def events(t,k,b):
    path=[]
    u=t
    base=0
    while u:
        key=base+size(u[0])
        if key==k:break
        d=int(k>key)
        path.append((key,d,size(u),size(u[1-d])))
        if d:base=key+1
        u=u[d]
    _,l,r=split(t,k)
    after=rim(l)|{k+1+j for j in rim(r)}
    selected=set()
    for i in range(len(path)-2,-1,-2):
        g,d,_,a=path[i]
        _,_,s,c=path[i+1]
        if all(row[1]==d for row in path[:i+2]) and s>=b and max(a,c)>=b:
            selected.add(g)
    return selected,selected-after,l,r

@cache
def best(t,b):
    out=[0]*size(t)
    for k in range(size(t)):
        _,strict,l,r=events(t,k,b)
        future=best(l,b)+(0,)+best(r,b)
        for i,v in enumerate(future):
            out[i]=max(out[i],v+(i in strict))
    return tuple(out)

def witness(n,b):
    r=(n-b-2)//2
    if r<=0:return
    u=None
    for _ in range(n-2-2*r):
        u=(u,None)
    for _ in range(r):
        u=(u,(None,None))
    t=(None,(None,u))
    assert size(t)==n
    for j in range(r):
        old=t
        for z in range(2):
            k=size(t)-1
            chosen,strict,t,right=events(t,k,b)
            assert (1 in strict)==(z==0) and right is None
            assert (1 in rim(t))==(z==1)
        assert t==(None,(None,old[1][1][0]))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for n in range(1,10):
        for b in range(n+1):
            actual=max(max(best(t,b)) for t in shapes(n))
            assert actual==max(0,(n-b-2)//2),(n,b,actual)
    print('54 exhaustive (n,b) checks through n=9')
    for n in range(4,81):
        for b in range(n-3):
            witness(n,b)
    print('3003 nested examples through n=80')
