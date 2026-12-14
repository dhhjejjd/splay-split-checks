# Charging turns across a sequence of splay splits

We count individual rotations in standard bottom-up splaying, followed
by deleting the root and retaining the two trees separately. See
[Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
for Lucas's split conjecture. The [size obstruction](sizes.md) leaves
room for dependence on the incoming direction. We use it here to
charge some rotations to changes that telescope across splits.

## Statement

Fix an integer b>=1 throughout a history. Keep a node if its current
subtree has at least b keys. Kept nodes form a rooted prefix of each
component, possibly empty. On the resulting forest define

* A as the number of nodes with a kept child,
* U as the number of nonroot nodes with exactly one kept child
  where the incoming edge and edge to this child turn in opposite
  directions (one left, one right).

For each search, pair its strict ancestors from the bottom, leaving
at most one unpaired ancestor at the top. For a pair (g,p), g is
above p. These are the two ancestors in a double rotation. Side
subtrees are the original children off the search path. A side is
large if its size is at least b. Use the forest before the split
for all classifications.

Count the pairs with p kept, over all searches, as H. Among these,
count the following exceptions as D.

1. In a zig-zig (equal path directions), at least one side is large.
2. In a zig-zag (different directions), the side of p is large.

Let P count just zig-zigs with a large side at p, a subset of D.
For m splits with rotation cost C and initial counts A0,U0 we have

    H <= A0 + U0 + 6m + D + 2P,
    C <= 2H + bm.

In particular, for any fixed b, a linear bound on D is equivalent
to a linear total cost over full deletions. Indeed A0+U0 <= 2n,
P<=D, and conversely 2D<=C. More quantitatively,

    C <= 4n + (b+12)m + 2D + 4P.

A sufficient condition is D+2P <= (1-epsilon)H + O(n) for fixed
epsilon>0. The inequality does not establish such a condition.
At b=1, for instance, every zig-zag with a unary lower ancestor
is paid for except for a possible charge to the specified zig-zigs.

## Proof

For one split write G and Z for the counted nonexceptional zig-zigs
and zig-zags respectively. Use p0 for this split's contribution to P.
We show

    change in A + G <= 1,
    change in U + Z <= 5 + 2p0.

Here are the structural facts behind these charges. Write d for the
direction from g to p and e for the next direction toward the key.
A zig-zag puts g and p on opposite output spines. Each keeps its
original side subtree on its original side. In a zig-zig, p joins
one output spine and g hangs from p on side opposite d. The children
of g are its old side subtree on side opposite d and the old side
subtree of p on side d. These descriptions follow from the two
single rotations in each step. Later steps add ancestors above the
current output pieces. A final single rotation puts its ancestor
on one spine. The spines run right in the smaller-key output and
left in the larger-key output, ending at the original left and right
subtrees of the accessed key respectively. Each spine node's old
side subtree, when retained directly, faces away from the spine.

**Counting A.** Off-path nodes retain their descendants. Each G
loses g from A because it had a kept child p and now both children
are small. Only the boundary of the kept prefix can create a new
member of A. To see the exact count, all strict ancestors above the
last kept path node already contributed. Pairs wholly below it lie
inside an old subtree of size less than b, and their final subtrees
remain inside that subtree. The pair containing the last kept path
node has at most one gain. If the lower node was last kept, the
upper node already contributed. If the upper node was last kept
and did not contribute, both its children were small, so it still
has no kept child after the step (also in a zig-zag, where its new
continuation comes from inside the small path child). Only the
lower node could gain. An unpaired node gives at most one gain.
If the accessed key itself is kept, every strict ancestor already
contributed. These cases give the first inequality.

**Counting U.** Each Z contributes a distinct old turn at p when
its path child is kept. At most one Z fails this test, where the
path exits the kept prefix. Ignore every other old path contribution.
New turns on the output spines can occur only at the last kept
spine node of each output, since a kept continuation in the same
direction prevents a unary turn. This costs at most two.

At a hanging g a turn requires its child on side d to be kept.
This requires a large old side of p, so costs at most p0. Among
off-path nodes, only the roots of moved subtrees can change their
incoming direction. The side of p flips in a zig-zig, costing at
most another p0 because a small side cannot contribute. Other
ancestor side subtrees keep their direction. The accessed node's
two original children cost at most two more turns. Summing gives
one boundary exception, two spine ends, two final subtrees and
twice p0, as claimed.

Add and telescope using nonnegativity of both counts. Since G+Z
summed over the history equals H-D, this proves the first bound.
For the second, a pair with p not kept uses a lower ancestor in
a suffix of at most b-1 small nodes including the accessed key.
In bottom-up order the possible such lower ancestors are at odd
distances from the key, hence there are at most floor((b-1)/2).
Together with a possible single rotation this costs at most b
extra rotations per split.

## Checks and scope

Run `python check_turns.py` beside [check_sizes.py](check_sizes.py)
with assertions enabled. It checks the two one-step inequalities on
all 571722 choices of shape, key and b from 1 through n+1 for
1<=n<=9, and checks the total bounds on 200 seeded histories.
These are finite tests without proof assistant formalization.
The main remaining issue is repeated encounters with large sides.
Neither a bound on those encounters nor a solution of the conjecture
is claimed.
