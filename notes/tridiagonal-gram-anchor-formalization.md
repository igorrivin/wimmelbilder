# Checked Gram-anchor recurrence and root-fiber transport

[TridiagonalGramAnchor.lean](../formalization/Wimmelbilder/TridiagonalGramAnchor.lean)
checks the initialized polynomial recurrence and actual cumulative-root
bijections used by the ordinary
[Gram-anchor source](tridiagonal-gram-anchor.md). The source contains
eight reported statements and introduces no local instances.

## Actual initialized arithmetic

In an arbitrary commutative ring $R$, the input is a sequence of actual
units $r_i\in R^\times$, indexed from zero. The source defines

$$
 d_0=r_0,\qquad d_{i+1}=r_{i+1}+r_i^{-1},
$$

and the literal polynomial sequence

$$
 K_0=1,\qquad K_1=X+d_0,\qquad
 K_{i+2}=(X+d_{i+1})K_{i+1}-K_i.
$$

1. `gram_anchor_diagonal_injective` derives that the diagonal determines
   the entire unit-pivot sequence. The proof begins at $r_0=d_0$ and
   cancels the already determined inverse term at every subsequent step.
2. `gram_anchor_constant` proves

   $$
                       K_n(0)=\prod_{i<n}r_i
   $$

   by two-step induction and actual unit cancellation. It does not
   assume a determinant or Gram-matrix formula.
3. `gram_anchor_bezout` takes an arbitrary diagonal, without a unit
   premise, and constructs polynomials $a,b$ with

   $$
                        aK_{n+1}+bK_n=1.
   $$

   The witnesses start at $(0,1)$ and propagate using the literal
   recurrence: $(a,b)$ is replaced by
   $(-b,a+b(X+d_{n+1}))$. No coprimality or inverse conclusion is
   supplied as an assumption.
4. `gram_anchor_previous_inverse` evaluates that constructed identity.
   If $K_{n+1}(z)=0$ in the ring, it derives a polynomial $b$ with
   $b(z)K_n(z)=1$. It claims an inverse only for the immediately
   preceding continuant.

These claims allow rings with zero divisors. Actual units supply the
inverses in the initialized diagonal; no field-division shortcut is
used. The polynomial definition is noncomputable only in the Lean
representation sense; this file makes no machine-cost claim.

## Actual cumulative-product and square-fiber maps

For an arbitrary commutative group $G$, use the literal finite prefix
product `Fin.partialProd`, including its initial coordinate $p_0=1$.
This is a finite sequence of length $n+1$ for a source of length $n$.

5. `gramPrefixEquiv` constructs

   $$
    G^n\simeq\{p\in G^{n+1}:p_0=1\},
    \qquad p_i=\prod_{j<i}x_j.
   $$

   Its inverse is the actual ratio $x_i=p_i^{-1}p_{i+1}$, and the
   two inverse identities are proved using the finite prefix-product
   recurrence.
6. `gram_prefix_square` proves that squaring commutes with this
   cumulative-product operation.
7. `gramPrefixSquareEquiv` restricts the actual bijection to prescribed
   square fibers. For any $r\in G^n$, it constructs an equivalence

   $$
   \{x:\forall i,\ x_i^2=r_i\}
       \simeq
   \{p:p_0=1,\ \forall i,\ p_i^2=\prod_{j<i}r_j\}.
   $$

   The codomain contains every root choice satisfying those equations,
   not just a list of manufactured or selected roots.
8. `gram_prefix_square_card` derives equality of the two `Nat.card`
   values from this explicit equivalence. When $G$ is finite these are
   the ordinary finite cardinalities. The equivalence and cardinal
   identity themselves need no finiteness assumption and include $n=0$.

The commutative group may be the unit group of a composite residue ring.
Thus the formal maps do not assume that the modulus is prime. The
four-element root counts for an odd semiprime, the conditional uniform
law, and independence of the coordinates are ordinary consequences
after the actual source and CRT hypotheses are established; they are
not probability statements in this module.

## Scope boundary

The finite core does not formalize the matrix identity $BB^{\mathsf T}$,
integer lifts, monicity and degree bounds, the real simple spectrum,
the displayed Wronskian sequence, or the signed consecutive-resultant
formula. It does not assert that all prefixes become units in a final
field. Only the literal adjacent inverse statement above is checked.

The product-split source, its $4^s$ conditional root tuples, and its
$g+s-1$ independent private-sign directions remain ordinary. So do
uniform unit acquisition, factor exits, timing guards, coefficient
heights and complete source costs. The polynomial factor-and-gcd
procedure that extracts a totally imaginary field component from a
supplied real-root-free $F=\prod h_i-A$ is also ordinary. In particular,
no field irreducibility, resultant condition for supplied atoms,
no-real-root admission probability, unit-rank surplus, relation engine,
torsion-pooling expected work, or complete factoring algorithm is
asserted by this module.

## Validation

Source SHA-256:
`9b7c94e35fb01f87f3105cbedc8b3b969d111a4435622a702131f42853a7d016`.
Cached check session **12611** exited **0**, checking the changed target
and then the unchanged registered **262-module umbrella**. The eight
saved `#print axioms` reports use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`. There were no warnings or
admissions, no dependencies built or fetched, and no numerical
observations.

An earlier draft needed the polynomial definition marked noncomputable
and a finite-product rewrite applied to both occurrences. These were
elaboration repairs; the theorem statements were unchanged.

The durable log is
`/private/tmp/wimmelbilder-tridiagonal-gram-anchor-check.log`, SHA-256
`03101dd73fe1b04afe6c6284e53eb33dc861bcebf9b5939e6c2e3a1f1d917a7a`.
This check predates registration of the new module in the shared
umbrella.

After registration as module **263**, the updated umbrella alone was
checked in session **47151**, exit **0**, with the target source
unchanged. The log is
`/private/tmp/wimmelbilder-gram-anchor-registered-umbrella-check.log`,
SHA-256 `cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
