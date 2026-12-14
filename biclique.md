# How many keys does a rectangle of asymmetric records need?

Consider Lucas's split problem as stated by [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf).
Use bottom-up splay, remove the root, and keep the two outputs separate.
Take a complete deletion order on consecutive ranks starting at zero.

Join a source split x to a target deletion y for each record of
[class A](sharing.md). Write N(r,t) for the minimum number of keys
admitting r distinct sources all joined to the same t distinct targets.
For r >= 1 and t >= 3 we have, uniformly,

    (t-2) D_(r-1) < N(r,t) <= (t+1)(D_(r-1)+1) + (t+4) 2^r + 1.

In particular N(r,t) = Theta(t D_(r-1)). Arbitrarily large complete
bipartite patterns occur even with a single orientation. This rules
out a fixed forbidden rectangle argument for A. The estimate alone
does not bound total A linearly or settle the split conjecture.

## Definitions

The initial straight run gives a list of starting keys of its edges.
Pair strict ancestors from the bottom of the entire search path.
For each pair (g,p), upper then lower, wholly in the list, take the first
deletion y in the subtree hanging at g after the split. These are the
full targets of the source. To qualify for A, g must have a predecessor
u in the list. Write lo,hi for u,p in increasing order. The hanging
subtree contains exactly the open interval (lo,hi).

Take s = 2^k the largest power of two at most min(g-lo,hi-g).
Let [a,b] be the aligned block of s consecutive ranks containing g.
Write [L,R] for the output interval on this side of the split. Set

    h_k = max(k+1, ceil(sqrt(s)), ceil(s/(k+1)^2)),
    D_k = 2^h_k.

A requires either D_k < a-y <= (a-L)/2 or D_k < y-b <= (R-b)/2.
In the first case hi-g < 2s, since g-lo > D_k >= 2s.
In the second case g-lo < 2s. The sequence h_k is nondecreasing
by inspection through k=2 and monotonicity of all terms thereafter.

## Spacing in original ranks

Fix two full targets y<z. At the i-th common source, starting at one,
any two distinct initial-run list keys strictly between y and z
are at distance at least 2^(i-1).

Indeed, the [separator argument](gap.md) gives a set inclusion.
After the earlier source the hanging subtrees of y,z stay intact
through the next common source. Outside them the only ancestors of
either target strictly between y,z are the lower partners separating
their two pairs. This follows by reading the output spine in either
direction. Searches before and including the next common source
must be outside [y,z] or in other components. Any visited key in
(y,z) was already ancestral to the nearer endpoint, and unvisited
nodes cannot gain descendants. Thus every later list key in (y,z)
at the next common source belongs to those earlier separators.

Two such separators have an intervening upper partner in the earlier
list, also strictly in (y,z). Starting with unit spacing, induction
doubles the minimum distance. This reasoning permits skipped rows
and changes of direction.

Apply this to the two extreme common targets at the last of r sources.
For each interior common target its g and both u,p are strictly between
the extremes, by disjointness and ordering of the hanging intervals.
Consequently s >= 2^(r-1). Its interval contains both g and its target
at distance greater than D_k >= D_(r-1). Summing over t-2 disjoint
intervals proves the lower bound. Only the interior targets at the
last source need class A for this argument.

## Construction

Put M = 2^r, W = D_(r-1)+1. Use a right spine of m_0 = (t+3)M nodes
with zero-based indices h and keys

    F(h) = W + M + 1 + h + W min(t, floor(h/M)).

Fill all missing smaller ranks as left subtrees at their next spine
key. The number of keys is F(m_0-1)+1, the displayed upper bound.
Choose q_j = jM-1 and y_j = F(q_j)+1 for 1 <= j <= t.

At step i+1, 0 <= i < r, track a right spine prefix of length m_i
starting at the root. Split at its greatest even depth below m_i,
continuing on the smaller output. All strict ancestors pair up.
Reading their lower partners gives the next prefix with

    m_(i+1) = floor((m_i-1)/2).

Other nodes beyond the prefix are irrelevant. By induction its original
indices at step i are (h+1)2^i-1 for 0 <= h < m_i. Since
m_r >= m_0/M-2 = t+1, all indices q_1 through q_(t+1) survive
every step. Each is a lower partner, so the pair just following q_j
for j <= t has predecessor F(q_j) and keys

    g = F(q_j+2^i) = y_j + W + 2^i - 1,
    p = F(q_j+2^(i+1)) = g + 2^i.

Delete the y_j immediately after the r sources, then finish arbitrarily.
The sources were all larger than these p keys in their respective
steps, and the t intervals in each step are disjoint. Thus y_j is
indeed the first deletion in its interval. Here s = 2^i, L = 0 and

    D_i < W <= a-y_j <= W + 2^i - 1 <= y_j.

This verifies both conditions of A regardless of alignment.

For a budget of at most n keys, the largest possible r as n/t tends
to infinity is therefore (logs base two)

    log log(n/t) + 2 log log log(n/t) + O(1).

Indeed h_(r-1) is eventually ceil(2^(r-1)/r^2). Sandwich n between
N(r,t) and N(r+1,t) to get log log(n/t) = r - 2 log r + O(1),
then substitute r asymptotic to log log(n/t).

## Checks

Run `python check_biclique.py` with assertions enabled. It compares
successive lists against earlier lower partners, checks spacing,
replays square examples through r=5 in both orientations, and checks
construction arithmetic through r=12. These finite tests supplement
the proof. No proof assistant formalization is included.
