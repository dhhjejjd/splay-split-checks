# Repeated exits and delayed visits on the exterior paths

Use the [initial-run notation](rim.md) for bottom-up splay splits.
A split removes the splayed root and keeps both trees for further
splits. See [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
for Lucas's conjecture and the endpoint special case.

A node is exterior on the all-left or all-right path from its root.
Pair strict search ancestors from the bottom. Charge the upper node
g of a pair (g,p) if both search edges belong to the initial straight
run. With threshold b>=1 additionally require the original subtree at
p to have size at least b and at least one of the two off-path child
subtrees to have size at least b. These are exactly the events D_b.
For convenience b=0 counts all initial-run pairs E. A charge is a
**strict exit** if g is interior immediately after the split.

## Exact maximum for a single key

For n>=1 and integer b>=0 the largest number of strict exits of
one key, over all n-key starting trees and deletion orders, is

    max(0, floor((n-b-2)/2)).

**Upper bound.** A strict exit cannot start at the root. If g
is the root, the outermost zig-zig leaves p at an output root
and g as its child, still exterior. Thus a strict exit needs a
strict ancestor of g, the two nodes g,p and the accessed key,
plus b off-path keys. At least b+4 keys remain immediately before
the last such event. Between successive strict exits of g at least
one other split is necessary, since g must start the next one
exterior. With r positive exits at least 2(r-1) deletions precede
the last one. This proves the bound.

**Construction.** Write (L,R) for a node with those two children,
use 0 for an empty tree and e for a leaf. Assign keys in inorder.
For positive r equal to the proposed bound, start with any tree
B of n-2-2r keys (b or b+1). Set

    V_0 = B,   V_i = (V_(i-1),e),   T_i = (0,(0,V_i)).

In T_r mark the second smallest key g. From T_i for i>0 delete
the maximum twice. The first search has three right edges through
the root, g, the root p of V_i, and the maximum. The two lower
rotations and final single rotation, followed by removal, leave
the original root with right child p. The left child of p is g
with right subtree V_(i-1), and p has no right child. So g is
interior, and the old side at p had at least b keys. The new
maximum p is one edge from the root. Splaying and deleting it
restores T_(i-1) with the same marked g exterior. Repeat, then
finish by deleting maxima. The repeated phase costs exactly four
rotations per two deletions. Thus even endpoint deletions rule out
a constant per-key exit bound, without contradicting linear total cost.

## Short delays have linear aggregate cost

For a full deletion order, form its recursion tree. The first split
is the root and its two output histories give the two child trees,
ignoring any interleaving. The distance between a split and a later
split in its descendant component is their edge distance in this tree.

For each charged pair record the subtree rooted at g immediately
after the split. Call its key set B_g. For pairs charged at the
same split these sets are pairwise disjoint. The same-direction
double rotations hang each g off the output spine at p. Subsequent
steps in that splay extend the spine above the already formed
portion. In particular two such hanging subtrees never contain
one another.

Associate the charge to the first subsequent split whose deleted
key lies in B_g. Until then this entire subtree stays intact,
possibly reattached to a new parent. A search for a key outside
the subtree cannot enter it, so its internal structure is unchanged
by all rotations and root removal. Thus the associated split is
exactly the next search visiting g, including a search deleting g.
A return to the exterior alone need not visit g, as the construction
above illustrates.

For any fixed source split, distinct charges have distinct associated
splits by disjointness. Hence for each target split there are at most
k charges associated to it at distance at most k, one from each of its
first k ancestors. At most kn charges have such short delays.

## An equivalent residual problem

Fix b,k>=1. Count a charge in R only when all of the following hold.

* It is a strict exit and the same key already had a strict exit
  at threshold b.
* Its next visit has recursion-tree distance greater than k.
* It is not among the first k charges of its source split, ordered
  from the root along the initial run.

At most one initial-run pair per split can fail to be a strict exit.
Indeed every g hangs off the same output spine and only the child
of the output root can itself be exterior. First strict exits cost
at most n. Dropping short delays and the first k charges costs at
most kn each. Therefore

    R <= D_b <= R + (2k+2)n.

By the [initial-run inequality (2)](rim.md), total rotations C satisfy

    2R <= C <= (21 + 8k + 4 floor((b-1)/2))n + 4R.

Thus for any one fixed choice of b,k, linearity of R is equivalent
to Lucas's conjecture. This reduction gives no bound on the number
of long, repeated exits in long runs. The single-key construction
has next visits at distance two and is discarded for k>=2.

## Checks

Run `python check_returns.py` beside the other Python checkers.
The program optimizes separately for each marked key by considering
every first split and recursing on its surviving component. It
checks all 54 choices of 1<=n<=9 and 0<=b<=n. It also checks 3003
constructions through n=80. The assertions concern the single-key
formula. The delay argument is combinatorial. No proof assistant
formalization or priority claim is intended.
