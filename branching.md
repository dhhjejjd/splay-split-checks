# When the ordinary refinement really doubles

For [Lucas's split problem](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf)
(Pettie, p. 2), use the full bottom-up deletion histories of
[the external-guard bound](boundary.md). The factor two there
charges both ends of a coarse cell at every ordinary refinement.
We replace its repeated use by a binomial sum depending on the
branching structure of the actual rows. A single legal search
can realize equality in the underlying combinatorial estimate.

## Result

Write a = alpha(n) in the convention of [boundary.md](boundary.md).
Let F(j,h) be the sum of binom(j,i) for 0 <= i <= min(j,h), and
put F(j,-1)=0. Use consecutive original ranks starting at zero.
For each source and each nearer side take any subset of its upper
occurrences. Use oriented coordinates, reflecting the right side
by z -> n-1-z. The set for one row and one side is denoted by A.

Take the binary trie of the ranks in A, equivalently the tree of
aligned dyadic cells, starting with a power of two covering all
ranks. Use Strahler order with empty order -1 and singleton order
zero. A unary node inherits its child's order. For two nonempty
children take the maximum of the orders, adding one if they agree.
Write h(A) for the root order. It measures the height of a largest
complete binary tree obtainable by taking a subtree and suppressing
unary chains. It can be much smaller than the number of branching
vertices on a longest path.

For any such selection, the proposed bound is

    sum_A |A| = O(n + sum_A F(a+3,h(A)+3)),                   (1)

where the right sum omits empty sets. In particular if after omitting
Z upper occurrences the remaining sets have orders at most h, the
total rotation count satisfies

    C = O(Z + n F(a+3,h+3)).

This follows from C <= 5n+4E for the full upper count E
by [exterior accounting](rim.md). For fixed h this is
O(Z + n (1+a)^(h+3)). Even for h growing with a, if h <= delta a
with a fixed 0 < delta < 1/2, the factor is at most
2^((H_2(delta)+o(1))a) as a grows, by the binomial entropy bound
with H_2(p) = -p log2 p - (1-p) log2(1-p).

## Two children with different budgets

Assign any occupied dyadic cell D the order h(D) of all selected
keys of that row and orientation inside D, including those outside
the current fragment. At ordinary recursion depth j, measured from
zero, give a hit of D weight F(j,h(D)). If two distinct finer cells
inside D are hit, both orders are at most h(D), and at least one
is at most h(D)-1. Indeed their least common dyadic ancestor has
the two cells in distinct halves. Two child orders both at least
h(D) would raise the order of that ancestor above h(D).

Consequently the sum of the two weights is at most

    F(j,h(D)) + F(j,h(D)-1) = F(j+1,h(D)).

A single child satisfies the same upper bound by monotonicity.
This works even when a refinement skips arbitrarily many dyadic
levels. For j=0 every hit costs one.

## Applying the weights

We spell out the interface to [boundary.md](boundary.md). Keep
all original searches and their lower partners. Restrict only
which upper keys certify a hit. All protection arguments still
apply: the fixed interval contains a true upper, the guards are
actual row keys, and the counts used to prove halving include
every original row entry. A missing selected key does not shorten
a search. The trim, tuple and refinement estimates of that note
therefore apply to these restricted hits. The full entry total T
is still used in Z(B)=sqrt(n T / sqrt(B)), unrelated to the
omission count Z above.

Run separately for each orientation and each order class
h=min(a,h(A)). At rank a start with width B, cap n and high
distances d>=B. Follow only ordinary children, starting at depth
zero. At depth j the remaining rank is b=a-j and the current
width is w. Each ordinary fragment gives at most one ordinary
child. A call with r fragments at b>0 also gives at most
2r+O(Z(w)) slack children. Child widths W_i start at w and at
least double. For fixed depth the total number of ordinary
fragments is at most the starting count r_0.

* For an ordinary child, two extreme fine hits per coarse cell
  are set aside. The weight inequality pays for both by a single
  coarse hit at depth j+1. Charge all other fine hits by the
  protected groups of the original proof, multiplying their cost
  by at most F(j,h).
* For a slack child use the unweighted bound at rank b-1 followed
  by its refinement with at most Q+1 set-aside hits for Q coarse
  hits. The coefficient s_(b-1) is O((b+1)^2). Multiplying by
  F(j,h) pays every fine hit, including the case in which a cell
  was also counted in another child.
* At rank zero the base triple argument leaves at most two hits
  per fragment plus its protected-group term. Use weight at most
  F(a,h).

For clarity, errors in this unrolling cost at most K_1^(a+1) Z(B)
for an absolute K_1. At a call of width w, summing Z(W_i) over
ordinary or slack child calls costs at most a fixed multiple of
Z(w), since W_i grows geometrically. Thus at depth j the sum of
Z(w) is at most c^j Z(B) for a constant c. Per call, the errors
from protective groups, extra slack children and their recursive
bounds are at most O(2^j ((b+1)^2+K^(b+1)) Z(w)) using the
constant K from the external-guard proof. Summing over depths
gives the claimed exponential error bound. Even the two orientations
and at most a+1 order classes can be absorbed by increasing K_1.

Apart from these errors the cost for an order class is at most
a constant times

    r_0 (F(a,h) + sum_{j=0}^{a-1} (a-j+1)^2 F(j,h)).

For j<a use (a-j+1)^2 <= 4 binom(a+1-j,2), then the identity

    sum_{j=0}^{a-1} binom(j,i) binom(a+1-j,2) = binom(a+2,i+3).

It counts subsets by the location j of their (i+1)-st element
in zero-based order. This gives O(r_0 F(a+3,h+3)).

Choose B the least dyadic at least max(2^128,K_1^(4a+4)).
As in the earlier inversion the reach covers n. The combined
error is at most sqrt(n T). To make it O(n) even for a tiny
selection, increase B further by a dyadic factor 2^(2a).
Indeed the earlier bound gives T=O(n 2^a), and Z(B) falls by
2^(a/2). The logarithm of B remains O(1+a).

Each occupied high cell accounts for at most two extreme selected
uppers. Every other selected upper has its two immediate original
row neighbors in the same cell and can occur internally only once
at this width by [freezing](returns.md).

For (1) the lower ranges must also work for sparse selections.
Start at D=2^a. Until reaching B, use successive distance ranges
[D,2H_0(D)), truncated at B, replacing D by 2H_0(D) each time.
There are an absolute constant number since log2 B=O(1+a)
and the log width grows by at least a factor 9/8 for a>=1,
with the case a=0 bounded as well. At each step apply the base
triple count in D-cells. There are O(n/D^(3/4)) triples and
each group lasts at most 1+log2 D rows by halving inside its
D-key middle cell. The extreme hits and the internal uppers
paid by freezing cost O(n) per step. Skip empty ranges. These
arguments also work when B>=n, with no high recursion needed.

Finally d<2^a meets at most two aligned cells of width 2^a per
row and side. Each has at most F(a,h(A)) selected unit leaves
by the binary weight inequality. This completes (1).

## Sharpness within one ordinary chain

For an arbitrary recursion rank a>=1 and dyadic D_0>=4, set

    D_(j+1) = H_(a-j-1)(D_j) for 0 <= j < a,      W = D_a.

Fix 0 <= h <= a. Choose the upper keys

    g = 3W + sum_{j in I} D_j,     I a subset of {0,...,a-1}, |I|<=h.

Start an increasing right spine with each g followed by g+1
in sorted order, then the maximum 8W+1. Fill all omitted smaller
ranks as left subtrees at their next spine key. Delete the maximum
first, then finish in any order. There is an even number of strict
ancestors and the actual upper list is exactly the indicated set.
All g lie in [3W,4W) and are on the left nearer side of [0,8W].

At step j the rounded anchor is zero. The occupied band is always
index one, with lower threshold 2D_(j+1). To check the upper
threshold, write V_j=H_(a-j)(D_j). Then V_a>=4W and V_j>=V_(j+1)
because the first two iterations reach D_(j+1) and V_(j+1).
Thus the next threshold 2V_(j+1) is at least 8W, as is the
inherited cap, starting from 8W+2. The rank-a reach covers that
initial cap by the extra iterations in V_0. Every step can use
the ordinary last-child rule.

The powers D_j occupy distinct binary positions. Each coarse
cell has at most two hit children at the next finer width and
all hits end in one W-cell. The order is exactly h: the first
h free bits give a full binary subtree and each split spends
one unit of the remaining allowance on the branch setting its
bit to one. Thus all F(a,h) fine hits survive the extreme-cell
count, including 2^a when h=a. This example concerns freely
chosen rank and width. It is not a lower bound of that size per
row at the optimized parameters of (1), nor a superlinear history.

## Checks and limits

Run python check_branching.py with assertions enabled. It checks
binary pruning with skipped levels, subset-sum examples, and actual
first searches on small trees. The finite examples use reduced
widths. The construction at unrestricted rank is analytical.
No machine formalization or priority claim is made. The unrestricted
linear split bound remains open here. The unresolved issue is how
often high branching can recur across different rows.

