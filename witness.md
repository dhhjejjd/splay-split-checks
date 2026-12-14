# Chronological matching and a local bound for outside searches

For [Lucas's split problem, Pettie p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
use full bottom-up deletions and the [interval records](dual.md).
Each initial straight run contributes one record per edge, with
gap interval J between its endpoints and gap interval I of the
starting node's subtree. Number the gap just before key y by y.
Write H for the minimum fixed R+U score and C for rotations.

## A matching that only looks forward

Make two copies of the records. On the left omit the last edge
of each nonempty run. Connect a left record e at split x to
every right record at split y whenever gap y belongs to J_e.
Let M be maximum matching size. Then

    H <= n + M,          M <= C <= 45n + 8M.                 (1)

Indeed y is in the current component of x, as both endpoints of
e are there and its keys form an interval. Also y differs from x.
For a nonfinal run edge both endpoints are strictly on the same
side of x, since the search continues in that direction. Thus x
is a strict deletion-tree ancestor of y. In a single run the J
intervals are disjoint, so projecting matched pairs to arcs x to y
gives a simple directed graph.

Take a vertex cover of size M. For completeness, from unmatched
left vertices follow unmatched edges to the right and matched edges
back to the left. No unmatched right vertex is reached by maximality
of the matching size. Unreached left vertices and reached right
vertices cover all edges and count exactly one per matched pair.

Discard records represented in the cover on either side and the
omitted final records. For any surviving record at y, gap y is in
its I interval since the starting subtree contains y. No surviving
J can cover this gap by construction. The deletion criterion proves
the bound on H. Now use C <= 37n + 8H and M at most the number of
initial-run edges, proving (1).

## An interval pays for repeated visits from outside

Fix a contiguous set B of b keys. Let m_x count nodes in B on
the initial run at x, including its end. For every matching let
d_x(B) count projected arcs from x into B. Then

    sum_{x outside B} max(0,m_x-3) <= 6b,
    sum_{x outside B} max(0,d_x(B)-4) <= 6b.                 (2)

Track the union of the [two gap paths](cut.md) immediately bounding
B, restricted to nodes of B. Route each gap to its own output even
after the two gaps separate. Initially the union has size at most b.
Each deletion inside B can add at most two nodes, one per path.

An outside deletion cannot add a node to this restricted union.
Reflect to put x to the right. By the gap entry argument a new
path node p in B must be the lower partner of the last common
node y of the gap and x searches, with y < p < x and a right-right
step. For the right boundary gap this is impossible since y would
already be to its right. For the left boundary, if p is in B then
the right boundary follows the old search to y and on to p. Indeed
that gap lies between the left boundary and x and is right of y.
It belongs to the same component whenever the left boundary and x
do. Hence p was already in the union.

If m_x >= 2 the run is increasing, since a decreasing run can
first enter B only at its last node. The m_x nodes form a consecutive
segment on the old right-boundary path. A turn at a node in B
would require x smaller than that node, contrary to x being to
the right. Omit the first node in B. Of the remaining m_x-1
strict ancestors at most one at each end is outside a complete
pair within this shorter segment. All complete pairs there are
right-right steps.
Each upper member g drops off the right-boundary path by hanging
to the left of its lower partner. It also misses the left boundary,
since its new subtree lies strictly above the preceding run key
in B in key order. This follows from the two old side slots that
become g's children. Later rotations reattach that subtree intact.
Hence at least (m_x-3)/2 nodes leave. Telescoping proves the first
bound. At most m_x+1 disjoint run intervals J can meet the gaps
numbered by B, by monotonicity of the run. This proves the second.

## Why the interval estimate needs a further ingredient

Recursively bisect the ordered keys. At each division, (2) bounds
arcs across the division in both directions by at most ten times
the parent size. Counting an arc at its first separation gives
M <= 10n ceil(log_2 n) for n >= 1. This is a consequence of the
local estimate alone, not a claim of an improved general bound.

That logarithm is necessary for abstract simple graphs satisfying
the second inequality of (2) and deletion ancestry alone. On
n = 2^k keys deleted in descending order include x to x-2^j for
every nonnegative destination and j >= 0. There are (k-1)n+1 arcs.
For an outside x only sources to the right can reach B. If two or
more destinations are in B, the largest contributing power of two
is less than 2b, since its distance from the next smaller power
is at least half its size. For each power p at most p outside
sources can reach B by subtracting p. Charging only
the smaller powers at each source leaves powers below b, whose
sum is less than 2b. Thus even the excess above one is at most 2b.
No realization by a splay history is asserted. The missing step
is to use additional constraints of actual runs to show M = O(n).

Run `python check_witness.py` beside the earlier checkers. It tests
516,369 local interval cases through eight keys, 5,411 full histories
through five keys, and the abstract construction through 128 keys.
No proof assistant verification or priority claim is made.
