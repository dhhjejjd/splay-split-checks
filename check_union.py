"""Exhaust all subsets of external gaps for small split instances."""
from check_cut import path,split,shapes
from check_rim import rim

def test(t,n,k):
    _,l,r=split(t,k)
    v=path(t,k)
    top=[v[0]]
    for x,y in zip(v,v[1:]):
        if (x<y)!=(v[0]<k):break
        top.append(y)
    R=rim(t)
    S=rim(l)|{x+k+1 for x in rim(r)}
    before=[]
    after=[]
    for i in range(n+1):
        z=i-0.5
        before.append(set(path(t,z)))
        after.append(set(path(r,z,k+1) if z>k else path(l,z)))
    peak=-100
    for mask in range(1<<(n+1)):
        A=set()
        B=set()
        for i in range(n+1):
            if mask>>i&1:
                A.update(before[i])
                B.update(after[i])
        assert len(B-A)<=1
        d=len({(mask&((1<<(x+1))-1)).bit_count() for x in top})
        change=len(B)+len(B-S)-len(A)-len(A-R)
        K=len(A.intersection(v))
        peak=max(peak,K+2*change-4*d)
        assert K+2*change<=4*d+8
    return peak

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    count=0
    peak=-100
    for n in range(1,8):
        for t in shapes(n):
            for k in range(n):
                peak=max(peak,test(t,n,k))
                count+=1<<(n+1)
    print(count,peak)
