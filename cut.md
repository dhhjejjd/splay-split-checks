# What a single key cut can pay for

Use standard bottom-up splay splits as in
[Lucas's problem, Pettie p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf).
Delete each splayed root and never join the outputs. Label n keys
0 through n-1 and place a gap at each half integer from -1/2 to
n-1/2. Route a gap z into the output on its side of each split,
including empty outputs. Ignore operations outside its current tree.

Let P be the unsuccessful search path to z, counting actual nodes.
At a split on x write Z for the number of visited keys on the
opposite side of z from x, and K for the number of nodes shared
by the searches for x and z, including x if present on P.
Write delta for the change in the length of P.

**Cut lemma.** At most one node joins P in a split, and

    Z + 2 delta <= 3,      K + 2 delta <= 4.                 (1)

Both are tight in one step. In the right chain 0,1,2,3 split at 3
with z = 1/2. The path changes from (0,1) to (0,2,1).

In particular if h splits take place while the gap's tree has keys
on both sides, all visits across this cut total at most
2 |P_initial| + 3h. Once the tree is one-sided it stays one-sided.
For an interval of keys, visits to the interval from searches outside
it are bounded by the sum for its two boundary cuts. A fixed number
of contiguous regions therefore incurs only linear cross-region
visits, even with arbitrary interleaving.

## Path change

Reflect to take x < z. Let y be the last common node. Either y = x
or x < y < z and the two searches diverge at y. Strictly before y
there are u keys below x and v keys above z. Thus Z = v and
K = u+v+1. Pair strict search ancestors from the bottom. Let w
count pairs of two above-z nodes, and let f be one if y is paired
with an above-z node and zero otherwise.

All u nodes go to the discarded side as seen from z. Each of the
w pairs is a left-left step. The upper node becomes the right child
of the lower node, so the gap search misses it. Subsequent steps
reattach the built output intact. Thus at least u+w old nodes leave.

Here are details of the entry bound. A subtree hanging off the
search path is reattached whole, and its inorder interval of gaps
is unchanged. Indeed the unvisited subtrees, including empty slots,
occupy the intervals between sorted visited keys with the two outer
intervals included. Only visited keys can newly join the gap path.
If y = x there are no visited keys below y. Otherwise the original
right subtree of y contains the gap slot. It suffices to track the
route to that slot during the bottom-up splay.

* If y is promoted over by x in a single step, or is the lower
  ancestor in a double step, all visited nodes below y other than
  x have keys below y. At this stage the route from x to the old
  right slot of y goes through y and possibly the upper ancestor,
  with no nodes from below y. For a left-left step the upper
  ancestor now has that slot on its left. For a right-left step
  the slot remains on the right of y.
* If y is the upper ancestor, let p be its lower partner. A
  left-right step leaves y on the right of x with its old right
  slot. A left-left step puts p on the right of x and y on the
  right of p. Only p can be new.

Higher steps attach the built subtrees without changing their
internal routes. The only possible entry requires y as upper
ancestor, so there are at most 1-f entries.

At most u above-z nodes are paired with below-x nodes, at most
one is unpaired, and f are paired with y. Consequently

    v <= 2w + u + 1 + f,      delta <= 1 - f - u - w.

Substitution gives (1).

## Summing over all gaps

For a full history let I and D be the sums of depths in the initial
tree and the deletion tree respectively, roots at depth zero.
The deletion tree roots each interval at its first split. For each
search x let V_x include the visited key x, let s_x(v) be the
pre-split subtree size of v, and put c_x = |V_x|-1, the rotation
count. Then

    sum_x sum_{v in V_x} |v-x| <= 2I + 3D + 10n,
    sum_x sum_{v in V_x} (s_x(v)+1) <= 2I + 4D + 12n.        (2)

Indeed each visit contributes to Z at exactly the separating gaps.
It contributes to K at the s_x(v)+1 gaps routed through v.
Initially the path lengths sum to I+2n since each node contributes
its subtree size plus one. Finally they vanish. A split in a tree
of size m acts on m+1 gaps. Summing m+1 gives D+2n by the same
subtree identity in the deletion tree. This proves (2). In particular
the second left side dominates the sum of (c_x+1)(c_x+4)/2 since
subtree sizes decrease strictly along a search.

This argument pays for crossings without shared expiry weights
([previous obstruction](weights.md)). It does not bound the sum of
all within-region costs by O(n). Repeating the cut estimate at many
scales can count the same potential repeatedly. Both depth sums
can be quadratic. The general split conjecture remains open here.

Run `python check_cut.py` beside `check_sizes.py`. It checks 571,722
triples of shape, split key and gap through nine keys, including the
outer gaps. It verifies the entry bound, both inequalities and the
rank-distance identity. These are finite checks without machine
formalization. No priority claim is made.
