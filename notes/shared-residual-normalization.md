# Exact normalization before counting shared inverse residuals

The [all-origin obstruction](origin-score-obstruction.md) concerns the sum of independent chart/boundary upper bounds. It does not lower-bound an exact joint evaluation of the residual expression. This note supplies three algebraic operations for such an evaluator: move a cross-half query to a lower-half product query, reduce a modulus when an acquired integer product span permits it, and fuse complementary numerator lifts before either is counted. These are ordinary proofs and an implementation plan. No new counter or numerical run is reported here.

Write

$$
 K_m(N;A,B)=\sum_{a\in A}\sum_{b\in B}
                 [ab\equiv N\pmod{2^m}]
$$

for the natural count on supplied odd masks in the canonical residue range. When XOR is written, reduce the count modulo two. The masks retain the same shared operand variables; no independent-copy interpretation is used.

## 1. The cross-half numerator shift

Let $m\ge2$, $M=2^m$, $H=M/2$, and let $A,D$ contain odd residues below $H$. Since $aH\equiv H\pmod M$ for odd $a$,

$$
 a(H+d)\equiv ad+H\pmod M.
$$

The map $(a,d)\mapsto(a,H+d)$ is a bijection, giving the exact natural-count identity

$$
 \boxed{K_m(N;A,H+D)=K_m(N-H;A,D).}
$$

This does not reduce the modulus by itself. It does expose the ordinary product range of two lower-half masks. A product-range exclusion can then prove the entire query zero before acquiring an inverse chart. In a translated decomposition, first translate the emitted rectangle back to the original inverse coordinates; apply the identity only to a piece with the displayed half-position conditions.

The target is $N-H$ modulo $M$, not $N$ modulo $H$ without an additional argument. The latter replacement would erase the very high product bit that the cross-half residual represents.

## 2. An exact smaller-modulus lemma

Take two nonempty positive odd interval masks. Trim away irrelevant even endpoint slack and denote their first and last actual odd values by

$$
 a_-\le a_+,\qquad b_-\le b_+.
$$

All ordinary products lie in

$$
 [P_-,P_+]=[a_-b_-,a_+b_+].
$$

Acquire the integers congruent to $N$ modulo $M$ that lie in this interval. The first is

$$
 T=N_0+M\left\lceil\frac{P_--N_0}{M}\right\rceil,
       \qquad N_0=N\bmod M.
$$

If $T>P_+$ the count is zero. If $T+M\le P_+$, this range test has not isolated a product and the following lemma is not applied. Suppose instead that $T\le P_+<T+M$. Within the box,

$$
                  ab\equiv N\pmod M\quad\Longleftrightarrow\quad ab=T.
$$

Put $W=P_+-P_-$. When $W=0$, positivity forces both masks to be singletons, and direct product comparison resolves the count. If a uniform inverse descriptor is desired, use the minimum modulus $Q=2$, never modulus one. For $W>0$, let $Q$ be the least power of two strictly exceeding $W$, again with minimum two. Any two integers in the product range differ by less than $Q$, so

$$
 \boxed{ab\equiv N\pmod M
       \quad\Longleftrightarrow\quad ab=T
       \quad\Longleftrightarrow\quad ab\equiv T\pmod Q}
$$

for the same original box. A strict width improvement occurs only when $Q<M$. If it does not occur, the operation makes no smaller-width claim.

Both masks project injectively modulo $Q$. Indeed

$$
 W=b_+(a_+-a_-)+a_-(b_+-b_-)
    \ge a_+-a_-,
$$

and the symmetric expression gives $W\ge b_+-b_-$. Thus each mask's diameter is less than $Q$. Its trimmed physical interval $[a_-,a_++1)$ has length at most $Q$, and similarly on the other side. Reducing such an interval modulo $Q$ produces at most two ordinary intervals, still with a unique original lift for every represented odd residue. The untrimmed physical interval can have extra even endpoint slack; that interval must not be used to justify this bound.

Consequently the count is a sum of at most four ordinary inverse rectangles at the new modulus and numerator $T\bmod Q$. The pieces are disjoint partitions, so their natural counts add; their parities XOR. Preserve the integer-lift tags if a later procedure needs the original factor word. A smaller modulus does not erase the work of reading or maintaining those original-width tags.

The public acquisition uses endpoint arithmetic, two products, a quotient/remainder test, the bit length of $W$, and interval reduction. With operands and tags of at most $B$ bits, an elementary $O(B^2)$ bit bound suffices. No possible product is enumerated and no divisibility witness is supplied to this acquisition.

The frozen [inverse chart counter](../code/inverse_affine_charts.py) already performs product exclusion and one simultaneous interval tightening when its product range contains a unique congruent integer. It retains the original modulus and the original affine-leaf test $2s\ge m$. The new operation here is the replacement by $Q$, together with projecting masks and retaining their lifts. It must not be credited as a new discovery of the old tightening step.

After the cross-half shift, if this normalization produces $Q\le H$, then $N-H\equiv N\pmod Q$. The apparently different numerator returns to the original low-numerator family. This creates a specific opportunity for distinct residual obligations to acquire the same canonical modular descriptor. It does not prove how often that happens.

## 3. Fuse complementary numerator lifts

For $M=2^m=2Q$ with $m\ge2$, two disjoint congruence classes partition one lower-precision class:

$$
 [ab\equiv N\pmod Q]
   =[ab\equiv N\pmod M]+[ab\equiv N+Q\pmod M].
$$

Here $N$ is understood modulo $M$; the two right-hand residues are distinct. To project operands that may occupy both $Q$-sheets, retain their fiber parity masks

$$
 \bar A(x)=\sum_{\substack{a\in A\\a\equiv x\ (Q)}}1\pmod2,
 \qquad
 \bar B(y)=\sum_{\substack{b\in B\\b\equiv y\ (Q)}}1\pmod2.
$$

Distributing the two finite fiber sums proves

$$
 \boxed{K_m(N;A,B)\mathbin\oplus K_m(N+Q;A,B)
       =K_{m-1}(N;\bar A,\bar B)\pmod2.}
$$

This is an XOR identity. Ordinary images would be incorrect when both sheets contain the same lower residue; their two occurrences cancel in the parity mask. More generally, a complete family of numerator lifts modulo a smaller power of two collapses by repeated application, with the same fiber-parity projection. A compact certificate of a complete lift family can be used without materializing its members; acquiring such a certificate is additional work.

Fiber parity of an interval is acquired by endpoint arithmetic. In odd-residue index coordinates, a consecutive interval of length $qP+t$, $0\le t<P$, covers each lower residue $q$ times and a cyclic remainder of length $t$ once more. Its parity projection is therefore the full lower circle when $q$ is odd, XOR the remainder. This is a bounded interval description. Unions are handled by XOR endpoint sweeps, charging their supplied piece counts.

There is also an exact same-source grouping rule,

$$
 K_m(N;A,B_1)\mathbin\oplus K_m(N;A,B_2)
          =K_m(N;A,B_1\mathbin\triangle B_2),
$$

and its same-target counterpart. Both retain the shared variable and its actual membership mask. Neither permits replacing a product of independent masks by an XOR mask. Grouping may increase the number of interval pieces, which must be stored and charged.

These rules are particularly relevant because dyadic residuals are correlated: they arise from the same lower numerator, the same original interval endpoints, and complementary high-bit conditions. Paying a separate worst-case chart bound for each residual discards precisely these relations.

## 4. A terminating exact rewrite policy

A next prototype can represent the remaining answer as a known parity plus a finite XOR collection of canonical inverse-mask descriptors. A descriptor contains its modulus width, reduced numerator, and canonical interval-union masks. Certificate metadata retains any original-word lifts. Equal descriptors cancel in pairs; memoized completed descriptors are evaluated once.

A deterministic policy can then apply the following operations, with every attempted acquisition charged:

1. Normalize interval unions, remove empty queries, and take existing exact full-image/root shortcuts.
2. Orient an applicable cross-half target to the lower half using the numerator shift. Apply product exclusion, existing tightening, and the smaller-modulus lemma when its hypotheses hold. For a union, keep the ordinary rectangle partition explicit and charge it.
3. Cancel equal descriptors; group identical-source or identical-target obligations under a fixed policy; fuse complementary numerator lifts with identical masks. These are certified equalities, not matching by sampled values.
4. Propose a dyadic expansion only when, after the preceding normalization, every unresolved child has strictly smaller modulus width than the expanded descriptor. If that test fails, leave the original descriptor as an explicit terminal query for the existing exact capped counter.

The last condition prevents inverse expansion cycles. In particular a recurrence of the form $K=K\oplus0$ is not a computation of $K$. An in-progress memo entry must never be treated as a completed value. A fixed deterministic grouping policy avoids an uncharged search over all rewrite orders. Canonicalization and cross-half orientation are finite administrative passes on each proposed descriptor, not rules applied repeatedly in both directions.

A canonical descriptor is a complete mathematical query. Lift tags need not prevent reusing its scalar parity when different original descriptions normalize to that same query, but the tags must remain available for any reconstruction operation. No factor-prefix restriction is lost: each rewrite preserves the scalar answer to that supplied restricted query exactly.

For a family of requested prefixes $P$, keep the output incidences explicitly:

$$
                  y_P=c_P+\sum_Q\alpha_{P,Q}K(Q)\pmod2.
$$

Memoizing one $K(Q)$ can serve many outputs. Scalar cancellation, however, is valid only within one output. Two requests for the same state under different prefixes do not cancel each other. Store a coefficient vector $\alpha_Q$ over the requested outputs; identical-state merging XORs these vectors componentwise. Complementary-lift fusion applies immediately when the two numerator states have the same vector. For unequal vectors $\alpha,\beta$, split their common support $\gamma_P=\alpha_P\beta_P$ and use

$$
 \alpha K_N+\beta K_{N+Q}
  =\gamma K_{\mathrm{lower}}
       +(\alpha+\gamma)K_N+(\beta+\gamma)K_{N+Q}.
$$

Thus every requested answer is preserved, rather than only their total XOR. Same-source and same-target grouping obey the same output-incidence rule. Do not perform a common-part fusion when $\gamma=0$. Charge coefficient-vector updates and any increased intermediate incidence volume. For deterministic adaptive bisection, new outputs can be added when reached while previously acquired scalar states remain reusable; no table of exponentially many unvisited prefixes is required or supplied.

For termination of one fixed output batch, use the multiset of modulus widths of the outstanding **output incidences**. Unequal-vector fusion may replace two descriptor objects by three, so object count alone is not a valid progress measure. For each common output, however, fusion replaces two width-$m$ incidences by one width-$(m-1)$ incidence and leaves the other outputs untouched. Same-width mask grouping reduces incidences, and an accepted expansion replaces each incidence by finitely many strictly lower-width incidences. These decrease the well-founded finite-multiset order on widths. Administrative work and rejected expansion proposals are separately finite and charged. The adaptive factor reduction adds only its actually reached, finitely many requested outputs.

This is a proposed policy, not the behavior of the frozen chart counter. Strict width descent bounds path length, but does not bound the number of acquired branches. A shared DAG can still have exponentially many distinct descriptors, and terminal counters can still require exponentially many charts.

## 5. The next progress quantity and the expected-cost question

Measure the **acquired joint computation**, not the sum of the old independent residual bounds. Useful records for a next declared stage are: distinct normalized descriptors, discarded product ranges, strict modulus drops, complementary-lift fusions, duplicate cancellations, interval-piece volume, and the actual chart nodes of terminal queries. Count speculative normalizations and cache/index work too.

For example, if $c_u$ is the actual number of mask pieces of an acquired descriptor and $L_\ell$ is the actual charged chart-node count of a terminal query, a conservative joint work parameter is

$$
 \Gamma=
 \sum_{u\text{ acquired}}(1+c_u)^2
       +\sum_{\ell\text{ evaluated}}(1+L_\ell),
$$

with repeated work included unless it is actually memoized. Record output-incidence bit reads/writes and candidate-update work separately and add them to the bound: an update may inspect a vector of length $q$, with $q=O(n)$ for the reached bisection chain. Neither unsuccessful partner tests nor mask-piece growth are free. The explicit interval normalizations, rectangle partitions, and chart primitives have polynomial bit overhead in the retained operand width; comparison-dictionary and certificate storage costs must be included in an implementation bound. If a different tensor representation requires cross-products or a sampler cost such as $(T+1)\Phi$, that **joint** cost replaces the corresponding term; separate first moments of $T$ and $\Phi$ do not suffice.

For each fixed $N$, exact successful bisection answers determine the visited prefix chain independently of representation seeds. An adequate theorem can therefore bound the sum of conditional expected joint costs along that chain, without controlling exponentially many unvisited prefixes. If attempts may cap, use the sum of complete mean-attempt-cost/completion-probability ratios, with all failed acquisition work included, as in [prefix retry composition](prefix-retry-composition.md). No independence between a seed's cost and its completion is needed. An all-origin lower bound on the former additive proxy does not imply a lower bound on $\Gamma$.

The existing low-prefix seed-pool algorithm does not automatically acquire a distribution restricted by this new $\Gamma$. Cross-level memoization, cancellations, and lift fusions couple the residual costs. A low-prefix piecewise-affine description of the joint cost, if desired, needs a new proof; preserving the exact prefix answers does not by itself preserve the former additive seed-score representation.

The concrete next subproblem is to acquire the above normal form for the residual family of a single reached factor-prefix box, then determine whether cross-half modulus reduction and numerator-lift fusion actually eliminate the expensive correlated obligations. A useful stronger mathematical target is a public local rewrite law with a polynomial initial potential and a positive conditional expected decrease, charging all new distinct descriptors and any terminal work. A mere distribution over origins does not prove such a decrease. The current identities establish attainable exact operations; neither favorable-pair frequency nor a polynomial bound on the number of acquired residual states has yet been proved.
