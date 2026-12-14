# A limit of shared weights on expiry paths

Consider [Lucas's split problem](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
(Pettie, p. 2) with full bottom-up splay deletions and no joins.
The [expiry packing](expiry.md) bounds a weighted sum of paths by
counting potential descendant labels at each deletion-tree node.
Here is an exact obstruction to using that bound to pay one unit
per path. It concerns a proof method only.

## The certificate

Fix one direction and a subset of comparable adjacencies. At each
ancestor a order its descendant neighbors by first appearance. For
each neighbor b except the last, take the deletion-tree path from
the source of the next adjacency at a down to a, excluding a.
Label it b. Paths with the same label are disjoint.

Partition the paths into at most L classes, even splitting paths
of one ancestor among classes (each entire path goes to one class).
In each class use nonnegative node weights w with sum at least one
on every assigned path. Pay

    sum_x w(x) N(x),

where N(x) counts distinct labels in this class strictly below x
in the deletion tree. Indeed the assigned path count is at most
this cost by disjointness for each label. Sum costs over classes.
Only labels of assigned paths enter N.

For any fixed partition fractional weights cannot improve the
optimum. Write W(x) for cumulative weight from the root through x,
zero above the root. For a common uniform shift u in [0,1), replace
each W by floor(W+u) and take parent differences. These weights
are nonnegative integers. Every path constraint survives since its
sum is a difference of cumulative weights at least one apart.
Expected cost is unchanged, so some shift costs no more. Truncate
each weight to one if necessary.

## Exact construction

Fix r >= 2, q >= 1 and put h = r-1, m = 6 times 2^r - 3.
On n = qm keys there is a history and a choice of q groups of r
neighbors giving hq paths whose minimum cost for L >= 1 is

    h sum_{i=0}^{q-1} (1 + floor(i/L)).                     (1)

Make q consecutive chunks of m keys, each an increasing right chain.
Start at the minimum of the highest chunk. Attach the root of the
next lower chunk as its left child, and continue at successive
chunk minima. Always split the maximum. The lower chunks stay
intact as the left subtree of the current minimum until its deletion.
Indeed the search is all right, and rotations on that path preserve
this left subtree. The remaining chunks then take over unchanged.
There are at most q m(m-1) rotations, linear for fixed r.

Within each chunk at least three targets occur in all its first r
rows by the [surviving spine argument](gap.md). The untouched left
attachment does not change the right spine or the target p-1 at
each lower pair member p. Choose the middle a of three common
targets and its immediate left neighbors in these r rows. As in
[simultaneous expiry](expiry.md), strict block growth to the left
makes the r neighbors distinct. They are smaller keys deleted after
a. Retain exactly these r edges per chunk. Each of its h paths lies
within the chunk and contains the deletion parent of a. All labels
are distinct and smaller than every node on any of these h paths.
The deletion tree is a descending chain.

Consider one class and list its occupied chunks in deletion order.
If chunk j in this list has k_j paths, the class must spend at least
one unit of weight inside that chunk. At every node on its assigned
paths the capacity N includes all k_j labels and all labels from
later occupied chunks. Weight outside their union cannot cover them.
Putting one unit at the deletion parent of a achieves exactly this
suffix count. Hence the minimum cost in the class is

    sum_{j>=1} j k_j.

For each chunk take its smallest position j among classes using it.
At most L chunks can have any given smallest position. Each chunk
pays at least h times its smallest position across the classes.
Sorting those positions proves the lower bound in (1). Assigning
whole chunks cyclically to the L classes attains it.

## Scope

One common weight system costs hq(q+1)/2. For fixed r a linear
budget requires L of order q. Even allowing a fixed number K of
unpaid paths per ancestor leaves a quadratic single-class cost
when r = K+2, by retaining just one paid path per chunk.
The example does not rule out dropping a globally linear set of
paths, using a different capacity, or deriving an aggregate estimate
without unit coverage. In fact the selected paths themselves have
linear count. The general linear rotation bound remains open here.

Run `python check_weights.py` alongside the preceding checkers.
It rebuilds the paths from split histories and independently optimizes
node placement by branching on uncovered paths. The test covers 32
parameter triples and 17,058 assignments, including assignments that
divide a chunk among classes. No formal verification or priority
claim is intended.
