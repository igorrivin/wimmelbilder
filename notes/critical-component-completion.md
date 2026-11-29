# Acquiring every critical completion and testing its field components

The [two-supported source](two-supported-exponent-source.md) already
acquires an entire bounded family of integral exponent tuples, and the
[closed positivity interval](no-real-completion-interval.md) acquires
all their globally nonnegative completion lifts. A finite additional search is
available without a new parameter-height guess: acquire every integer
parameter at which the completed polynomial has a repeated factor,
then factor that actual polynomial and test its field components.

This is a complete polynomial-cost search of the critical parameters.
It includes possible eligible components outside the nonnegative family.
It does not search arbitrary noncritical parameters, and it does not
prove that either acquired family is nonempty at a useful rate.

The later [component-degree theorem](two-supported-component-degree.md)
proves that every actual two-supported completion is squarefree for
$s\ge6$, for all signed exponent triples and integer parameters.
Thus the algorithm below returns an empty critical list for that source
in this range. Its generic resultant construction remains valid.
The later affine selector acquires noncritical reducible parameters;
with even $s$, that search has no unresolved exceptional pencil.

## 1. The actual input family

Use the notation and public data of the two-supported source, with
$N=pq$ a product of distinct odd primes and $s\ge3$. Its distinct
positive integers $C_i\ge2$ are units modulo $N$. Put

$$
 k_i(Y)=Y^2+C_iY-1,\qquad
 H(Y)=\prod_{i=1}^s k_i(Y),\qquad J(Y)=YH(Y),\qquad q=2s+1.
$$

For a supplied acquired exponent tuple $e$, the integral representative
$P_e$ has degree at most $2s=q-1$, value one at zero, and remainders

$$
                       P_e(y_i)=y_i^{2e_i}
$$

at each quadratic root. Negative exponents are legitimate here because
$y_i^{-1}=y_i+C_i$; the source acquires the required integral inverses.
The polynomial $J$ is monic, squarefree and totally real, and $P_e$
does not vanish at any root of $J$.

The already acquired residue

$$
            t_e=-1-P_e(1)J(1)^{-1}\pmod N
$$

gives the actual monic completions

$$
 F_{e,t}(Y)=(Y+t)J(Y)+P_e(Y),\qquad t\equiv t_e\pmod N.
$$

Every such polynomial has degree $2s+2$, constant term one, public
root at one modulo $N$, and unit resultants with the seed quadratics.
These facts do not require its roots to be nonreal or simple.

## 2. A finite exact list of all critical parameters

Form the literal integer polynomial

$$
                W_e=J^2+P_e'J-P_eJ'
$$

and the parameter polynomial

$$
        R_e(T)=\mathrm{Res}_Y\bigl(W_e(Y),(Y+T)J(Y)+P_e(Y)\bigr).
$$

The polynomial $W_e$ is monic of degree $2q$. At a root $z$ of
$J$, it has value $-P_e(z)J'(z)\ne0$, so
$\gcd(W_e,J)=1$. Consequently $R_e$ has degree exactly $2q$,
with nonzero leading coefficient $\mathrm{Res}(W_e,J)$.

The identity

$$
                     JF_{e,t}'-J'F_{e,t}=W_e
$$

shows that

$$
 R_e(t)=0
 \quad\Longleftrightarrow\quad
 F_{e,t}\text{ has a repeated complex root}.
$$

For the reverse implication from a common root of $W_e,F_{e,t}$,
$J$ cannot vanish there, since $J$ and $P_e$ are coprime. The
displayed identity therefore forces $F_{e,t}'$ to vanish as well.
This is the same exact critical polynomial used by the signature
selector; it is not an estimate of where repeated roots might occur.

Factor $R_e$ over $\mathbb Q$, take its linear factors, and retain
exactly their integer roots congruent to $t_e$ modulo $N$. This
acquires every integer critical parameter and no others. There are
at most $2q=4s+2$ distinct parameters. Polynomial rational
factorization, as used in the
[factor-or-field extraction proof](factor-or-field-extraction.md),
is polynomial in the degree and coefficient bit length. Repeated
factors of $R_e$ cause no difficulty.

The resultant construction has polynomial coefficient bit length in
the expanded $J,P_e$. A Cauchy bound for the nonzero integer
polynomial $R_e$ bounds the bit length of each integer root
polynomially in those same data. Thus expanding $F_{e,t}$ at any
listed parameter remains polynomial work. No scan through the
numerical parameter interval and no numerical experiment is used.

## 3. Exact component tests, including repeated factors

At each listed parameter factor the actual monic integer polynomial

$$
                       F_{e,t}=\prod_j f_j^{m_j}
$$

into distinct monic irreducible factors over $\mathbb Q$. Their
coefficients are integral. The degree and coefficient bounds make
this another polynomial-cost rational factorization.

For every $i$, $\mathrm{Res}(F_{e,t},k_i)=1$. By multiplicativity,
each integer $\mathrm{Res}(f_j,k_i)$ is therefore $1$ or $-1$,
even when $m_j>1$. Also $F_{e,t}(0)=1$ forces every
$f_j(0)=\pm1$. Thus, in every field
$K_j=\mathbb Q[Y]/f_j$, all seed values $k_i(\alpha_j)$ and
the coordinate $\alpha_j$ are actual global units. Their inverses
in the integral power-basis order can be acquired by adjugates;
there is no denominator specialization gate.

Compute $\gcd(f_j(1),N)$ for every factor. A proper gcd is a
factor of $N$. Otherwise every gcd is either one or $N$; since
$F_{e,t}(1)\equiv0\pmod N$, at least one is $N$. A factor
with gcd $N$ supplies the actual order map $\alpha_j\mapsto1$
modulo $N$, preserving every public seed image.

Use exact real-root counting to acquire $r_j$, the number of real
embeddings of $K_j$, and retain a full-root factor only if

$$
                              d_j+r_j\le2s+2,
                  \qquad d_j=\deg f_j.
$$

The helper rank is exactly one in every component. Indeed, if
$\alpha_j$ were torsion, each conjugate $\zeta$ would lie on
the unit circle, and

$$
 |k_i(\zeta)|=|C_i+\zeta-\zeta^{-1}|\ge C_i\ge2.
$$

The absolute norm of the global unit $k_i(\alpha_j)$ would then
exceed one. This contradiction does not use the real-root count of
$F_{e,t}$.

The displayed component condition consequently makes the ordinary
[one-helper readout](kernel-unit-rank-readout.md) applicable. If
there is no proper gcd and no eligible full-root factor, reject
this parameter. Testing every listed factor means the rule does
not miss a proper factor or an eligible full-root component at any
critical parameter. It makes no assertion about components at
other parameters.

A stronger sufficient case is any globally nonnegative completion.
If an irreducible factor has a real root, nonnegativity forces its
multiplicity in $F_{e,t}$ to be even. Consequently
$d_j\le s+1$ and $d_j+r_j\le2d_j\le2s+2$. If the factor
has no real roots, its condition follows directly from
$d_j+r_j=d_j\le2s+2$. Thus every component of a nonnegative
completion is eligible. This includes boundary and singleton
parameters of the [closed positivity interval](no-real-completion-interval.md),
when acquired by that separate exact procedure. A nonnegative
completion with a real root is critical and is therefore included
in the finite list here.

A perfect-square completion $F_{e,t}=A(Y)^2$ is a special case:
every factor then has degree at most $s+1$. These are sufficient
component tests, not existence claims. In fact the
[square obstruction](two-supported-square-obstruction.md) excludes
perfect squares for this particular source when $s\ge6$, without
excluding other critical or nonnegative completions.

## 4. Complete cost, source law and exact admission event

For the acquired family
$e=b\mathbf1+\kappa_1e_1+\kappa_2e_2$ with
$|b|,|\kappa_1|,|\kappa_2|\le E_*$, repeat the critical search
for all $(2E_*+1)^3$ labels. There are at most
$(4s+2)(2E_*+1)^3$ listed parameter-label pairs before deduplication.
All expanded exponents, resultants, roots and factorization inputs
have polynomial degree and coefficient bit length in $n,s,E_*$.
The full source and this added search therefore have polynomial
expected work in those numerical parameters.

All decisions use public square images and public coins only. In
particular no saved root is consulted to choose a triple, a critical
parameter or a component. Conditional on this public transcript,
the saved roots retain the full independent fibers supplied by the
source. Uniform selection among critical parameters is unnecessary:
any public selection of an accepted parameter and field is compatible
with the readout law.

The acquired admission event can now be enlarged to the union of:

* a proper-factor exit during the source or component tests;
* a nonempty acquired closed nonnegative completion family;
* an eligible full-root component at an acquired critical parameter.

All three alternatives have an actual paid selection procedure.
For polynomial $s,E_*$, a uniform history-conditional lower bound
$n^{-g(n)}$ for this union would give
$n^{g(n)+O(1)}$ expected whole work through the polynomial one-helper
readout. The critical search itself proves no such lower bound.
For this actual source, $s\ge12$ and $0\le b\le s+1$ make the
second alternative [identically empty](two-supported-nonnegative-obstruction.md),
for every integer exceptional pair. The separate component-degree
theorem also makes the third alternative empty for $s\ge6$, even
outside that common-shift range. These empty events cannot supply
a positive admission rate. The acquired noncritical affine selector
is the subsequent source-specific continuation.

Arbitrary noncritical component admission remains outside this
finite exhaustive extension, and no smaller recursive parameter is
supplied by it.

The resultant identity, integer-root acquisition, component extraction,
source-law argument and cost bounds here are ordinary mathematics.
This note adds no Lean claim or numerical validation.
