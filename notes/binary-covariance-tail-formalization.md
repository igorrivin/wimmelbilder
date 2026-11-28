# Checked retained covariance tail

[BinaryCovarianceTail.lean](../formalization/Wimmelbilder/BinaryCovarianceTail.lean)
checks an exact finite coefficient contraction and its actual progression
coefficient reconstruction. It retains the cross term with both independent
indices; it does not replace a convolution by a pointwise square.

Write

$$
\Pi_n(P)=\sum_{k<n}[X^k]P(X),\qquad
h_b(X)=(1-2X)^b,\quad b\in\{0,1\}.
$$

The source defines $\Pi_n$ by the actual finite coefficient sum and uses
a Boolean to choose $h_b=1$ or $1-2X$. Seven statements establish:

1. For every polynomial $P$ over a semiring,
   $\Pi_{n+k}(X^nP)=\Pi_k(P)$. Coefficients below the shift are
   individually proved zero, and the remaining indices are reindexed.
2. Over any commutative ring, if $\deg U<m$, then for arbitrary $c,V$,

   $$
   \Pi_{2m}\!\left(h_b(U+cX^mV)^2\right)
   =(-1)^bU(1)^2+2c\,\Pi_m(h_bUV).
   $$

   The actual polynomial expansion contains $h_bU^2$, the linked
   cross term $2cX^mh_bUV$, and $c^2X^{2m}h_bV^2$. The first has degree
   at most $2m-1$, so its retained sum is its entire evaluation at one.
   The shift theorem retains the cross term exactly and removes only
   the quadratic tail that starts at $2m$. The formal degree hypothesis
   is `U.natDegree < m`, which also implies $m>0$.
3. When $c=0$, the cross term vanishes. No inversion of $c$ appears
   in either statement, and the ring may have zero divisors.
4. For the same polynomials $U,V$ and $m>0$, put
   $T_b=\Pi_m(h_bUV)$. Then

   $$
   T_0+T_1=2[X^{m-1}](UV).
   $$

   This is an actual prefix telescope. The two tails share the same
   child data; they are not the two bit options at one fixed parent,
   whose child offsets differ.
5. Over a field, define actual finite-product fractions

   $$
   f_k(a)=\frac{2^kQ_k(a)}{Q_k(1)},\qquad
   v_j(a,m)=\frac{2^jQ_j(a+m)}{Q_j(1+m)},\qquad
   Q_k(x)=\prod_{i<k}(x+i).
   $$

   The imported progression-product split proves
   $f_{m+j}(a)=f_m(a)v_j(a,m)$ without dividing by $f_m(a)$.
   In particular, the boundary coefficient may vanish.
6. For the actual finite polynomials

   $$
   F_{a,n}(X)=\sum_{k<n}f_k(a)X^k,\qquad
   V_{a,m,n}(X)=\sum_{j<n}v_j(a,m)X^j,
   $$

   the checked coefficient split gives the exact reconstruction

   $$
   F_{a,m+n}=F_{a,m}+f_m(a)X^mV_{a,m,n}.
   $$

7. Substituting these actual polynomials, with $m>0$, proves

   $$
   \Pi_{2m}(h_bF_{a,2m}^{2})
   =(-1)^bF_{a,m}(1)^2+
     2f_m(a)\Pi_m(h_bF_{a,m}V_{a,m,m}).
   $$

   The source derives the required degree bound from the displayed
   finite sum; it does not assume the desired reconstruction or scalar
   identity as a premise.

The finite fractions use totalized field division. Their algebraic split
is valid even when a displayed denominator is zero, but interpreting
them as coefficients of $(1-2X)^{-a}$ requires the relevant factorial
denominators to be nonzero. In the intended prime-field application,
$2m<p$ gives that valid range. The source does not assert an unrestricted
characteristic-$p$ binomial series. The general polynomial tail theorem
itself needs no field or denominator assumption.

For the [dyadic selector](dyadic-selector-shared-tail.md), ordinary
binomial covariance identifies the left side of statement 7 with
$S_{2m}(2a-b)$. That parent-series identification is separate from the
checked finite multiplied-square contraction. The ordinary argument also
shows that the correct bit's $f_m(a)$ yields a proper gcd, while the wrong
bit's boundary coefficient is a unit on a separating state. Those CRT
and acquisition claims are not added to this module.

The remaining tail is an actual triangular query
$\Pi_m(UV)=\sum_{i+j<m}u_iv_j$, not a product of two marginal prefix
values. Its two bit variants can be evaluated in $O(m)$ ring operations
once both coefficient lists are generated, by prefix-summing one list.
Neither this baseline nor the paired-tail identity proves polynomial
work in the input bitlength. The closed hypergeometric formula for the
paired boundary coefficient, cancellation in a polynomial ring before
specialization, recurrence acquisition and total-chain cost remain
ordinary.

The final seven statements and unchanged 214-module registered umbrella
passed in session `1919`. All seven axiom reports use only
`propext`, `Classical.choice` and `Quot.sound`; there were no warnings,
numerical observations, producer calls or fresh dependency builds.

After registration, the 215-module umbrella passed in session `71407`.
The checked source SHA-256 is
`364e5ca8fc25a0011ab1b26a05594d27bee56dbbf172c816bad6faf7971c06b8`.
