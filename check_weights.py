"""Rebuild the expiry paths and optimize small instances by enumeration."""
from itertools import product
from check_links import marks
from check_gap import chain

def instance(r,q):
    m=6*2**r-3
    t=None
    for _ in range(q):
        t=t,chain(m-1)
    order=list(reversed(range(m*q)))
    data,parent=marks(t,order)
    rows=[[v for v,l,h in row] for row in data]
    paths=[]
    for i in range(q):
        start=i*m
        segment=rows[start:start+m]
        assert all((q-i-1)*m<=v<(q-i)*m for row in segment for v in row)
        common=sorted(set.intersection(*map(set,segment[:r])))
        assert len(common)>=3
        a=common[1]
        bs=[row[row.index(a)-1] for row in segment[:r]]
        assert len(set(bs))==r and a>max(bs)
        for j,b in enumerate(bs[:-1]):
            x=order[start+j+1]
            path=set()
            v=a
            while v!=x:
                v=parent[v]
                path.add(v)
            assert parent[a] in path and min(path)>b
            assert path<=set(order[start:start+m])
            paths.append((b,path))
    return paths

def optimum(q,h,L):
    return h*sum(1+i//L for i in range(q))

def brute(paths,L):
    # Enumerate layer assignments. For each subset solve weighted hitting
    # by branching on every possible node of its first uncovered path.
    from functools import cache
    @cache
    def cost(ids):
        @cache
        def cover(todo):
            if not todo:return 0
            return min(sum(paths[j][0]<x for j in ids)+
                       cover(tuple(j for j in todo if x not in paths[j][1]))
                       for x in paths[todo[0]][1])
        return cover(ids)
    return min(sum(cost(tuple(j for j,c in enumerate(colors) if c==l))
                   for l in range(L))
               for colors in product(range(L),repeat=len(paths)))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    cases=assignments=0
    for r in range(2,6):
        for q in range(1,5):
            paths=instance(r,q)
            for L in range(1,q+1):
                if L**len(paths)>10000:continue
                assert brute(paths,L)==optimum(q,r-1,L)
                cases+=1
                assignments+=L**len(paths)
    print(cases,assignments)
