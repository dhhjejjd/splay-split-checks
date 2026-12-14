"""One-split gap potentials, all keys and all cuts."""
from check_sizes import shapes,size,split

def path(t,z,base=0):
    out=[]
    while t:
        x=base+size(t[0])
        out.append(x)
        if z==x:break
        if z>x:base=x+1
        t=t[z>x]
    return out

def check(t,k):
    c,l,r=split(t,k)
    search=path(t,k)
    assert c==len(search)-1
    n=size(t)
    total=0
    stats=[]
    for i in range(n+1):
        z=i-0.5
        old=set(path(t,z))
        new=set(path(r,z,k+1) if k<z else path(l,z))
        cross=sum((v<z)!=(k<z) for v in search)
        common=len(old.intersection(search))
        delta=len(new)-len(old)
        assert len(new-old)<=1
        assert cross+2*delta<=3
        assert common+2*delta<=4
        total+=cross
        stats.append((cross+2*delta,common+2*delta))
    assert total==sum(abs(k-v) for v in search)
    return stats

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    count=0
    peaks=[-100,-100]
    for n in range(1,10):
        for t in shapes(n):
            for k in range(n):
                data=check(t,k)
                count+=len(data)
                for j in range(2):
                    peaks[j]=max(peaks[j],max(v[j] for v in data))
    print(count,peaks)
