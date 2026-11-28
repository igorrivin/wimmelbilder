# Common-hull XOR compression: independent audit

The independent audit passes. The new rewrite preserves the pointwise
parity function, including when the two affine supports intersect or one
is a half of the other. The integrated compiler retains the complete
protected factor boundary, and all completed public boundaries and moment
readouts agree with independent integer truth.

Run the audit with:

```sh
python3 code/check_common_hull_compiler.py
```

It writes `code/results/common-hull-compiler-audit.json`, including source
bindings, literal controls, certificate checks, and exact public replay.
Additional development work is recorded in
`code/results/common-hull-audit-development.json`.

## The identity checked by each certificate

Let $U,V$ be the augmented equation-row spaces of two consistent affine
supports, and let $H=U\cap V$. If each quotient has dimension at most one,
the supports have descriptions $H,u=0$ and $H,v=0$, with $u=0$ or $v=0$
allowed as the identically zero form. On the common affine space,

$$
[u=0]+[v=0]=u+v=[u+v+1=0]\pmod 2.
$$

The certificate must establish the common row space and that adjoining
the supplied extra form reconstructs each original row space. Independent
affine elimination then checks the normalized output. Identical inputs
give the zero function. Nested halves, parallel halves, and intersecting
hyperplanes all fall under the same identity.

The intermediate row-space calculation treats the constant vector $1$ as
an ordinary linear vector. It is not discarded as an inconsistent affine
equation during this calculation. The independent reference solves a
transposed coefficient-kernel problem; it does not reuse the producer's
tagged dependency elimination. Large certificate ranks are handled by
linear algebra, without enumerating their row spaces.

The early rejection criterion is also checked. Since

$$
\max\{\dim U-\dim H,\dim V-\dim H\}
=\dim(U+V)-\min\{\dim U,\dim V\},
$$

exceeding the union-rank bound $\min\{\dim U,\dim V\}+1$ proves that the
pair is ineligible. It does not say anything about a later rewrite with
other terms.

## Exhaustive and streaming controls

The pair suite checks all 96,981 ordered pairs of nonempty affine supports
in dimensions zero through four, giving 1,529,295 literal point
comparisons. The certificate counts are:

| Kind | Pairs |
| --- | ---: |
| Identical | 373 |
| Nested half | 3,408 |
| Parallel | 1,704 |
| Intersecting | 9,768 |
| Immediate rank rejection | 13,496 |
| Union-rank rejection | 68,232 |

Within this exhaustive range, eligibility holds exactly when the literal
symmetric difference is itself affine or empty. This checks more than
agreement between two implementations of the codimension test.

The generic linear suite checks 91 reduced row spaces, 4,775 exhaustive
intersection pairs, and 256 fixed-seed larger pairs. Among the exhaustive
intersections, 286 contain the constant vector. All 28,328 additional
bounded-intersection calls return either the exact intersection or an
early rejection precisely as determined by the independent union rank.

There are 1,280 random streaming lists. Their 9,987 incoming terms reduce
to 2,070 retained terms through 3,711 nonparallel merges, 1,002 parallel
merges, and 1,602 duplicate cancellations. Every stream preserves literal
pointwise XOR; every retained pair is ineligible for the two-term rewrite.
The term accounting identity is checked explicitly.

Pairwise irreducibility is not a minimum-size guarantee. The same six
points in three bits give two retained terms in the order
$(0,1,2,3,4,5)$ and three in the order $(0,4,1,3,2,5)$. Both results are
pairwise irreducible and represent the same function.

Duplicate, parallel, nested, and intersecting examples all succeed with
a retained-list cap of one when their exact reduction fits that cap. A
genuinely irreducible two-term list is rejected. Every step cutoff of a
15-step direct merge and a 72-step streaming merge is tested. Resource
exceptions do not return a partial answer. Coefficient/list caps and
malformed term, linear-row, and union-rank-bound controls also pass.

## Protected boundaries and global refresh

The integrated suite repeats the independent full-boundary tests on 262
systems under both source policies and both private orders: 1,048
contractions. The reference sums equation indicators over the private
coordinates. The returned original-factor chart must be injective, must
match every boundary value, and must assign zero outside its image.
All restrictions on at most two original factor coordinates are checked.

This gives 2,528 chart assignments, 5,776 outside-image assignments, and
16,168 restrictions. The integrated tests independently verify 572
nonparallel certificates: 309 intersecting and 263 nested. They include
164 refresh passes, 378 removed pivots, and 320 private eliminations.
The same 23 compiler cap controls from the protected-boundary audit pass,
including a cap during the necessary final boundary join.

The new refresh also passes 2,732 exhaustive singleton-pair controls and
640 random factor products, with 25,279 literal assignments and 98,557
pin-fiber checks, plus the named regression cases. These checks concern
the current parity-message product. A constraint obtained after private
summation is not asserted to be a logical consequence of the original
unsummed equations.

An AST comparison confirms that the new refresh changes only its imported
coalescer, apart from its docstring. The public factor driver likewise
changes only its compiler import. The old files remain unchanged.

## Exact replay of the declared comparison

All 40 public trials were replayed, including the capped trials, with
exact equality of source records, statuses, boundaries, traces,
decisions, and operation counters. The baseline binding, inputs, source
policies, private orders, source limits, three-million-step class limits,
and thirty-million-step trial limits match the preceding protected-boundary
experiment exactly. There was one declared producer run.

All 1,274 recorded nonparallel merges have independently verified
certificates: 420 nested and 854 intersecting. The independent source
checks include 2,876 transported certificates and 126,272 affine-image
assignments. Ten integer-boundary references use 17,888 divisions. Every
completed boundary is compared at every factor word, and its returned
moments are checked by literal sums of those values.

| Policy | Verified returns | Contraction steps | Moment steps |
| --- | ---: | ---: | ---: |
| Disjoint, ascending | 5/10 | 17,147,866 | 948 |
| Disjoint, descending | 5/10 | 18,618,811 | 948 |
| Overlap, ascending | 5/10 | 18,773,877 | 948 |
| Overlap, descending | 4/10 | 19,133,765 | 739 |

There are 19 verified returns, compared with 14 in the matched baseline.
Seven overlap-policy cases newly complete; both disjoint-policy cases at
$N=8509$ now reach their caps. Thus the number of successful distinct
inputs falls from six to five, and the largest completed input remains
$N=67591$, which has 17 bits. These are fixed deterministic comparisons,
not estimates of a success probability over general inputs.

Each trial acquires one class. The 19 completed boundaries all finish with
one affine term on a one-bit chart. The other 21 contractions hit their
step cap: 20 during bucket joins and one during private elimination.
They export no boundary and trigger no moment readout.

The totals are 73,674,319 contraction steps, 3,583 moment steps, and
22,371 term products. The 40 source builds separately record 3,879,096
source steps. These are selected operation counters; they do not include
every cost of Python execution, allocation, or serialization. Certificate
construction and pair searches are charged by the declared meter, even
when they do not produce a useful merge.

## Public branches and additional audit work

Four additional audit-only public calls cover $N=51$, $N=15$, $N=49$, and
$2^{33}+1$. The first two skip three and one empty classes respectively,
then recover $3$ from a class with odd total parity. The square check
returns $7$ for $49$, and the large-input preflight rejects before source
acquisition. All six acquired class boundaries and readouts are
independently replayed. These calls add 4,980 contraction steps and 44
moment steps to the audit; they are not added to the 40-trial experiment.

The development ledger preserves one initial API synchronization failure:
the producer added the early union-rank rejection certificate before the
pair checker handled its schema. The generic linear tests had passed;
the checker stopped at the eighteenth pair, before any integrated or
public factor call. The final audit explicitly checks the new certificate
and the optional intersection bound. No producer code or policy changed
during the declared run.

Across the synchronization attempt, the preliminary complete core and
integrated passes, and the final audit, there were 194,012 explicitly
issued pair calls, 2,724 stream calls, 273 linear-reduction calls, and
71,749 intersection calls. These counts exclude internal calls made by
another kernel. There were also 2,196 integrated contract calls, 31 moment
readouts, 304 source builds, and 6,758 direct refresh controls, plus the
malformed-input controls and literal reference work. All of this audit
work is separate from the measured producer run.

The checked rewrite is stronger than parallel-coset merging, but its
search and intermediate representation still require a general size or
progress bound. Neither the small final boundaries nor the additional
completed fixtures supply that missing bound.
