# A complete reducible-parameter selector for prime helpers

The explicit prime-helper family admits an exhaustive scalar parameter
test at a fixed linear helper count. For even $s\ge2$ and exactly
$h=3s/2$ prescribed positive integer helper labels, every reducible completion occurs
at at most one rational parameter. That parameter is acquired by
polynomial coefficient operations; integrality, the modular-root
condition and actual factorization then give a complete test.
The acquired component-helper rank bound makes every selected factor
useful for relation readout. The subsequent
[complete classification](boundary-helper-factor-geometry.md) proves
that this constant-interpolant family is in fact irreducible for
every integer parameter, so its reducible-candidate event is empty.
The identities below also hold in the
[nonconstant-interpolant extension](boundary-helper-source-design.md),
whose reducible input is now excluded by the more general
[component target count](component-unit-seed-count.md).

The [Lean companion](prime-helper-selector-formalization.md)
checks the factor expansion, quotient cancellation, affine remainder,
high-coefficient consequences and explicit rational candidate.
The source-specific degree and sign arguments, helper rank,
arithmetic acquisition and bit costs remain ordinary proofs.

For $h>3s/2$, the same elementary argument proves that all completions
are irreducible. This is a statement about this particular family,
not a general obstruction to helper constructions or factoring.

## 1. Literal family and its input costs

Let $N=pq\ge5$ for distinct odd primes. Supply even $s\ge2$, distinct
integers $C_i\ge2$ whose residues are units modulo $N$, and distinct
positive integers $\ell_1,\ldots,\ell_h$. Prime labels are optional. Put

$$
 k_i(Y)=Y^2+C_iY-1,\qquad H(Y)=\prod_{i=1}^s k_i(Y),
 \qquad B(Y)=Y\prod_{j=1}^h(Y+N\ell_j),\qquad b=h+1.
$$

The supplied seed law retains independent uniform private roots of
$R_i=C_i\pmod N$, conditional on the complete past and current public
data. It may be any acquired source with this law; the component
argument does not require the interleaved source's additional gaps.
All coefficient and helper choices below are public.

Consider every integer parameter in

$$
                  F_t(Y)=1+B(Y)H(Y)(Y+t),\qquad
                  D=\deg F_t=2s+h+2.
$$

This is the zero-exponent specialization of the
[existing helper interpolation](cross-model-relation-acquisition.md).
It is monic, has constant one, has $F_t(-N\ell_j)=1$, and has
$F_t\bmod k_i=1$. Its public root condition is exactly

$$
                  t\equiv t_0:=-1-H(1)^{-1}\pmod N,
$$

because $B(1)\equiv1\pmod N$ and $H(1)=\prod_iC_i$ is a unit.
There is no assumption that a candidate parameter is uniform in this
progression.

Polynomial multiplication, monic remainder division and rational
linear algebra have polynomial bit cost in the complete input.
For coefficient bits $L$ and label bits $L_\ell$, this family's
coefficient bits, before inserting a parameter, are
$O(s(L+1)+h(n+L_\ell+1))$, where $n=\mathrm{bitlength}(N)$.
The explicit choice $\ell_j=j$ acquires the labels without a prime
search. If a prime-indexed variant is desired, supplied prime labels
can be checked by primality testing; generating them by a sieve
separately charges its numerical cutoff. Every proof below uses only
positive distinct labels and helper-center spacing at least $N\ge5$.

## 2. Every component has the same helper values

Let $f\in\mathbb Z[Y]$ be a monic irreducible factor of $F_t$.
Evaluating the full monic integer factorization at zero and at
$-N\ell_j$ shows that each $f$ takes a value in $\{1,-1\}$ at
every such node. Polynomial evaluation gives

$$
                     N\ell_j\mid f(-N\ell_j)-f(0).
$$

Since $N\ell_j>2$, these two signs are equal. Writing
$\epsilon=f(0)\in\{1,-1\}$, successive monic division gives

$$
                         f=\epsilon+B U,
                         \qquad U\in\mathbb Z[Y]\text{ monic}.
$$

The quotient is nonzero because $f$ is nonconstant. In particular
$\deg f\ge b$. This proof applies to every occurrence of a repeated
factor as well.

If $h>2s$, then $D<2b$, so $F_t$ is irreducible for every $t$.
For $s\le h\le2s$, one has $D<3b$. Thus any reducible $F_t$ has
exactly two irreducible factors, counted with multiplicity. Their
constant terms multiply to one, so they have the same sign:

$$
        F_t=(\epsilon+B U)(\epsilon+B V),\qquad
        U,V\in\mathbb Z[Y]\text{ monic},\qquad
        \deg U+\deg V=d:=2s-h.
$$

Comparison after canceling the nonzero polynomial $B$ gives the
literal lower-degree identity

$$
                     H(Y)(Y+t)=\epsilon(U+V)+B UV.
$$

Neither squarefreeness nor a generic factorization hypothesis is
used.

## 3. The affine remainder test and its exact exceptional case

Assume $s+1\le h\le2s$, so $d+1<b$. Acquire

$$
                    R=\mathrm{rem}_B H,\qquad
                    S=\mathrm{rem}_B(YH).
$$

Since $\deg(U+V)\le d$, the factor-quotient identity forces every
coefficient above degree $d$ in $S+tR$ to vanish:

$$
                  [Y^j]S+t[Y^j]R=0
                      \qquad(d+1\le j\le b-1).
$$

These are actual integer affine equations in one parameter. A
nonzero constant equation proves that no reducible parameter exists.
Otherwise a nonzero slope acquires the only possible rational value
of $t$; all equations, integer membership and $t\equiv t_0\pmod N$
are then checked exactly.

The system is identically zero as a polynomial system in $t$ if
and only if

$$
                            \deg R\le d-1.
$$

Indeed, zero slopes give $\deg R\le d$. Since $d+1<b$,
$S=YR$ in that case. Its high coefficients vanish exactly when
$\deg R\le d-1$. If $d=0$, this would say $R=0$, impossible
because $B(0)=0$ and $R(0)=H(0)=1$. The remainder-degree condition
is an acquired polynomial test; outside the range proved below it
cannot silently be discarded.

## 4. Positive roots exclude degeneracy at the boundary

For a nonzero real polynomial $T$, let $v(T)$ be the number of
coefficient sign variations after zero coefficients are omitted.
Multiplication by $Y+a$, $a>0$, cannot increase $v(T)$.
Writing $T=\sum_i q_iY^i$, the new coefficients are
$r_i=a q_i+q_{i-1}$, with missing coefficients zero. Each nonzero
$r_i$ has the sign of at least one of $q_i,q_{i-1}$. Choose such
an index in $\{i-1,i\}$. As $i$ increases, the chosen indices
are nondecreasing, and opposite signs force distinct indices.
Thus the output sign sequence embeds in the input sign sequence
with only same-sign repetitions, proving the claim. Multiplication
by $Y$ only adds a zero coefficient. Applying this successively proves

$$
                             v(BT)\le v(T).
$$

Changing only the lowest $q$ coefficients adds at most $q$ sign
variations. These observations are used with Descartes' rule,
which bounds positive real roots, counted with multiplicity, by
the coefficient variations.

The polynomial $H$ has exactly $s$ distinct positive roots: each
$k_i$ has the root
$(\sqrt{C_i^2+4}-C_i)/2\in(0,1)$, strictly decreasing with $C_i$.
Consequently $v(H)\ge s$.

Suppose $3s/2\le h\le2s$ and the affine coefficient system were
identically zero. The case $d=0$ was already excluded. Otherwise
monic division and the remainder-degree condition give

$$
                    H=BQ+R,\qquad
                    \deg Q=d-1,\quad\deg R\le d-1.
$$

The highest coefficient is nonzero, so the variation bound, followed
by changing the lowest $d$ coefficients, gives

$$
                         v(H)\le(d-1)+d=2d-1<s,
$$

a contradiction. Thus the high-coefficient system is nonzero
throughout this range. In particular at

$$
                              h=3s/2
$$

there is at most one rational candidate for a reducible completion.

There is a stronger conclusion above this boundary. For
$3s/2+1\le h\le2s$, a reducible completion would satisfy the
factor-quotient identity.
Its right side has at most

$$
                         v(BUV)+(d+1)\le2d+1<s
$$

sign variations. Its left side has at least the $s$ positive roots
of $H$, which is impossible. Combined with the component-degree
argument for $h>2s$, every $h>3s/2$ gives irreducibility for all
integer parameters. This does not use the modular-root condition.

## 5. Complete boundary algorithm and actual component readout

Use $h=3s/2$. Compute $R,S$ and solve the affine coefficient system.
If the equations are inconsistent, or their candidate is not an
integer congruent to $t_0$ modulo $N$, this helper family contains no reducible
completion with the required modular root. Otherwise construct
that single $F_t$ and factor it over $\mathbb Q$.

If it is irreducible, the reducible family is empty. If it is
reducible, the algorithm has acquired its entire monic factorization,
including multiplicities. This rational factorization has polynomial
bit cost in the expanded polynomial. The candidate $t$ is a ratio
of two acquired coefficients, so its numerator and denominator
have polynomial input bit lengths. There is no height scan or
enumeration of possible integer parameters.

Compute $\gcd(f(1),N)$ for the acquired factors. A proper gcd is
already a factor of $N$. If none is proper, some factor has
$f(1)=0\pmod N$, because their product does and unit values
cannot have zero product. Select such an irreducible component.
The component has all $s$ seed units and the $b=h+1$ helper
candidates: full seed resultants are one, and its values at the
linear helper nodes are $\epsilon\in\{1,-1\}$.

The [component helper-rank argument](prime-helper-relation-acquisition.md)
is stronger than merely testing a favorable signature here. For
$f=\epsilon+B U$ with $u=\deg U>0$, it proves that the helper
free rank is at least $b-u$. For $u=0$ it is at least $b-1$.
Its proof uses actual real embeddings near the separated helper
centers and a strictly diagonally dominant matrix of helper
logarithms; the bound does not assume all supplied helpers are
independent.

Since the free unit rank of a degree-$b+u$ component is at most
$b+u-1$, its projected seed-relation rank is at least

$$
                 s+1-2u\quad(u>0),\qquad s\quad(u=0).
$$

At $h=3s/2$, the two quotient degrees sum to $d=s/2$, so every
component has $u\le s/2$ and supplies at least one actual seed
relation. Exact multiplicative-relation computation acquires one
with nonzero seed projection. The
[2-primary readout](two-primary-relation-readout.md) then applies;
there is no additional signature or helper-rank rejection for this
selected component. The smaller quotient degree gives the stronger
rank bound at least $s/2+1$, but that component need not itself
contain the modular root. No such selection is assumed.

All source, parameter and component decisions precede private
readout. Thus the complete original root-fiber law is retained.
The [subsequent irreducibility proof](boundary-helper-factor-geometry.md)
shows that this exact constant-interpolant event is empty, for all
integer parameters and all stated sources. A frequency estimate is
therefore no longer sought for it. The later component target count
also excludes the nonconstant-interpolant extension at its stated
degree and helper count. The generic component-rank theorem remains.

## 6. A cheap necessary modular filter

At the boundary write $s=2k$, so $h=3k$, $d=k$ and $b=3k+1$.
Write $H_j=[Y^j]H$. Since $B\equiv Y^{3k+1}\pmod N$, the affine
coefficient system implies

$$
                         H_{j-1}+tH_j\equiv0\pmod N
                         \quad(k+1\le j\le3k).
$$

Each quadratic obeys $Y^2k_i(-1/Y)=-k_i(Y)$; even $s$ gives
$H_j=(-1)^jH_{4k-j}$. Pairing index $j$ in these modular equations with
$4k-j+1$ therefore gives both
$H_{j-1}+tH_j=0$ and $H_j-tH_{j-1}=0$ modulo $N$.
Consequently

$$
                        (1+t^2)H_j\equiv0\pmod N
                        \quad(k\le j\le3k).
$$

Compute $g=\gcd(N,H_k,H_{k+1},\ldots,H_{3k})$. A proper $g$
is a factor exit. If $g=N$, the middle coefficients are all zero
modulo $N$ and this filter makes no further claim. If $g=1$,
an acquired integer Bezout combination forces $t^2\equiv-1$.
Using the required root residue $t_0=-1-H(1)^{-1}$, a necessary
condition is then

$$
                      2H(1)^2+2H(1)+1\equiv0\pmod N.
$$

Failure of the last scalar congruence excludes the whole boundary reducible family for
this supplied source. The filter is polynomial and makes no
assumption that one middle coefficient is a unit, that the
candidate parameter is random, or that the zero-middle branch is
rare. It is necessary, not sufficient for the integer factorization
event in Section 5.
