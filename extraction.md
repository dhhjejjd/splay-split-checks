# Long visits in full split searches

Consider [Lucas's split problem](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
(Pettie, p. 2). Use bottom-up splay on consecutive ranks starting at
zero. Remove the requested root, leave its two children separate and
eventually delete every key. A visit (x,v) counts one strict ancestor
v in the search for x, so total visits equal individual rotations.
Distance means original rank difference |x-v|, not tree depth.

**Distance bound.** For 2 <= b <= n the number of visits at distance
at least b, including those after the first turn, is

    O(n (1 + log2(log2 n / log2 b))).

Thus every fixed positive power threshold n^epsilon gives a linear
bound with constant O(1+log(1/epsilon)) for 0 < epsilon <= 1.
The key estimate here removes a logarithmic loss in the partition
bound of [the earlier block argument](multi.md). It is not an
improvement on the [iterated-logarithm estimate](level.md) for the
unrestricted cost. The analysis uses actual row dynamics directly.
It does not show that the [local packet estimate](dynamics.md) alone
implies a linear bound.

## A partition with arbitrary block lengths

Fix any interval P of N ranks and partition it into q nonempty
consecutive blocks. Use the actual history, without projecting
operations onto P. For x in P the row consists of the starting
keys of the initial straight run of search edges. Count T_x row
entries in P outside the block of x and h_x distinct blocks among
these entries. For any r chosen sources in P we claim

    sum T_x = O(N + q sqrt(r)).

First, writing m_x(B) for the number of row entries in block B,
the [outside-search lemma](multi.md) yields

    sum_x sum_{B not containing x} max(0,m_x(B)-3) <= 6N.

This applies to any subset by nonnegativity. Rows with T_x > 8h_x
therefore contribute at most (8/5)6N since T_x-3h_x > 5T_x/8.
For the rest it suffices to sum h_x. Those below 16 cost O(r).

## Two internal blocks

For dyadic H >= 16 take the remaining rows with H <= h_x < 2H.
List their h_x hit blocks in increasing rank order. Choose i from
positions 2 through H/4+1 and j from the last H/4 positions before
the final position. These are block identifiers, giving H^2/16
distinct pairs per row. Write m for the number of row entries
in the blocks strictly between i and j. The block of x cannot
intervene because the entire row lies on one side of x. Thus

    H/4 <= m-1 < 16H.

Indeed at least H/2-2 blocks intervene, and T_x <= 8h_x.

For a fixed pair in this class, the next selected output contains
both earlier guard keys, one chosen from each of i,j. This is why
we excluded the first and last hits. The next output has a hit
strictly below i and another strictly above j, and contains every
rank in between. No deletion in the closed guard interval has
occurred through the next source, including that split itself.

By the [two-guard lemma](scales.md) the next visits in these
intermediate blocks can only be old lower partners. Those m
entries are consecutive along the run and partners alternate, so

    m_next <= ceil(m/2),     m_next-1 <= (m-1)/2.

The displayed range permits at most six occurrences of the pair
at this H. If r_H counts rows, then

    r_H H^2/16 <= 6 binom(q,2),    r_H <= min(r,48 q^2/H^2).

Sum 2H r_H over dyadic H, splitting at q/sqrt(r) for r positive.
The increasing and decreasing geometric sums cost O(q sqrt(r)).
This proves the claim. In particular q up to sqrt(N) costs O(N),
even with unequal block sizes.

## Returning to full paths

For any fixed global partition let X count all initial-row
entries in a different block from their source. The [union
potential](union.md) with selected gaps at all internal boundaries
bounds all full-path visits across blocks by

    20n + 4X.

Indeed the initial activation costs at most 2n, and the number
of regions met by an initial run including its endpoint is at most
two plus the number of outside entries in that row. Every visited
ancestor across a boundary is on a selected gap path. This step
is applied only to a global partition. For example q arbitrary
global blocks give O(n+q sqrt(n)) full-path visits across them.

To obtain the distance estimate, recursively partition any interval
of size N > b into ceil(sqrt(N)) balanced consecutive blocks.
Count initial entries at the first separation of source and entry.
Each parent costs O(N) by the partition claim, hence O(n) per
level. The largest child has size at most ceil(sqrt(N)). After
t levels every continuing size is at most ceil(n^(1/2^t)), since
ceiling and square root with final ceiling commute. Stop by
t = ceil(log2(log2 n/log2 b)). Apply the union potential once,
to the final partition. A visit of distance at least b necessarily
crosses it. This proves the distance bound.

## Remaining obstruction

On any sequence of histories with cost C and C/n tending to infinity,
put rho = C/n. Even for b = ceil(n^(2^(-sqrt(rho)))) the long visits
would be O(n(1+sqrt(rho))) = o(C). Almost all visits would therefore
lie at subpolynomial rank distances. The argument does not sum the
short-distance costs with a uniform linear budget.

## Checks

Run python check_extraction.py with assertions enabled. It checks
360 history and partition combinations including proper intervals,
buffered guard retention, lower-partner inclusion, per-scale pair
counts and the global full-path inequality. These are finite checks.
There is no machine formalization or priority claim.
