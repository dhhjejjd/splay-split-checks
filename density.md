# Split bounds and limiting worst-case costs

## Upstream result

The [Dynamically Suboptimal project](https://github.com/orbitingflea/dynamically-suboptimal/blob/cec89367d5137bf8334b522171bdb377db2ac8cf/README.md)
credits GPT 6.2 Astra for the results. Its
[abstract theorems](https://github.com/orbitingflea/dynamically-suboptimal/blob/cec89367d5137bf8334b522171bdb377db2ac8cf/DynamicallySuboptimal/Abstract.lean#L422-L434)
give a uniform linear visit bound and visits = rotations + number of
splits for distinct pivots. Relabel keys by rank. Every full history
here meets the hypotheses. The split deletes the splayed root and
filters later requests into the two independent outputs.
Renfei Zhou's [Cslib Frontier adaptation](https://github.com/cslib-community/cslib-frontier/blob/7c25159ebb6c524deab1ccb0128ec99b9b4c1baf/CslibFrontier/DataStructure/SplayTree/Split/Splay.lean#L550-L555)
states the rotation bound directly. The [original CI job](https://github.com/orbitingflea/dynamically-suboptimal/actions/runs/47815027066/job/146614881774)
passed. Its [axiom audit](https://github.com/orbitingflea/dynamically-suboptimal/blob/cec89367d5137bf8334b522171bdb377db2ac8cf/DynamicallySuboptimalTests/AxiomAudit.lean)
includes both abstract theorems. We cite this result without claiming a local Lean rebuild.

## Consequences for this repository

Write C for elementary rotations and H for the [bare interval deletion
number](dual.md). Choosing no gaps pays one per initial straight-run edge,
so H is at most the number of these edges, hence at most C. Thus H = O(n)
immediately, independently of all upper-bound arguments in these notes.

For X equal to C or H let M(n) be its maximum over full histories on n keys.
Then

    lim M(n)/n = sup_{k >= 0} M(k)/(k+1) < infinity.

Indeed put two trees on either side of a fresh root and delete that root
first. This costs zero and contributes no records. The two gap domains
are disjoint, numbered 0 through a and a+1 through a+b+1 for subtree sizes
a and b. Both the rotations and the optimized bare gap costs therefore
add exactly. Thus M(a+b+1) >= M(a)+M(b). Writing n+1 = q(k+1)+r,
join q copies of a maximizing k-key history, adding a tree of size r-1
when r is positive. This yields M(n) >= q M(k). Taking the lower limit
for each fixed k and using the defining supremum for the upper limit
proves the formula. Finiteness uses the cited theorem.

A right chain of 4096 keys, deleting maximum and minimum alternately
starting with maximum, gives C = 18233 and H = 6158. Thus the respective
limits are at least 18233/4097 and 6158/4097. In particular the worst H
is Theta(n). The exact limits are not determined here.

Run `python check_density.py`. The checker compares signed intervals
against the general implementation through 40 keys. For the large example
it checks a gap selection and every dual price inequality from
[the packing argument](dual.md). These finite computations certify lower
bounds only. The limiting argument and local interval claims have no Lean
formalization here.

