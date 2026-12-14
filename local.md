# How far down must a split potential see?

Lucas's split conjecture, described in [Pettie, p. 2](https://web.eecs.umich.edu/~pettie/papers/Deque.pdf),
asks for linear total time when keys are splayed to the root and
deleted, leaving separate trees. We count single rotations. This
note rules out a class of amortized proofs. It gives no superlinear
lower bound on an actual sequence of splits.

## Information and statement

For a forest F on ordered keys let V_r(F) record the ordered component
key sets and, for **each key**, its ordered descendant shape through
distance r. At distance r we see the node but not its child pointers.
Within each shape we see no key labels. There are no parent pointers
or marked roots in the record. In particular r=0 records presence only.

Fix a maximum size N. Allow a potential P on forests of size at most N
to be an arbitrary function of V_r, including nonlinear interactions
between different keys and components. Suppose each legal split obeys

    rotations + P(after) <= K + P(before).

For any s>=1 with (s+1) 2^r - 1 <= N there are forests F_s and F_0
such that

    P(F_s) - P(F_0) >= s(s-1)/2 - Ks.                         (1)

Consequently for fixed r,K the required range is quadratic in N.
Even with a separate function for each N, a range at most C N and
constant K require r >= (log_2 N)/2 - O(1). Indeed take
s=floor((N+1)/2^r)-1 when positive. Equation (1) forces s=O(sqrt(N)),
and the same depth conclusion is immediate if s<=0.

This includes any sum of weights on bounded descendant patterns,
such as counts of LL, LR, RL and RR paths when r=2. A nonnegative
tree potential bounded by C times tree size also falls under the
range condition on extending it additively to forests.

## Proof by indistinguishable transitions

Start with s ordered separator keys. In each of their s+1 gaps,
including the two outer gaps, put a fixed perfect tree with r levels
(2^r-1 keys, empty for r=0). For any search tree on the separators,
attach the corresponding gap tree at each null child. The result
has exactly (s+1) 2^r - 1 keys.

All these trees give the same record. Every separator has a complete
descendant shape through distance r. Each gap key retains its own
descendants, independent of where its gap tree is attached. This
also holds on any contiguous segment with its own bounding gaps.

For t=s down to 0 define F_t with the first t separators in a left
chain, largest at the root, with their t+1 gap trees attached.
Keep the remaining s-t gap trees as separate components. For t=0
all gaps are separate. Ignore empty trees. Deleting the root of the
chain component gives F_(t-1) at zero rotation cost.

Now replace just that chain by a right chain on the same separators
with the very same gaps. Its record is unchanged. Split the largest
separator. This costs t-1 rotations. Rotations on separator edges
leave gap trees intact, since each moved middle subtree carries all
its descendants and the inorder order is preserved. At the root,
the right child is the last gap and the left subtree is some padded
tree on the first t-1 separators. Thus the output record is exactly
V_r(F_(t-1)), even though the concrete left subtree can differ.

The expensive transition forces

    P(F_t) - P(F_(t-1)) >= t-1-K.

Sum over t. The replacement of shapes is only a comparison of
potential values. It is not a free operation on a search tree.

## Sharpness and scope

At fixed r the quadratic order of the range cannot be improved:
sum binom(component size,2) over components. Splitting a component
into sizes a,b drops this potential by ab+a+b, at least the depth
of the deleted key. This uses only component sizes and works with K=0.

The obstruction also covers an additive tree analysis assuming a
linear initial upper bound and a uniform lower bound of zero. It
does not exclude subtree sizes at each node, marked roots, ancestor
information, history-dependent credits, or charging several splits
together. The radius bound is necessary only in the stated model.
No claim of historical priority is intended.

Run `python -I check_local.py` with Python 3.10+ to compare the full
records before and after explicit bottom-up rotations and check
the component-size potential. The proof above is mathematical.
The finite tests are not a proof assistant formalization.
