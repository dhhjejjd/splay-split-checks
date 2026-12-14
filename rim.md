# Reducing splay splits to the initial straight run

Count individual rotations in standard bottom-up splay splits. Delete
the root after each splay and leave the two components separate. See
[Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
for Lucas's split conjecture. We give a history-wise reduction to the
part of each search before its first turn. It uses no bound for deque
operations and does not assume the searches end at extreme keys.

Call a node exterior if it lies on the all-left or all-right path
from its component root, including the root. All other nodes are
interior. Write J for the number of interior nodes in the forest.

For m splits let C count rotations and L sum the lengths in edges of
the initial straight runs. A root access contributes zero. Pair strict
ancestors from the bottom as for double rotations. Let E count pairs
whose two search edges lie in the initial run. Thus 2E <= L <= C.

**Theorem.** With J0 the initial number of interior nodes,

    C <= 2 J0 + 4 E + 3m <= 2 J0 + 2 L + 3m.                 (1)

For fixed integer b>=1, count only the following pairs among E as D_b.
The lower ancestor p must have subtree size at least b, and at least
one of the two ancestors must have an off-search child subtree with
at least b keys. Use all sizes before the split. If A0 counts initial
nodes having a child subtree of size at least b, then

    C <= 2 J0 + 4 A0 + 4 D_b + (7 + 4 floor((b-1)/2)) m.    (2)

In particular for full deletions a uniform linear bound on L, or on
D_b for any one fixed b, is equivalent to the conjecture. These
pairs form a subset of the [large-side exceptions](turns.md).
All zig-zags and all same-direction pairs after the first turn
have disappeared from the residual count. D_b still depends on the
actual trees produced by unrestricted splits.

## Exterior accounting

Fix one search. An unvisited exterior node stays exterior. For example,
a right-spine node off the search path belongs to a hanging subtree
on the right. Its ancestors within that subtree are smaller than it.
Any new ancestors outside the subtree are search-path nodes smaller
than it, since the search went left where it diverged from the right
spine (or stopped there). Thus its remaining ancestors are all
smaller. The left case is symmetric.

In a pair (g,p) with upper ancestor g, p always ends exterior. In
a zig-zag both nodes end exterior. To see this, at each bottom-up
step look at the right spine of the accessed key's left subtree
and the left spine of its right subtree. A zig-zag prepends one
ancestor to each spine. A zig-zig prepends p to one spine and hangs
g off p on the opposite side. A final single step prepends one node.
Earlier spine nodes stay on these spines, which are exterior paths
after the root is deleted.

Let I count pairs starting at an interior g in this search. Both
ancestors were interior and at least p leaves the interior, giving
a decrease of at least one per pair. Pairs counted in E can add
at most one interior node each. All remaining pairs straddle the
first turn, so there is at most one. Indeed the two edge positions
of such a pair include the first edge after the initial run, and
the pairs use disjoint edge positions. If p was exterior this must
be a zig-zag, and if p was interior its departure pays for g.
Thus the boundary pair never increases J. The unpaired root and
the deleted key cannot increase J either.

Writing e for the local E count and c for the cost gives

    change in J <= e - I,      c <= 2(I+e+1)+1.

Sum c + 2 change in J <= 4e+3 across splits to obtain (1).

## Filtering the initial run

Use A from [the turn count](turns.md). Every zig-zig with p of size
at least b and both side sizes below b loses g from A. After the
rotations its two children are precisely those side trees. At most
one node newly joins A in a split, as proved there by inspecting
the last search node of size at least b. Hence at most A0+m pairs
of E are discarded for having two small sides and a large p.
The lower ancestors of size below b are at odd distances from the
accessed key in a suffix of at most b-1 small nodes. At most
floor((b-1)/2) pairs per split are discarded for this reason.
Substitute in (1) to obtain (2).

A straight path illustrates why a separate payment is useful. On
a nine-key right chain, accessing the maximum takes eight rotations
with no nonempty side tree. Counting only interior nonleaves detects
no change, since all newly interior nodes are leaves.

## Checks and limitations

Run `python check_rim.py` alongside check_sizes.py and check_turns.py.
It checks exterior membership by key, the pair inequalities and the
threshold bound for all 59279 splits up to nine keys (b from 1 to
one more than the tree size), plus 120 seeded full histories.
These tests do not formally verify the proof. The reduction leaves
open how often an exterior path can be replenished and charged again.
It gives no direct simulation of unrestricted splits by endpoint
deletions and makes no priority claim.
