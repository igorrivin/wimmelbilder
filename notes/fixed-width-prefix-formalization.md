# Checked upper-child and cofactor-window identities

[`FixedWidthPrefix.lean`](../formalization/Wimmelbilder/FixedWidthPrefix.lean)
checks the arithmetic core of the
[fixed-width prefix schedule](fixed-width-factor-prefix-rows.md).

The seven declarations prove:

* the actual upper-child bound
  $r<2(\lfloor(\ell+r)/2\rfloor+1)$;
* $ab<2N$ from $a\le r<2\ell$, $b>0$ and $\ell b\le N$;
* uniqueness of the lift $N$ when $N<M$, $0<x<N+M$ and
  $x\bmod M=N\bmod M$, without assuming $x<M$;
* both product inequalities on a cofactor when $ab=N$ and
  $\ell\le a\le r$;
* the explicit natural endpoints
  $(N+r-1)/r\le b\le N/\ell$;
* a modular point in the ratio-two box is an integer factor pair; and
* the full pointwise equivalence between the tightened modular predicate
  and $ab=N$, under the stated positive interval hypotheses.

The final equivalence includes the actual floor/ceiling expressions. It
does not assume count preservation or a correct factor witness as an
input to its modular-to-integer direction. Restricting these predicates
to odd residues and taking finite counts gives the ordinary rectangle
identity used in the schedule.

The target and registered 133-module umbrella passed their first check
with the pinned Lean and existing dependency cache. One unused-hypothesis
warning was retained: the natural-number lift-uniqueness proof is strong
enough not to need its explicit positivity assumption. The product-bound
theorem still uses positivity. One theorem is axiom-free; the remaining
axiom lists contain only `propext`, `Quot.sound` and, for the quotient
lemmas, `Classical.choice`. There was no numerical observation or fresh
dependency build.

The module does not formalize the primality promise, uniqueness of the
smaller prime, the complete adaptive bisection, its query count, annular
certificate construction or the work of acquiring a parity answer.
Those remain separate ordinary statements. The modulus conclusion is an
exact arithmetic reduction, not a polynomial-time factorization claim.
