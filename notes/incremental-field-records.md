# Incremental acquisition of factored values in one final field

This is a working construction, not a complete factoring bound. It
extends a list of exact integer values without discarding their
factorizations. The defining polynomial changes at an extension;
after the last extension, all retained values are norms in one
irreducible monic field. Algebraic roots or ideal certificates computed
in an earlier field are not transported by this operation.

The construction uses an arbitrary complete integer factorer $`A`$.
Its new factoring operands are controlled by the denominator of the
new point and its determinants with earlier points. No smoothness
search in an arithmetic progression is performed.

## 1. Inputs and initial polynomial

Let $`N`$ be odd, and let $`E=(r_0,Q)`$ be primitive with $`Q>0`$ a verified
unit modulo $`N`$. Put $`G(X,Y)=QX-r_0Y`$. Supply distinct primitive
positive points $`P_i=(a_i,b_i)`$, $`1\le i\le m`$, and a degree
$`d\ge m+2`$. Require

$$
0\lt b_i\lt N,\qquad 0\lt |G(P_i)|\lt N,\qquad
0\lt |D_{ij}|\lt N,\qquad D_{ij}=b_i a_j-a_i b_j.
$$

Test the gcd with $`N`$ of every $`b_i,G(P_i),D_{ij}`$. A nonunit gcd
is a proper factor by these strict size bounds. On the remaining
branch all these quantities are units. The construction does not
need their complete factorizations.

Supply a monic irreducible polynomial $`h_d\in\mathbb F_2[T]`$ of
degree $`d`$. In the executable application, choose $`d`$ to be a power
of two and acquire it by the
[explicit binary-field construction](explicit-binary-field-polynomials.md).
Rounding a desired degree up to a power of two changes it by less
than a factor of two. Lift its
coefficients to zero or one and homogenize. Change the coefficient
of $`Y^d`$ by $`2k`$, with $`0\le k\lt N`$, to impose $`F(E)=0\pmod N`$.
This is one linear congruence with unit coefficient $`2Q^d`$.

The resulting integer form is monic in $`X`$, has degree $`d`$, and
still reduces to $`h_d`$ modulo two. Consequently $`F(T,1)`$ is
irreducible over $`\mathbb Q`$. Every primitive integer point has
odd $`F`$-value: when its denominator is odd this follows from the
absence of a root of $`h_d`$ in $`\mathbb F_2`$, and otherwise from
the leading coefficient one.

## 2. One actual extension

Suppose $`r`$ points and their exact values have already been retained,
where $`0\le r\lt m`$. At the next point $`P=(a,b)`$ define

$$
L(X,Y)=\prod_{i=1}^r(b_iX-a_iY),\qquad
\ell=L(P)=\prod_{i=1}^r D_{i,r+1},\qquad
e=d-r-1\ge1.
$$

An empty product is one. Extended gcd gives integer linear forms
$`U_P,U_E`$ with $`U_P(P)=U_E(E)=1`$. Let $`L_P=bX-aY`$, and compute

$$
k=[U_P(E)^eG(P)^{-1}]_N,\qquad
S=U_P^e+kL_PU_E^{e-1}.
$$

The two evaluations are literal:

$$
S(P)=1,\qquad S(E)=U_P(E)^e-kG(P)=0\pmod N.
$$

Choose $`v`$ as the least positive representative of $`F(P)`$ modulo
$`2|b\ell|`$. It is odd and strictly less than $`2|b\ell|`$.
Test $`\gcd(v,N)`$. A proper gcd is a factor exit. If the gcd is
$`N`$, replace $`v`$ by $`v+2|b\ell|`$ and test again. Both representatives
cannot be divisible by $`N`$, because $`2b\ell`$ is a unit modulo $`N`$.
Thus this gives a proper factor or an odd unit target satisfying

$$
0\lt v\lt 4|b\ell|,\qquad v-F(P)\in2b\ell\mathbb Z.
$$

Acquire the complete factorization of this actual integer $`v`$ by
calling $`A`$. Set

$$
t=\frac{v-F(P)}{2b\ell}\in\mathbb Z,
\qquad F_{\rm new}=F+2tLYS.
$$

This update has degree $`d`$. Its factor $`Y`$ preserves the monic
coefficient. Its factor $`L`$ preserves every earlier value exactly.
The factor two preserves reduction modulo two, and $`S(E)=0\pmod N`$
preserves the public root. At the new point,

$$
F_{\rm new}(P)=F(P)+2t\ell b=v.
$$

No previously acquired integer value needs another factorer call.
The polynomial coefficients are computed by integer arithmetic;
there is no acceptance test against a coefficient window.

## 3. A simple public root in the final field

After all $`m`$ extensions, put $`L_m=\prod_{i=1}^m(b_iX-a_iY)`$.
Use one final correction

$$
\widetilde F=F+2cG L_mY^{d-m-1},\qquad 0\le c\lt N.
$$

The positive exponent of $`Y`$ preserves monicity. The correction
preserves all values, reduction modulo two, and $`F(E)=0\pmod N`$.
Write $`x_0=r_0/Q\pmod N`$ and $`f(T)=F(T,1)`$. The derivative changes by

$$
\widetilde f'(x_0)-f'(x_0)=2cQ L_m(x_0,1).
$$

Every factor $`b_ix_0-a_i=-G(P_i)/Q`$ is a unit. Hence one linear
congruence chooses $`c`$ making $`\widetilde f'(x_0)=1\pmod N`$.
All claimed gates are therefore acquired, rather than assumed after
the field has been constructed.

Let $`K=\mathbb Q[T]/(\widetilde f)`$ and let $`\alpha`$ be the image of
$`T`$. The retained values are the actual norms

$$
\operatorname{Nm}_{K/\mathbb Q}(a_i-b_i\alpha)
=\widetilde F(a_i,b_i)=v_i.
$$

There is no leading-coefficient factorization to acquire. The monic
order has the public evaluation $`\alpha\mapsto x_0\pmod N`$, and the
derivative has a supplied inverse. All choices and factor lists are
public, so the construction preserves any previously supplied private
root fibers conditional on those public inputs.

## 4. Expanded height and child sizes

Suppose $`|a_i|,b_i\le V`$, $`|r_0|,Q\le M`$, with $`V,M\ge1`$.
Choose the extended-gcd linear forms with coefficient absolute values
at most $`V`$ and $`M`$, respectively. Put $`Z=2\max(V,M)`$ and
$`H=\|F\|_1\ge1`$. Then

$$
\|L\|_1\le(2V)^r,\qquad
\|S\|_1\le(N+1)Z^e,\qquad
2|t|\lt 4+HV^d.
$$

In particular the safe one-step bound

$$
\|F_{\rm new}\|_1\le6H(N+1)(VZ)^d
$$

gives polynomial coefficient bit length throughout at most $`m\le d`$
steps. The final derivative correction has coefficient norm at most
$`4NM(2V)^m`$, so it has the same written-size property. The initial
coefficient norm is at most $`d+2N+1`$.

If $`|D_{ij}|\le\Delta`$, the new factoring operands satisfy

$$
\operatorname{bitlength}(v_i)
\le3+\lceil\log_2V\rceil+(i-1)\lceil\log_2\max(2,\Delta)\rceil.
$$

Thus, conditional on an already acquired point batch, total mean work
is polynomial in its expanded input and output size, plus
$`m\overline T_A(s)`$, where $`s`$ is the displayed bound at $`i=m`$.
Condition immediately before each call to $`A`$; its operand is then a
fixed integer. This accounts for adaptive target choices without an
independence assumption on running time and output.

## 5. Acquiring the batch at the smaller-input endpoint

Use the rational phase of the
[uniform planted-point construction](planted-point-exponent-transfer.md),
with its odd shape parameter $`d_0`$, known top parent
$`p\in(Y_0,2Y_0]`$, and finite integer guards. Keep one environment
$`E=(r_0,Q)`$ for the whole batch. Its actual padded geometric proposal
gives equal raw mass to every admissible lattice point. On the
proved common good-environment event, the eligible proportion is
at least $`\delta_0=c/\log B`$, for a fixed positive constant $`c`$.

The geometric parallelogram contains at least $`V^2/(256p)`$ lattice
points once $`V\ge32p`$ and $`V\ge8`$. These are eventual guards at
the endpoint scale. The padded proposal universe is at least this
large. Impose also the executable guards

$$
m\le n^2,\qquad 512pm n^2\le V^2.
$$

Eventually $`\delta_0\ge n^{-2}`$, with a threshold independent of
$`m`$. Hence the eligible set $`\mathcal E`$ has cardinality at least
$`V^2/(256pn^2)\ge2m`$ on a good environment. Every fixed
polylogarithmic batch size eventually satisfies both guards.

At stage $`i`$, reject any previously retained point and allow at most
$`n^3`$ completed geometric proposals. Test rational eligibility using
the complete factorer calls from the endpoint source. If any stage
exhausts its cap, restart the entire environment. On a good environment,
after $`i-1\lt m`$ distinct points the probability of another eligible point
is at least $`1/(2n^2)`$. Thus the probability that any cap expires is
at most

$$
m\exp(-n/2)\le n^2\exp(-n/2)=o(1).
$$

No membership test for the good-environment event is used. Bad
environments still cost at most $`mn^3`$ complete predicate calls.
Since the good event has probability $`1-o(1)`$, one outer epoch returns
a factor or a distinct batch with probability bounded below by a
positive constant. All its factorer operands have at most

$$
s_0(n)=8192\lceil\sqrt{n\,\operatorname{bitlength}(n)}\rceil
$$

bits. This charges rejected proposals and failed environments.
The endpoint source's finite fallback and persistent trial-division
counter cover the finitely many exceptional sizes with the same
asymptotic mean-work interpretation. The guard $`m\le n^2`$ leaves
only finitely many pairs $`(n,m)`$ at those sizes, so this does not
hide a separate uncontrolled threshold for each batch length.

In the unpreempted experiment, for fixed environment the returned
ordered batch is uniform without replacement in $`\mathcal E`$.
The finite caps do not change that statement: their completion
probabilities depend only on $`|\mathcal E|`$ and the stage number.
Actual proper-factor exits are coupled successes. The nonfactor
posterior is not asserted to have a new uniform environment law.

The rational source already has $`MV\lt N`$ and $`V^2\lt N`$ eventually.
Consequently every new denominator, nonzero determinant and rational
value satisfies the strict size gates of Section 1. Their gcd tests
return a factor or acquire the required units. These tests do not
introduce an unpriced rejection event.

The final field degree may independently be the least power of two
at least $`m+2`$, so $`m+2\le d\lt 2(m+2)`$. The parameter $`d_0`$ controls
only the rational point geometry and eligibility proof. None of its
field polynomial, coefficient law or odd-degree signature is reused.
The compiler needs only $`d\ge m+2`$, so there is no requirement
$`d\ge d_0`$.

## 6. Uniform component bound and staged use

The elementary bound $`|D_{ij}|\le2V^2`$ already suffices for a
polylogarithmic number of records. At a source scale with

$$
\log V=O(n/d_0),\qquad
d_0\asymp\sqrt{n/\log n},\qquad m=(\log n)^{O(1)},
$$

the new norm operands have $`s=n^{1/2+o(1)}`$ bits. No angular
conditioning is needed for this conclusion or for Section 5's batch.
The
[angular batch source](angular-cluster-point-source.md) can improve
the bound when a larger list needs its sharper determinants.
Combining the batch and compiler gives, for a fixed constant $`C_1`$,

$$
\mathbb E W_{\rm records}^{A}(n,m)
\le P(n,m)\left(1+\overline T_A\left(
 C_1(m+1)\lceil\sqrt{n\,\operatorname{bitlength}(n)}\rceil
\right)\right),
$$

where $`P`$ is polynomial and every recursive call is complete.
For fixed polylogarithmic $`m`$, an auxiliary exponent $`\alpha`$ thus
gives $`\alpha/2`$ for this growing-list operation. The result includes
the rational factor records and the exact factored norms in the one
final field. A recursive application also tests that the displayed
child cap is strictly below $`n`$; this holds eventually in the stated
polylogarithmic regime. An arbitrary internal-parent descent law is
not asserted.

This compiler provides retained, jointly realized integer records.
It does not retain a fixed number field during construction or the
old coefficient-box distribution. Its final signature and useful
square-kernel probability are not specified by these identities.
In particular, factored norms alone do not guarantee a useful
relation. The complete next factorer must assemble and use the final
records, paying for that operation as well.

For that next stage, constant-fraction preprocessing calls may invoke
$`A_{j+1}`$ recursively, while the genuinely smaller calls use $`A_j`$.
They must not all be priced automatically at the old exponent. The
construction here supplies actual new calls and literal record reuse;
it does not assert a completed exponent transformation.

## 7. Finite Lean scope

[IncrementalFieldRecords.lean](../formalization/Wimmelbilder/IncrementalFieldRecords.lean)
proves four conclusions: the constructed seed's two evaluations;
acquisition of the next target with preservation of old values and
the anchor; full characteristic-two and axis preservation; and
monicity with exact degree from the derived strict correction-degree
bound. Evaluations are literal bivariate polynomial homomorphisms,
without inverses of point coordinates.

Bezout and inverse acquisition, homogeneous interpretation,
irreducibility, norm identities, batch probability and total work
are the ordinary proofs above. They are not asserted to be Lean
complexity theorems. The pinned target passed with four standard
axiom reports and all nine dependency pins; no new dependency build
was needed. The source SHA-256 is
`866bbcf6aae49ec8f67a4c50513c98361030f39a8afa06fa0f7bda2c5d54ebfc`;
the checked log
`/private/tmp/wimmelbilder-incremental-field-records-final-check.log`
has SHA-256
`9d14f62cf6266c26b023ea90e4af17631813633e22d62520c0fa8341c2654d04`.
