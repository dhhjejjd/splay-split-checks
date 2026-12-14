"""Alternating extrema on a right chain. Run with assertions enabled."""
from check_dual import price, certificate, verify
from check_gap import chain


def witness(n):
    child = [[None, i+1 if i+1 < n else None] for i in range(n)]
    root, lo, hi = 0, 0, n-1
    events, order = [], []
    rotations = 0
    for step in range(n):
        d = 1-step%2
        x = hi if d else lo
        order.append(x)
        stack = []
        a, b = lo, hi+1
        while root != x:
            y = child[root][d]
            events.append((min(root,y)+1, max(root,y), 1))
            events.append((a,b,-1))
            if d:
                a = root+1
            else:
                b = root
            stack.append(root)
            root = y
        rotations += len(stack)

        def lift(parent, u):
            child[parent][d] = child[u][1-d]
            child[u][1-d] = parent

        while len(stack) >= 2:
            p, g = stack.pop(), stack.pop()
            lift(g,p)
            lift(p,x)
        if stack:
            lift(stack.pop(),x)
        root = child[x][1-d]
        hi -= d
        lo += 1-d
    assert root is None
    blocks, prices = price(n,events)
    chosen = (2<<n)-1
    for a,b in blocks:
        chosen ^= (2<<b)-(1<<a)
    return order, (rotations-sum(prices),chosen,prices,events)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    for n in range(1,41):
        order, result = witness(n)
        verify(n,result)
        other = certificate(chain(n),order,False)
        assert result[0] == other[0] and sorted(result[3]) == sorted(other[3])
    n = 4096
    order, (score,mask,p,events) = witness(n)
    assert len(events) == 2*18233 and score == 6158
    assert min(p) >= 0 and len(p) == n+2
    assert score == sum(bool(mask & ((2<<b)-(1<<a))) == (w>0)
                        for a,b,w in events)
    # Check every price inequality independently of the optimizer.
    starts = [[] for _ in range(n+1)]
    for a,b,w in events:
        starts[a].append((b,w))
    ends = [0]*(n+1)
    for l in reversed(range(n+1)):
        for b,w in starts[l]:
            ends[b] += w
        weight, budget = 0,p[l]
        for r in range(l,n+1):
            weight += ends[r]
            budget += p[r+1]
            assert weight <= budget
    print(n, len(events)//2, score, "all price inequalities passed")

