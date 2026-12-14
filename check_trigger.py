"""Single-side trigger maxima for the default asymmetric class."""
from itertools import permutations
from check_sharing import exponent,history,marks,chain,shapes

def instance(n,k,D=2):
    y=k+D
    g=y+D+1
    tail=None
    for _ in range(k):tail=None,(tail,None)
    t=None, (chain(g-1),tail)
    extra=n-(3*k+2*D+2)
    assert extra>=0
    for _ in range(extra):t=t,None
    o=list(reversed(range(g+k+1,n)))+[y]+[x for x in range(g+k+1) if x!=y]
    return t,o,y

def check(t,o,D=2):
    n=len(o)
    data=history(t,o)
    blocks,_=marks(t,o)
    by={}
    gone={-1,n}
    for idx,x in enumerate(o):
        row,c=data[x]
        l=max(z for z in gone if z<x)+1
        r=min(z for z in gone if z>x)-1
        gone.add(x)
        if not row:continue
        L,R=(l,x-1) if row[0]<x else (x+1,r)
        for i in range(2-c%2,len(row)-1,2):
            u,g,p=row[i-1:i+2]
            lo,hi=sorted((u,p))
            y,= [v for v,a,b in blocks[idx] if a==lo+1 and b==hi]
            j=min(g-lo,hi-g).bit_length()-1
            s=1<<j
            a=g//s*s
            b=a+s-1
            if a<=y<=b:continue
            d,m=(a-y,a-L) if y<a else (y-b,R-b)
            if 2*d>m or d<=max(D,1<<exponent(j)):continue
            seq=by.setdefault((y,g>y),[])
            if seq:assert abs(g-y)>seq[-1]
            seq.append(abs(g-y))
            assert len(seq)+D<=abs(g-y)
            assert 2*abs(g-y)+2<=R-L+1<=n-idx-1
    assert all(3*len(v)+2*D+2<=n for v in by.values())
    return by

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    count=0
    for n in range(1,7):
        for t in shapes(n):
            for o in permutations(range(n)):
                assert not check(t,o)
                count+=1
    print(count,'small histories')
    for n in range(9,241):
        k=(n-6)//3
        t,o,y=instance(n,k)
        assert check(t,o)[y,True]==list(range(3,k+3))
    print('extremizers through 240 keys passed')
    for D in (4,8,16,32):
        for k in range(1,25):
            n=3*k+2*D+2
            t,o,y=instance(n,k,D)
            assert check(t,o,D)[y,True]==list(range(D+1,D+k+1))
    print('96 raised-threshold examples passed')
