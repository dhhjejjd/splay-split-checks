# Optimizing changing cuts for a given split history

For [Lucas's split problem, Pettie p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
use the [union potential](union.md) for full bottom-up deletions.
Minimize the unweighted score A+R+U. Here A charges newly marked
nodes when changing the gap selection, starting empty, with weight
one on the exterior and two inside. R counts changes of region along
initial straight runs. U counts unmarked starting nodes of edges on
those runs. Write D for the minimum and F for the minimum with a
single fixed selection. The rotation count C satisfies

    C <= 29n + 8D,      D <= F <= C.

The last inequality uses the empty selection. We give an offline
optimizer and histories on 4q keys with D = 2q and F = 3q.
This additive separation does not rule out a linear bound for F.

## Dynamic optimum

Changes can be deferred until a component is used. Between two
operations on it the tree, weights and gap routes there stay fixed.
Changing directly from the inherited selection to the final one
charges at most the sum of intermediate costs. Different components
have disjoint gap slots, and changes there do not affect the local
run. Thus one choice per split in its own component suffices.

For a component of size m let M(S) be the node mask marked by its
selected gaps S. For each candidate S sum the local R+U and the two
optimal output costs with the restrictions of S inherited at the
outputs. Call this sum b(S). Empty components cost zero. Group by
the current mark mask B, setting

    f(B) = min { b(S) : M(S) = B },

with infinity for impossible masks. For an inherited gap set T the
answer is the minimum of f(B) + weight(B minus M(T)) over B.
This follows by induction since changing selection does not alter
the actual splay or the order of future splits.

Compute all answers together by processing each node bit once. If
the two table entries with bit zero and one are a and b and the
node weight is w, replace them simultaneously by

    min(a,b+w),   min(a,b).

For inherited bit zero a new one costs w. For inherited bit one
either choice is free. After each pass the processed bits index
inherited status and the remaining bits index proposed status.
This takes O(m 2^m) table operations per component including
enumeration of the gap masks with unit-cost mask operations.
Over the full recursion the sum is O(n 2^n), since the descending
list of component sizes has its j-th entry at most n-j+1.
Indeed split order itself satisfies that bound, so the first j-1
positions contain all sizes exceeding n-j+1. Bit arithmetic can
add polynomial factors. This is exponential in the largest tree.

## Polynomial fixed-selection baseline

Index the gaps by 0 through n, with gap i just before key i and
gap n after the last key. The initial weight of each node is a
positive cost for hitting its subtree gap interval. For each edge
of an initial run add a unit cost for hitting the gaps between
its endpoints and a unit penalty for missing the starting node's
current subtree gap interval. These terms give exactly A, R and U.
Rewrite each miss as one minus a hit. This leaves a constant and
signed interval weights.

Order the selected gaps between sentinels -1 and n+1. On a step
from i to j charge the weights of intervals containing j but not i.
An interval hit at j was hit earlier exactly when it contains the
immediately preceding selection i, by contiguity. Thus every hit
is paid once, even for negative weights. A shortest path in this
increasing acyclic graph minimizes the score. The direct implementation
scans O(n^2) intervals on each of O(n^2) arcs.

## An exact separation

Start with an increasing right chain 0,1,2,3. Delete 0,3,1,2.
The first split costs no run edges. The next two runs are (1,2,3)
and (2,1). With a fixed choice, covering either starting node
of the first nonempty run initially costs its own unit plus the
shared unit at 0. Each uncovered one costs a unit in U. If neither
is covered, no gap in the three-key component was selected and
all three run edges are uncovered. Thus F >= 3, attained by doing
nothing. Dynamically each of the two starting nodes still costs
at least one in activation or missed coverage, since deleting 0
leaves the right subtree unchanged. After deleting 0 select only
the gap just before 1. It covers 1 and misses 2 on (1,2,3).
After deleting 3 it covers the new root 2 on (2,1) for free.
There are no region changes. Hence D = 2.

For q consecutive four-key chunks, attach the root of the next
lower chain as the left child of the current minimum. Process
chunks from highest to lowest, translating the same local order.
Each chunk minimum is deleted at its component root, separating
the lower chunks untouched. For the dynamic lower bound, the two
starting nodes in each chunk are either paid for or missed, since
all preceding operations leave their own subtree gap intervals
unchanged. The fixed lower bound also charges the distinct chunk
minimum whenever either starting node is covered. Selecting no
gaps attains 3q, and applying the delayed choice separately attains
2q. The actual rotation count is 3q.

## Reproduction

Run `python check_policy.py` with the preceding checkers. The test
enumerates all 371 nonempty shape/order histories through four keys
and finds no strict separation below four. It also tests q = 1,...,4.
For tree t and deletion order o, `solve(t,o)` returns the dynamic
value and a dictionary indexed by original split key. Bit i of its
mask selects gap i in that split's locally renumbered component.
`fixed(t,o)` returns the fixed optimum.

The optimizer assumes the full history is given. No uniform linear
upper bound on its score, machine formalization or priority claim
is offered here.
