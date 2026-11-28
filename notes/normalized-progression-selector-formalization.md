# Checked normalized progression selector

[NormalizedProgressionSelector.lean](../formalization/Wimmelbilder/NormalizedProgressionSelector.lean)
constructs actual finite Lagrange cofactors and checks their normalization,
quotient-index values and progression-child consequences. The statements
are over a field with an explicitly injective finite grid. They do not
assume a selector oracle or its desired evaluations.

For a finite index set $S$, distinct field nodes $v_i$, and $i\in S$, define

$$
C_i(X)=\prod_{j\in S\setminus\{i\}}(X-v_j),\qquad
L_i(X)=\left(\prod_{j\in S\setminus\{i\}}(v_i-v_j)\right)^{-1}C_i(X).
$$

These are the actual polynomial definitions in the module. Node
injectivity proves every denominator nonzero. Six public statements give:

1. $L_i(v_j)=[i=j]$ for nodes in $S$. The proof evaluates the actual
   cofactor product: the matching denominator cancels, while every
   nonmatching cofactor contains the zero factor $v_j-v_j$.
2. For nonempty $S$, $\sum_{i\in S}L_i(X)=1$ as a polynomial, hence at
   every field argument. A self-contained auxiliary proof derives
   divisibility by $X-a$ from polynomial evaluation, bounds the number
   of distinct roots of a nonzero polynomial, and applies the degree
   bound $\deg L_i\le |S|-1$. No interpolation identity is supplied as
   a premise, and no new mathlib dependency is built.
3. On the grid $S=\{0,\ldots,\ell-1\}$, $v_i=-i$, the actual polynomial

   $$
   H_{\ell,d}(X)=-\sum_{i<\ell}\lfloor i/d\rfloor L_i(X)
   $$

   satisfies $H_{\ell,d}(-i)=-\lfloor i/d\rfloor$ for every $i<\ell$.
   The formal definition also permits $d=0$, using natural division's
   convention; the child theorem requires $d>0$.
4. If $i<dm$, $a+i=0$ and the grid of length $dm$ is injective, let
   $z=H_{dm,d}(a)$. Then the two actual products vanish:

   $$
   Q_d(a-dz)=0,\qquad Q_m(z)=0,\qquad
   Q_k(x)=\prod_{j<k}(x+j).
   $$

   The proof supplies the concrete zero-factor witnesses $i\bmod d$
   and $\lfloor i/d\rfloor$, proves their ranges, and uses the division
   identity $i=(i\bmod d)+d\lfloor i/d\rfloor$.
5. At the binary grid roots,
   $-i-2H_{2m,2}(-i)=-(i\bmod2)$.
6. Consequently the actual selector polynomial obeys

   $$
   1+2(-i)-4H_{2m,2}(-i)=(-1)^i.
   $$

The child products use the definition from
[ProgressionPrefixBlocks.lean](../formalization/Wimmelbilder/ProgressionPrefixBlocks.lean).
The imported
[ProgressionCofactorChildren.lean](../formalization/Wimmelbilder/ProgressionCofactorChildren.lean)
also proves that a nonzero parent in a prime-field component prevents
both children from vanishing there. Together these results support the
ordinary CRT argument, but the new module does not itself state a
composite-ring gcd algorithm.

For the intended prime component, $\ell<p$ ensures that the negative
integer grid is injective in $\mathbb F_p$. The specialized denominator
equals $(-1)^i i!(\ell-1-i)!$. Its factorial expression and the extension
of the global normalization identity to commutative rings with unit
differences remain ordinary here: the checked theorem uses the actual
product of differences over a field.

The [binary descent](binary-digit-selector-descent.md) further identifies
$H_{\ell,2}(a)=(1+2a-S_\ell(a))/4$ with the geometric-weight truncated
binomial sum. That Newton/binomial identity, its initialized matrix
recurrence, public sign/gcd tests, acquisition costs and whole-chain
expected-cost argument remain ordinary. In particular, a constant
leading coordinate and a verified root value do not establish a fast
algorithm for acquiring that value. No degree lower bound or complexity
claim is added by this module.

The final source and unchanged 213-module registered umbrella passed
in session `31163`,
with six standard axiom reports (`propext`, `Classical.choice`,
`Quot.sound`) and no warnings. After registration, the 214-module
umbrella passed in session `37949`. The checked source SHA-256 is
`306c10c3e426f43eae6a451ed5cbee19de6b06cdbe2cf196f1c8c859cba7c23a`.
No numerical observation, producer call or fresh dependency build was
performed.
