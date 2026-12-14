# Exact one-sided multiplicity of an asymmetric trigger

For [Lucas's split problem as stated by Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf),
use full bottom-up deletions without joins and the asymmetric
records A from [First visits across widths](sharing.md). A record
hangs a subtree at g. Its trigger y is the first key deleted in
that subtree. We count records triggered at a single deletion y
with g > y. We allow either direction of the source search.

**Theorem.** Over all initial trees, orders and choices of y on n
keys, the maximum count on this side is

    max(0, floor((n-6)/3)).

The same maximum holds for g < y. More generally if the distance
thresholds at all widths are at least D and the threshold at width
one equals D, for an integer D >= 2, replace 6 by 2D+2. The default
has D = 2. The extremizers even use only three rotations per source
during the accumulation of the records.

## Upper bound

In a record let g be the upper partner, p its lower partner and u
the row node immediately preceding g. Put lo=min(u,p), hi=max(u,p).
The entire open interval (lo,hi) hangs at g. Write [L,R] for its
containing output immediately after the source split. The aligned
cell [a,b] containing g has width s equal to the largest power of
two at most min(g-lo,hi-g). In particular

    L <= lo < a <= g <= b < hi <= R.

For g > y in A the trigger is left of the cell, and

    a-y > D_s,        2(a-y) <= a-L,

where D_s denotes the threshold indexed here by width.

Suppose k >= 1 records have this same trigger and side. Their
sources are distinct since hanging blocks within a row are
disjoint. Read them in source order. Until y is deleted each old
block is [untouched](returns.md), and every later source in the
list precedes that deletion. The later visited upper key is outside
the old block, hence at least the old hi. Thus the upper keys
strictly increase. Their first distance from y is at least D+1.
For the last record we have g-y >= D+k.

Now L <= 2y-a, R >= g+s and a >= g-s+1. Consequently

    R-L+1 >= g+s-2y+a+1 >= 2(g-y)+2.

At least k keys have already been deleted by this output, giving
n >= k+2(D+k)+2. For the other side use the same inequalities
in reversed coordinates with the reflected cell. This argument
only needs a cell of width s containing g, so no symmetry of the
alignment convention is needed.

## Attainment

Fix k >= 1 and n = 3k+2D+2. Use keys 0 through n-1. In tree
notation (left,right), with 0 denoting an empty tree in the next
display only, define

    T_0 = 0,      T_i = (0,(T_(i-1),0)).

Set y=k+D and g_1=y+D+1. The root key is 0. Its right child is
g_1, whose left subtree is any tree on keys 1 through g_1-1 and
whose right subtree is T_k, labeled in inorder. Delete the maximum
k times, then delete y and finish in any order.

At step i, starting at one, the maximum search is the rightward
path through 0, g_i, p_i=g_i+1 and the maximum. Indeed the right
subtree of g_i is T_(k-i+1). The lower double step and top single
step leave 0 with right child p_i after root deletion. Its left
subtree is rooted at g_i and its right subtree is T_(k-i).
This gives the induction with g_(i+1)=p_i.

The block (0,p_i) is untouched by the remaining maximum deletions,
so its trigger is y. Its cell has width one and L=0. We obtain

    g_i-y = D+i > D,       2(D+i) <= g_i  exactly when i <= k.

All k records qualify. For one or two extra keys add successive
new maximum roots with the old tree as left child and delete these
roots first. Reflection gives the opposite side at width one.

## Interpretation and checks

One trigger can collect linearly many A records even with a fixed
raised threshold. This rules out charging a constant per trigger.
It does not contradict a linear aggregate bound. In this example
each of the k records has its own short source search. Counting
simultaneous large loads across different sources and triggers
remains unresolved, as does the sparse class S.

Run `python check_trigger.py` with the earlier checkers. It reads
targets from actual output blocks and tests all 100,451 histories
through six keys, default extremizers for n=9 through 240, and
96 raised-threshold cases. The small exhaustive range only checks
the zero regime. These are finite checks without machine formalization
or a claim of priority.
