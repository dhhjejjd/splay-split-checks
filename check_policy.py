"""Exact minimum of R+A+U on a full, given history."""
from check_cut import path,split,size,shapes

def geometry(t):
    n=size(t)
    routes=[sum(1<<x for x in path(t,i-.5)) for i in range(n+1)]
    exterior=routes[0]|routes[-1]
    weights=[1 if exterior>>i&1 else 2 for i in range(n)]
    slots=[sum(1<<i for i,r in enumerate(routes) if r>>x&1) for x in range(n)]
    return routes,weights,slots

def data(t):
    routes,w,slots=geometry(t)
    marks=[0]
    for r in routes:marks += [a|r for a in marks]
    return marks,w,slots

def terms(t,k):
    seq=path(t,k)
    slots=geometry(t)[2]
    cost=[]
    need=[]
    for x,y in zip(seq,seq[1:]):
        if (x<y)!=(seq[0]<k):break
        cost.append((2<<max(x,y))-(2<<min(x,y)))
        need.append(slots[x])
    return cost,need

def transform(f,w):
    # Output indexed by inherited node mask.
    for j,c in enumerate(w):
        bit=1<<j
        for base in range(0,len(f),2*bit):
            for i in range(base,base+bit):
                a,b=f[i],f[i+bit]
                f[i],f[i+bit]=min(a,b+c),min(a,b)

def build(t,o):
    n=size(t)
    if not n:return [0,0],lambda s: {}
    k=o[0]
    _,l,r=split(t,k)
    L,left=build(l,tuple(x for x in o if x<k))
    R,right=build(r,tuple(x-k-1 for x in o if x>k))
    c,u=terms(t,k)
    m,w,slots=data(t)
    f=[float('inf')]*(1<<n)
    base=[]
    for s,a in enumerate(m):
        z=L[s&((2<<k)-1)]+R[s>>(k+1)]
        z+=sum(bool(s&v) for v in c)+sum(not(s&v) for v in u)
        base.append(z)
        f[a]=min(f[a],z)
    transform(f,w)
    def trace(old):
        def score(s):
            new=m[s]&~m[old]
            return base[s]+sum(v for j,v in enumerate(w) if new>>j&1)
        s=min(range(len(m)),key=score)
        assert score(s)==f[m[old]]
        plan=left(s&((2<<k)-1))
        plan[k]=s
        plan.update({x+k+1:v for x,v in right(s>>(k+1)).items()})
        return plan
    return [f[a] for a in m],trace

def solve(t,o):
    table,trace=build(t,o)
    return table[0],trace(0)

def intervals(t,o):
    if not t:return [],[]
    k=o[0]
    _,l,r=split(t,k)
    c,u=terms(t,k)
    cl,ul=intervals(l,[x for x in o if x<k])
    cr,ur=intervals(r,[x-k-1 for x in o if x>k])
    return c+cl+[v<<(k+1) for v in cr],u+ul+[v<<(k+1) for v in ur]

def fixed(t,o):
    c,u=intervals(t,o)
    _,w,slots=geometry(t)
    c=c+[v for j,v in enumerate(slots) for _ in range(w[j])]
    n=size(t)
    dp=[0]
    for j in range(n+2):
        best=float('inf')
        for i in range(-1,j):
            def hit(v):return bool(v>>j&1) and (i<0 or not(v>>i&1))
            best=min(best,dp[i+1]+sum(map(hit,c))-sum(map(hit,u)))
        dp.append(best)
    return dp[-1]+len(u)

def example(q):
    from check_gap import chain
    t=None
    for _ in range(q):t=t,chain(3)
    return t,tuple(4*i+x for i in reversed(range(q)) for x in (0,3,1,2))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    from itertools import permutations
    count=0
    for n in range(1,5):
        for t in shapes(n):
            for o in permutations(range(n)):
                d,plan=solve(t,o)
                f=fixed(t,o)
                assert d<=f and (n>=4 or d==f)
                count+=1
    print(count,'histories through four keys')
    for q in range(1,5):
        t,o=example(q)
        d,plan=solve(t,o)
        f=fixed(t,o)
        assert (d,f)==(2*q,3*q)
        print(q,d,f,plan if q==1 else '')
