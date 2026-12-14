# An external guard removes the extra inverse-Ackermann factor

For full bottom-up splay splits the proposed upper bound here is

    C = O(n 2^alpha(n)).

This removes the factor 1+alpha(n) in [the two-coefficient
argument](fringe.md). The linear bound in [Lucas's split problem
as stated by Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
remains open here. This note makes no priority claim and has no
external peer review or proof-assistant formalization.

## Setup and the new condition

Start with any binary search tree on ranks 0 through n-1. Splay
each requested key to its component root, remove it and keep the
two outputs separate, in any full deletion order. In each search
list the starting keys of edges in its initial straight run. Pair
strict ancestors from the bottom of the full search. The higher
key in tree position of a pair wholly in the list is called upper.
With T total list entries, E upper occurrences and C rotations,

    T <= 2E+2n,       C <= 5n+4E

by [exterior accounting](rim.md). Use one nearer side of the
list's post-split output at a time, breaking ties to the left.
Reflect right-side coordinates by g -> n-1-g. In these coordinates
the output is [L,R] and d(g)=g-L <= R-g. Fix the orientation in a
call. It suffices to take at most one contiguous fragment per row.

Use the same dyadic widths B and reaches as in [fringe](fringe.md):

    f(B) = 2^floor((log2 B)/16),
    H_0(B) = 4 B 2^floor((log2 B)/8),
    H_{a+1}(B) = H_a iterated 8 f(B) times at B.

All entries of the r fragments satisfy B <= d(g) < U for a common
integer U <= 2H_a(B). Count separately per fragment the aligned
B-cells containing an upper of the fragment. Use three conditions.

* Ordinary imposes no additional requirement.
* Slack requires R-L >= 2U-B/2 throughout the family.
* With an external guard, there is a common integer V >= U, and
  in each row a key w of the initial list strictly to the right
  of the fragment, with

      U-B/4 <= w-L < V,         R-L >= 2V-B/2.

The last condition implies slack. The guard can be outside the
recursive fragment. This is essential when it comes from a later
band of the parent row.

## Contact bound

Put Z(B) = sqrt(n T / sqrt(B)). Here T is the **global** total
at every call. For an absolute K the contact count is at most

    c_a r + K^(a+1) Z(B),                                   (1)

where the external, slack and ordinary coefficients e, s, o start
at 2 and satisfy

    e_{a+1} = e_a + 3,
    s_{a+1} = s_a + e_a + 2,
    o_{a+1} = 2 o_a + 2(s_a+1).

We use the [guard counting rule](bands.md). For a fixed rank
interval strictly between two row guards, if the next participating
output contains both old guards, only old lower partners can occur
inside that interval at the next visit. This follows from the
[protected subtrees](scales.md) between the guards. A count h of
list entries falls to at most ceil(h/2). A singleton upper ends
the group. For p such groups with an upper in the interval at each
occurrence and first counts summing to at most T, there are at most
3 sqrt(p T) occurrences. For rank zero, the neighboring hit-cell
triples of [fringe](fringe.md) give (1) with coefficient 2 for
every type. The earlier proof applies since fragment mass is at
most T.

## The external guard step

At rank a+1 use W_0=B, W_{i+1}=H_a(W_i), J=8 f(B). Put
t=max(1,B/8) and round the anchor down to p=t floor(L/t).
Use the internal thresholds 2W_i for i>=1 and 2W_i<U, assigning
g by g-p, with equality entering the higher band. Write U_i
for the next threshold or the final cap U. Each occupied band
has W_i <= d(g) < U_i <= 2H_a(W_i). Keep only bands containing
an upper. There are at most J of them.

For externally guarded parents first trim entries with d(g)>=U-B.
They occupy at most two B-cells per fragment. Consider just the
first two occupied bands i<j of each remaining fragment with at
least two. Group by p,i,j. Use a row key in band i as left guard
and w as right guard. The fixed interval is

    [p+2W_j, p+U-floor(B/4)-1].

It contains an upper from j. Indeed the upper endpoint dominates
p+(t-1)+U-B-1 by the trim. The interval lies strictly to the left
of w since w-L >= U-B/4. The old left guard is at least p+B,
above every next L in this bin. The old w is at most p+t-1+V-1,
below the next R, which is at least p+2V-B/2.

The interval can extend beyond the fragment. We still have first
mass at most T because there is just one such pair per row in this
call. With O((n/B)J^2) groups, the number of rows with a pair is
O(J sqrt(n T/B)). Each can contribute at most J children, so
the total number of children is at most

    r + O(J^2 sqrt(n T/B)) <= r + O(Z(B)).

Here J^2 = O(B^(1/8)). Every child inherits the **same w and V**:
its cap is no larger and its width is no smaller. The guard stays
to its right even after trimming. This is the reason the coefficient
of e_a is one.

## How guards are created

Use the [rounded-anchor triples and fours](fringe.md) on untrimmed
slack and ordinary parents. For clarity, take disjoint consecutive
triples i<j<k of occupied bands in a slack parent and fours
i<j<k<l in an ordinary parent. The middle interval
[p+2W_j,p+2W_k-1] has guards from i and k. The next fourth band
retains the old third guard for a four, while the output slack
retains it for a triple. The old first guard is above every next
L in the bin. The intervals are disjoint in a given row. There
are O((n/B)J^4) groups, hence O(Z(B)) complete tuples.

* In a slack parent keep the last occupied band slack. Give every
  preceding child an external guard from the last occupied band
  and V=U. Its distance is at least U_i-(t-1) >= U_i-W_i/4
  and less than U. The parent supplies the required output length.
  There are at most r slack and r+O(Z(B)) external children.
* In an ordinary parent keep the last occupied band ordinary and
  label the others slack. A later occupied hit at distance at least
  U_i-(t-1) has at least that margin on both sides. Hence
  R-L >= 2U_i-W_i/2. There are at most r ordinary and
  2r+O(Z(B)) slack children.

## Refinement and summation

Apply rank a to children by band and type. There is at most one
child of a given band per row. External children have a common V
within the call, inherited or newly chosen as the parent cap.

Use the original [shared far guard refinement](fringe.md). For Q
hit W_i-cells in an ordinary child, set aside at most 2Q fine
hits. For either slack type set aside at most Q+1, the first
fine hit per coarse cell and the last fine hit of the whole child.
In particular this refinement uses the child's own final hit,
so it does not require w to occupy a different fine cell.
The remaining hits cost O(Z(B)) in total by the fine-cell groups
of that proof. In detail the nearest left guard is in the same
coarse cell, and the right guard for a slack type can be in another
coarse cell. Group also by the t-cell of the certifying upper.
The old right guard is at distance at most U_i-W_i-1 and the
next right margin is at least U_i-W_i/2+1. The displacement is
at most t-1. There are O(J n/B) groups and the first fine-cell
intervals are disjoint within each row.

Thus the trim and refinement add at most 2r+r to the main term
in the external case. Slack children cost s_a+1 and externally
guarded children e_a+1 per child. Ordinary children cost 2o_a.
This gives all three recurrences. For the error terms, even with
global T, the sum of Z(W_i) over bands and types is O(Z(B))
because W_i at least doubles. The O(Z(B)) extra children per
call have coefficients O((a+1)^2), as follows directly from
the first two recurrences. Taking K sufficiently large closes (1).

## Inversion and total cost

The recurrences give

    e_a = 2+3a,       s_a = 2+4a+3a(a-1)/2,
    o_a/2^a = 2 + sum_{j<a} (s_j+1)/2^j <= 22.

The 22 bounds only this coefficient, not the rotation constant.
Use A_0(x)=2x, A_{j+1}(x) equal to x iterations of A_j at x,
and a=alpha(n)=min{j:A_j(2)>=n}. Choose the least dyadic B
at least max(2^128,K^(4a+4)). As in [fringe](fringe.md),
f(H_a(B))>=A_a(f(B)) by induction from f(H_0(B))>=2f(B).
Thus H_a(B)>=n. When B<n apply (1) with U=n, separately to
both nearer sides restricted to d>=B. The high contact count
is O(n 2^a + sqrt(n T)).

Within a hit cell only two extreme uppers need paying per hit.
Each other upper has both immediate row neighbors in the cell.
Its hanging subtree stays [frozen](returns.md) until a deletion
there. At any later upper occurrence its nearer margin is below
B since that deletion separates it from one end. Thus these
internal uppers cost at most n in the high range. For d<B do
the same at each dyadic distance range [D,2D), with D-cells.
There are at most two such cells per row per side, plus at most
two distance-zero entries per row. The low cost is O(n(1+log B))
= O(n(a+1)) including when B>=n.

This gives E <= O(n 2^a) + O(sqrt(n T)). Using T<=2E+2n and
absorbing the square root proves C=O(n 2^alpha(n)). The ordinary
last child still incurs a factor two per rank. No uniform linear
bound follows.

## Checks

Run python check_boundary.py with assertions enabled. It uses
the reduced reaches permitted for the contact induction in
[fringe](fringe.md), tests external guard inheritance, end trims,
pair contraction and refinement on actual split histories, and
includes a 513-key repeat case. These tests do not verify the
asymptotic conclusion by enumeration.
