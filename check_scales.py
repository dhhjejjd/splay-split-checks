"""Check frozen interiors between arbitrary straight-run guards."""
from check_witness import rows
from check_gap import chain,shapes
from random import Random

def runs(t,o):
    out=[[] for _ in o]
    for x,intervals in rows(t,o).items():
        keys={v for J in intervals for v in (J.start-1,J.stop-1)}
        out[o.index(x)]=sorted(keys or {x})
    return out

def compare(A,B):
    B=set(B)
    count=0
    for i,a in enumerate(A):
        for j in range(i+2,len(A)):
            b=A[j]
            inside=sorted(v for v in B if a<v<b)
            assert set(inside)<=set(A[i+1:j])
            # Any two consecutive old interior nodes include an upper partner.
            assert all(u not in B or v not in B for u,v in zip(A[i+1:j-1],A[i+2:j]))
            assert len(inside)<=(j-i)//2
            count+=1
    return count

def test(t,o):
    R=runs(t,o)
    total=0
    for i,A in enumerate(R):
        if len(A)<3:continue
        # A protected interval must exclude the source itself.
        for j in range(i+1,len(o)):
            if len(R[j])<2:continue
            for seg in segments(A,o[i:j+1]):
                total+=compare(seg,R[j])
    return total

def segments(A,deleted):
    last=-1
    for x in sorted(deleted)+[max(A)+1]:
        if x>last:
            yield [a for a in A if last<a<x]
            last=x

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(243)
    total=hist=0
    for n in range(1,10):
        for t in shapes(n):
            total+=test(t,rng.sample(range(n),n))
            hist+=1
    for n in range(10,51):
        for _ in range(3):
            total+=test(chain(n),rng.sample(range(n),n))
            hist+=1
        total+=test(chain(n),list(reversed(range(n))))
        hist+=1
    print(hist,total)
    for x in range(1024,1032):
        y=[x-2**i for i in range(3,11)]
        assert y[-1]<512 and min(y[:-1])>=512 and max(y)<1024
        assert y[1]>=1008 and y[2]<1008 and y[4]>=896 and y[5]<896
    cap=112
    for _ in range(7):cap=(cap+1)//2
    assert cap==1
    print('eight-source exclusion passed')
