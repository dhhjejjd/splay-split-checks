"""Gap-block packing and integral prices for a given interval list."""
from check_policy import geometry,intervals,fixed,shapes
from itertools import permutations

def price(n,events):
    # Closed gap intervals (a,b,w). Pay w for hitting the interval.
    ends=[[] for _ in range(n+1)]
    for a,b,w in events:
        assert 0<=a<=b<=n
        ends[b].append((a,w))
    N=1<<(n+1).bit_length()
    best=[(float('-inf'),0)]*(2*N)
    lazy=[0]*(2*N)
    def change(v,l,r,k,w,insert=False):
        if not insert and r<=k:
            lazy[v]+=w
            best[v]=(best[v][0]+w,best[v][1])
            return
        if l==r:
            assert insert and k==l
            best[v]=(w,k)
            return
        m=(l+r)//2
        if not insert or k<=m:change(2*v,l,m,k,w,insert)
        if k>m:change(2*v+1,m+1,r,k,w,insert)
        val,j=max(best[2*v],best[2*v+1])
        best[v]=(val+lazy[v],j)
    dp=[0,0]
    pred=[0,0]
    for b,row in enumerate(ends):
        change(1,0,N-1,b,dp[b],True)
        for a,w in row:change(1,0,N-1,a,w)
        gain,start=best[1]
        pred.append(start if gain>dp[-1] else b+1)
        dp.append(max(gain,dp[-1]))
    k=n+2
    blocks=[]
    while k:
        if pred[k]<k-1:blocks.append((pred[k],k-2))
        k=pred[k]
    return blocks[::-1],[b-a for a,b in zip(dp,dp[1:])]

def ends(mask):
    return (mask&-mask).bit_length()-1,mask.bit_length()-1

def certificate(t,o,initial=True):
    J,I=intervals(t,o)
    extra=[]
    n=len(o)
    if initial:
        _,w,slots=geometry(t)
        extra=[v for v,c in zip(slots,w) for _ in range(c)]
    events=[(*ends(v),1) for v in J+extra]+[(*ends(v),-1) for v in I]
    blocks,p=price(n,events)
    chosen=(1<<(n+1))-1
    for a,b in blocks:chosen^=(2<<b)-(1<<a)
    score=sum(bool(chosen&v) for v in J+extra)+sum(not(chosen&v) for v in I)
    return score,chosen,p,events

def verify(n,result):
    value,chosen,p,events=result
    assert len(p)==n+2 and min(p)>=0
    assert 0<=chosen<1<<(n+1)
    assert value==sum(bool(chosen&((2<<b)-(1<<a)))==(w>0) for a,b,w in events)
    assert value==sum(w>0 for a,b,w in events)-sum(p)
    for l in range(n+1):
        for r in range(l,n+1):
            assert sum(p[l:r+2])>=sum(w for a,b,w in events if l<=a<=b<=r)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    count=0
    first=None
    for n in range(1,6):
        for t in shapes(n):
            for o in permutations(range(n)):
                full=certificate(t,o)
                bare=certificate(t,o,False)
                verify(n,full)
                verify(n,bare)
                assert bare[0]<=full[0]==fixed(t,o)<=bare[0]+2*n
                if bare[0] and first is None:first=(n,t,o,bare[0])
                count+=1
    print(count,first)
    for n in range(4,102,2):
        from check_gap import chain
        J,I=intervals(chain(n),[n-1]+list(range(n-1)))
        assert J[:n-1]==[1<<i for i in range(1,n)]
        assert all(v>>n for v in I[:n-1])
        assert J[n-1]==4 and I[n-1]==(1<<n)-2
        family=[0]+list(range(2,n))
        assert len(family)==n-1 and sum(J[i] for i in family)==I[n-1]
        for drop in family:
            union=I[n-1]^J[drop]
            assert all(I[i]&~union for i in family if i!=drop)
    print('49 minimal obstruction examples passed')
