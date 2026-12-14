"""Check the initial-run inequalities, using the rotation code in check_sizes."""
from check_sizes import shapes, size, split
from check_turns import counts, random_tree
from random import Random

def rim(t):
    keys=set()
    for d in (0,1):
        u=t
        base=0
        while u:
            x=base+size(u[0])
            keys.add(x)
            if d:base=x+1
            u=u[d]
    return keys

def test(t,k):
    before=rim(t)
    c,l,r=split(t,k)
    after=rim(l)|{i+k+1 for i in rim(r)}
    path=[]
    u=t
    base=0
    while u:
        x=base+size(u[0])
        if k==x:break
        d=int(k>x)
        path.append((x,d,size(u[1-d]),size(u)))
        if d:base=x+1
        u=u[d]
    assert before-{k}-{x for x,*_ in path}<=after
    delta=len(before)-len(after)-1
    I=E=B=0
    for i in range(len(path)-2,-1,-2):
        g,d,_,_=path[i]
        p,e,_,_=path[i+1]
        assert p in after
        if d!=e:assert g in after
        if g not in before:I+=1
        elif p in before and d==e:E+=1
        else:B+=1
    assert B<=1 and I+delta<=E and c+2*delta<=4*E+3
    for b in range(1,size(t)+2):
        A=counts(t,b)[0]
        da=counts(l,b)[0]+counts(r,b)[0]-A
        D=0
        for i in range(len(path)-2,-1,-2):
            g,d,s,_=path[i]
            p,e,q,h=path[i+1]
            D+=int(g in before and p in before and d==e and h>=b and max(s,q)>=b)
        assert c+2*delta+4*da<=4*D+7+4*((b-1)//2)
    return c,E,I

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    ntests=0
    for n in range(1,10):
        for t in shapes(n):
            for k in range(n):
                test(t,k)
                ntests+=1
    print('exhaustive splits',ntests)
    rng=Random(366)
    for _ in range(120):
        n=rng.randrange(20,85)
        t=random_tree(n,rng)
        todo=[t]
        C=E=I=0
        while todo:
            v=todo.pop()
            k=rng.randrange(size(v))
            c,e,i=test(v,k)
            C+=c
            E+=e
            I+=i
            _,l,r=split(v,k)
            todo.extend(w for w in (l,r) if w)
        assert C<=2*(n-len(rim(t)))+4*E+3*n
        counts.cache_clear()
    print('120 full histories passed')


