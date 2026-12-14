# Fixed cuts as interval deletion and packing

Use full bottom-up splay splits ([Lucas's problem, Pettie p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf))
and the [fixed-selection score](policy.md). Keep one record e per
edge on the initial straight run of each search, with multiplicity.
Number gaps 0 through n, gap i immediately before key i. Gap n
follows the last key. For a record from v to w define

* J_e as the gaps strictly between the two keys,
* I_e as the gap slots of v's subtree immediately before the split.

Both are intervals and J_e is a proper subset of I_e. For fixed
selected gaps S, the record costs one if S hits J_e or misses I_e,
and zero otherwise. These two penalties are disjoint. Write L for
the record count, H for the minimum of R+U alone, and F for the
minimum including initial activation. Thus H <= F <= H+2n.

## Exact deletion formulation

H is the fewest records to discard so that every retained e satisfies

    I_e is not contained in the union of the retained J intervals.

Indeed all zero-cost records for S satisfy this condition. Conversely
select every gap outside that union. Every retained record then has
zero cost. In particular, by the [union estimate](union.md),

    H <= C <= 37n + 8H,

where C counts rotations. The upper bound uses A <= 2n directly in
29n + 8R + 4A + 2U. A linear bound on the deletion number would
suffice for the conjecture.

Every failing family has an earlier witness. For a rightward run,
I_e reaches the rightmost gap of the current component, since v is
on its right spine. No internal edge of this component or any future
component can straddle that outer gap. Only an earlier split can
cover it with a J interval. Reflect for a leftward run.

## Arbitrarily large minimal failures

For even n >= 4 start with the right chain 0 through n-1. Delete
n-1, then 0, then 1, then the rest in increasing order. The first
run gives singleton J intervals at 1 through n-1. All corresponding
I intervals include n. The first search has odd depth, leaving 0
unpaired above the pair (1,2). The last double step puts 1 to the
left of 2 and the final single step leaves 0 with right child 2
after removing the maximum. Deleting 0 at the root then leaves
2 at the root of keys 1 through n-2. The search for 1 gives a
record e with J_e = {2} and I_e = [1,n-1].

Keep e and every first-run record except the one at gap 2.
These n-1 records cover I_e exactly with disjoint singletons.
Removing e leaves gap n as a witness for all others. Removing any
other record leaves its singleton uncovered for e, and gap n still
works for the others. Thus the failure is inclusion-minimal.
In particular no bounded-size test of subfamilies characterizes
feasibility. This does not imply a large deletion number.

## Integer certificates

Give weight +1 to each J interval and -1 to each I interval.
For F also add the initial subtree gap intervals with positive
weights equal to their exterior/interior charges, viewed as copies.
Let T be the total positive weight. For any nonempty gap block
[l,r] let W(l,r) sum all signed weights of intervals contained in
it. Then the optimum (H or F as appropriate) is

    T - max sum W(l,r) = T - min sum_i p_i.

The maximum takes blocks separated by at least one gap outside
the blocks. The minimum takes nonnegative integer prices on
positions 0 through n+1 satisfying

    sum_{i=l}^{r+1} p_i >= W(l,r)   for all 0 <= l <= r <= n.

To see the first identity, start with all gaps selected. The
maximal blocks of unselected gaps save exactly their W values,
since each missed interval lies inside one block. Extend every
block one position to the right. The extended blocks must be
disjoint, so every feasible price vector bounds savings from above.

Let P(k) be the maximum savings on positions 0 through k-1 using
extended blocks. Then P(0)=P(1)=0 and

    P(r+2) = max(P(r+1), max_{0<=l<=r} (P(l)+W(l,r))).

The two cases omit or use the last position. Taking
p_i=P(i+1)-P(i) meets every constraint and reaches the same
total. Thus a selection and matching prices certify optimality.

Given the signed interval list, sweep r from 0 to n. Introduce
candidate l=r with value P(r). For each interval [a,r] add its
weight to candidates l <= a. Each candidate now stores P(l)+W(l,r).
A segment tree with lazy prefix addition and maximum queries gives
O((n+L) log(n+2)) operations and O(n+L) space for this stage.
Backtracking gives the blocks. This bound excludes generating
the interval list and the separate exhaustive certificate tests.

## Checks and scope

Run `python check_dual.py` beside the previous checkers.
`certificate(t,o,initial)` returns the score, selected-gap mask,
prices and signed intervals. The program checks both price systems
on 5,411 shape/order histories through five keys, compares F with
the prior shortest path and checks the minimal failures through
100 keys. No machine formalization or priority claim is made.
The missing step is to bound H uniformly by O(n), or equivalently
to exhibit separated blocks saving L-O(n) without activation costs.
