# A forest at every cut of a split history

Use full bottom-up splay splits as in [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
and the [full target rows](links.md). Each row lists the first
deletions in the hanging blocks of the initial straight-run pairs,
in increasing key order. Write t(x) for deletion time. For a distinct
adjacency a < b write s(a,b) for the first row containing it.
Give this edge the half-open lifetime

    [s(a,b), min(t(a), t(b))).

Use two copies of each key. Join the left copy of a to the right
copy of b. The copies distinguish roles even when one key occurs
in both roles in one row.

**Theorem.** At every time the live graph is a forest, including
edges of both types in the [deletion-tree partition](graph.md).
This counts all edges still live even if the two keys have already
been separated into different components.

## A change of neighbor

Suppose (a,b) occurred and a later row contains (a,c), c different
from b, while b is still a future deletion. Then c > b and one of
the new blocks for a and c contains the entire old block for b.

Indeed the old blocks are untouched until their targets are deleted.
The new a-block contains the old a-block by strict growth. Let p be
the old separating key and q the new one. Then q >= p. If q = p,
the new right block and old right block both start at p+1. The
new root was visited outside the old subtree, so nesting gives
containment of the old block in the new. Its first deletion changes
only by extending to the right. If q > p, it cannot lie in the old
right block since q was visited. Thus the new a-block includes
the old right block and c > b again. Reflection gives the other case.

Consequently b cannot be a target again before the deletion of
the containing block's target. Any earlier new block targeting b
would have to contain that still untouched subtree, whose first
deletion precedes b.

## Two later edges

Take any subset of the distinct edges. Suppose (a,b) has later
edges (a,c) and (d,b) in that subset, ordered by first appearance.
Their first times i and j cannot coincide. In a common row the
change lemma would give d < a < b < c, contradicting adjacency.
If i < j then b is still a future deletion at i, and

    c > b,     i < min(t(a),t(c)) <= j.

This follows from the containing block at i. Exchange sides for
j < i. Equality is possible because a split can delete the blocking
target and create the next row in the same operation. On the
36-key right chain in the checker the first two rows contain
(22,24) and (22,26), respectively. Deleting 26 in row five
produces (17,24).

In any proposed live cycle choose an edge of earliest first time.
Its cycle neighbors both appeared strictly later since a row is
a matching on the copies. The earlier of these neighbors expired
by the time the other appeared. This proves the theorem.

## A residual count over time

For any edge subset H, count in B(H) the edges with a later edge
at each copy in H. Each remaining edge is last at some copy, so

    B(H) <= |H| <= B(H) + 2n.

For example take H to be the [F_k edges](graph.md), comparable
edges whose descendant has subtree size greater than k and at
least k strict ancestors strictly between the endpoints in key
order. With C individual rotations this yields

    2 B(H) <= C <= (61+32k)n + 8 B(H).

For every counted edge the two next edges at its copies have
disjoint lifetimes. More generally a family stabbed by h time
points has at most h(2n-1) edges for n >= 1, by applying the forest
bound at each point. No uniform bound on the number of such
points or linear bound on B(H) is proved. A forest at each cut
alone cannot bound the total number of insertions by O(n).

Run `python check_live.py` with the preceding checkers. Besides
the equality example, 26,133 seeded histories give 88,835 distinct
edges summed per history and 31 edges with both later neighbors
in the full graph. The program checks the oldest-edge removal
condition at each cut and the time inequality for the first
change on each side. No formalization or priority claim is made.
