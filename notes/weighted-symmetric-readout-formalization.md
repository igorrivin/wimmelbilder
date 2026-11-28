# Checked finite weighted two-sheet readout

[`WeightedSymmetricReadout.lean`](../formalization/Wimmelbilder/WeightedSymmetricReadout.lean)
checks the finite cancellation core of the
[whole-mask weighted readout](whole-mask-low-rank-readout.md). The weights
and kernels take values in $\mathbb F_2$; they need not be constant-one
support indicators.

## Exact checked statements

`weighted_involution_fixed_sum` takes a finite set, a supplied involution
that preserves it, and a weight preserved by that involution. The total
weight equals its fixed-point contribution. The proof pairs the moving
points using the ordinary finite involution-sum lemma.

`symmetric_binary_matrix_sum_diagonal` applies that statement to
transposition on the Cartesian square of a finite set. For a symmetric
binary matrix, the sum of all entries equals the sum of its diagonal.
This also gives the finite algebra behind component diagonal/cross rows
in the [cell-union alignment closure](cell-union-alignment-closure.md).

The substantive two-sheet interface uses a supplied involution $\tau$
and arbitrary weight $Q$, assuming only

$$
 Q(\tau a,\tau b)+Q(\tau b,\tau a)=Q(a,b)+Q(b,a).
$$

`symmetrized_invariance_sheet_symmetries` proves that both

$$
 d(a,b)=Q(a,b)+Q(\tau a,\tau b),\qquad
 e(a,b)=Q(a,\tau b)+Q(\tau a,b)
$$

are symmetric. `binary_four_term_exchange` supplies the exact binary
rearrangement used in this proof, and `binary_two_sheet_scalar_sum`
checks the four-term expansion of the two Boolean sheet indices.

Finally, `two_sheet_symmetrized_weighted_readout` takes any two supplied
symmetric kernels $K_0,K_1$ and a finite representative set $F$. It proves
the actual finite two-sheet contraction identity

$$
 \begin{aligned}
 &\sum_{a,b\in F}\sum_{s,t\in\mathbb F_2}
     K_{s+t}(a,b)\,Q(\tau^s a,\tau^t b)\\
 &\qquad=\sum_{a\in F}K_0(a,a)d(a,a)
          +\sum_{a\in F}K_1(a,a)e(a,a).
 \end{aligned}
$$

The Lean statement writes the two choices explicitly with `if` rather
than introducing powers or a kernel-index convention. The result holds
even if the supplied copies overlap; identifying their sum with a
particular domain requires a separate disjoint-cover argument.

## Arithmetic and acquisition scope

For the ordinary modular application, $M=2^k=2H$, $k\ge3$,
$\tau(a)=H-a$ on lower-half odd residues, and $F$ is the first quarter.
The same-sheet and crossed-sheet kernels are respectively $[ab=N]$ and
$[a\tau b=N]$. Their diagonal conditions are $a^2=N$ and
$a^2=H-N$. The modular kernel identities, first-quarter disjoint cover,
at-most-four roots per target, and exact root acquisition remain ordinary
proofs in the linked note; they are not premises silently discharged by
this module.

Likewise the shared endpoint basis, the criterion $BCB^T=0\iff C=0$,
its acquisition costs, output-coordinate bookkeeping, scale catalogues,
and whole-prefix remaining work are not formalized here. The checked
theorems certify the finite weighted contraction once their stated
algebraic hypotheses are supplied. No numerical experiment is part of
this formalization.

The module imports the existing involution-parity module and cached
finite-sum algebra. The targeted cached checker and registered umbrella
passed with exit zero. All six printed axiom lists contain exactly
`propext`, `Classical.choice`, and `Quot.sound`. There are no custom
axioms, `sorry`, or `native_decide` declarations. The finite scalar
identities use kernel-checked `decide`.

An initial target attempt found a product-sum rewrite mismatch and a
conditional simplification recursion limit. Replacing those steps with
explicit equalities fixed elaboration without weakening any statement;
the successful target-and-umbrella run followed. No numerical observation
was executed and no fresh dependency build was performed. This is the
122nd registered proof module.
