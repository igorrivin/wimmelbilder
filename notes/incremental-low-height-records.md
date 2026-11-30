# Incremental records with a CRT anchor and low height

This working construction refines the
[incremental square-ideal records](incremental-square-ideal-records.md).
It preserves an exact value at the public anchor, with known square
roots at the recorded support primes, and uses rational-base carries
for each extension. It acquires one final monic
field, the same explicit square-ideal records, and a bound on **every**
later norm evaluated in the point box. The original endpoint rational
source suffices; no retuning of its smoothness parameter is needed.

For a fixed polylogarithmic record count, all construction factorer
operands have $`n^{1/2+o(1)}`$ bits. Eventually every subsequent nonzero
box norm has fewer than $`n/512`$ bits, with an executable check on the
actual final coefficients. This is an acquired smaller-input component,
not a useful-relation probability or a complete recursive factorer.

The [short-residue and separated-slope refinement](short-residue-record-refinement.md)
extends the acquired width to $`\lfloor d_0/100\rfloor`$ with separate
old-stage and new-stage calls. The
[carry support-removal probe](carry-ideal-support-removal.md) gives a
subsequent operation for this note's fixed-polylogarithmic-width mode.

A [primitive-point source alternative](primitive-parent-point-source.md)
removes the rational smoothness filter and its good-environment theorem.
With its different degree schedule and $`m=O(\log n)`$, preparation
and bounded-list inspection are polynomial using the existing complete
one-third factorer; later box probes keep the $`n/512`$ bound.
Every prime column of the arbitrary rational cofactors is retained.
That alternative acquires no new private seed or useful-relation rate.
The endpoint schedule below remains a separate valid source choice.

## 1. Use the original paid point source

Write $`n=\mathrm{bitlength}(N)`$, $`m_b=\mathrm{bitlength}(n)`$ for odd
composite $`N`$, and fix a polynomial-time computable record schedule
$`1\le m\le(\log_2 n)^C`$, with fixed $`C`$. Use the original
[endpoint schedule](planted-point-exponent-transfer.md):

$$
\kappa=4504,\quad K_0=1801600,\quad
d_0=\min\{d\ge3:d\text{ odd},\ K_0d^2m_b\ge n\},
$$

$$
e_B=100d_0m_b,\quad
e_0=\left\lfloor\frac{n-5}{2\kappa d_0}\right\rfloor-1,
\quad V=2^{6e_0},\quad M=\lfloor N^{1/d_0}\rfloor.
$$

Its top parent is $`p\in(2^{e_0},2^{e_0+1}]`$, and its environment is
$`E=(r,Q)`$ with prime $`Q\in(3M/4,M]`$, $`r\in(M/2,3M/4]`$.
Require the inherited finite guards, including $`e_0>e_B>0`$,
$`V\lt M/4`$, $`MV\lt N`$, $`2V^2\lt N`$, $`V\ge32p`$ and $`V\ge8`$.
The unit checks give $`\gcd(r,Q)=\gcd(Q,N)=1`$.

Acquire $`m`$ distinct primitive points in one mod-8 coordinate cell by
Section 1 of the square-ideal note, with the guard
$`V^2\ge65536pm n^2`$ and $`n^3`$ completed proposals per selector/stage.
This uses the original good-environment density at least $`n^{-2}`$;
there is no $`\exp(O(m\log m))`$ sampling penalty here. Its exact law
is the already proved completion-weighted cell law. The same caps
charge rejected proposals and failed environments. All rational
factorer operands are at most $`8192\lceil\sqrt{nm_b}\rceil`$ bits.

We have $`0\lt a_i\lt b_i\le V\lt Q`$, odd $`b_i`$, and $`12a_i\le11b_i`$.
Put $`G=QX-rY`$ and $`D_{ij}=b_i a_j-a_i b_j`$. Perform the inherited
strict-size gcd tests on $`G(P_i),b_i,D_{ij}`$; a nonunit gives a proper
factor. Retain the source's complete $`b_i`$ lists and the $`G(P_i)`$
lists assembled from its known parent $`p`$ and factored rational
cofactor. Call the supplied complete factorer $`A`$ on each $`|D_{ij}|`$.
Sieve the primes at most $`m`$ and test them
against $`N`$ as well. Assemble the known-factor integer

$$
Z=2\prod_i|G(P_i)|\prod_i b_i\prod_{i\lt j}|D_{ij}|
       \prod_{\ell\le m,\ \ell\ \mathrm{prime}}\ell,
\qquad R_G=\mathrm{rad}\left(\prod_i|G(P_i)|\right).
$$

Thus $`\gcd(Z,N)=1`$. Also $`Q\nmid G(P_i)`$, since $`0\lt b_i\lt Q`$ and
$`G(P_i)=-rb_i\pmod Q`$. No expanded product is newly factored.

## 2. A short initial polynomial with prescribed anchor residues

Algebraically any even degree $`d\ge\max(4,m+2)`$ works. Define

$$
R_{\rm odd}=\prod_{\substack{\ell\mid R_G\\\ell\ne2}}\ell,
\qquad U=8Q R_{\rm odd}.
$$

The known factor lists acquire these integers. Choose the least such
even degree satisfying $`Q^d\ge NU`$. The bound is independent
of the subsequent CRT residue. Since

$$
\log_2R_{\rm odd}\le\sum_i\log_2|G(P_i)|,
$$

the degree is $`d=d_0+O(m)+o(d_0)`$ for the stated fixed
polylogarithmic record count; rounding up to an even integer adds
less than two.

Sample uniformly a monic binary polynomial $`h`$ of degree $`d`$ with constant
coefficient one, and test irreducibility by modular polynomial powers
and gcds. The expected number of trials is at most $`d`$. Indeed, in
$`\mathbb F_{2^d}`$ every element of degree less than $`d`$ lies in a
proper subfield of degree at most $`d/2`$. Their union has at most

$$
\sum_{j=1}^{d/2}2^j=2^{d/2+1}-2\le2^{d-1}
$$

elements. Hence at least $`2^{d-1}/d`$ monic irreducibles of degree
$`d`$ exist, all with constant coefficient one. There are
$`2^{d-1}`$ candidates in the sampled set. Each test has polynomial
bit cost in $`d`$: check $`T^{2^d}=T\pmod h`$ and, for each prime
$`\ell\mid d`$, check
$`\gcd(h,T^{2^{d/\ell}}-T)=1`$. Repeated squaring computes these
remainders; factoring the degree by trial division also costs
polynomial work in $`d`$. This count charges every rejected polynomial
and needs no prescribed trace or derivative.

Let $`F_h`$ be the homogeneous monic zero-one lift of $`h`$.
Both $`F_h(P_1)`$ and $`F_h(E)`$ are odd, since $`b_1,Q`$ are odd
and an irreducible binary polynomial of degree greater than one
has no binary root. Because $`d`$ is even, $`b_1^d=1\pmod8`$.
Choose $`c\in\{0,1,2,3\}`$ so that

$$
\overline F=F_h+2cY^d,\qquad \overline F(P_1)=1\pmod8.
$$

This is a scan of four residues and $`\|\overline F\|_1\le d+7`$.
The moduli $`N,Q,8,R_{\rm odd}`$ are pairwise coprime: all support
primes were tested against $`N`$, and $`Q\nmid R_G`$.
One CRT computation acquires

$$
0\lt W\lt NU\le Q^d,\qquad
W=0\pmod N,\qquad W=1\pmod{R_{\rm odd}},\qquad
W=r^d\pmod Q,\qquad W=\overline F(E)\pmod8.
$$

Positivity follows because its residue modulo eight is odd. No
factorization of $`N`$ is used. The anchor supplies roots at the
recorded odd support primes; the point calibration above supplies
the dyadic roots directly. Since both anchor values equal
$`r^d`$ modulo $`Q`$, the integer
$`T=(W-\overline F(E))/(8Q)`$ is acquired exactly.

The following elementary carry is used here and at every extension.
For primitive $`(a,b)`$ with $`0\lt a\le b`$, degree $`e`$ and integer $`t`$,
successively choose the least nonnegative digits $`c_j`$ modulo $`b`$ so that

$$
c_j a^{e-j}=t_j\pmod b,\quad 0\le c_j\lt b,\quad
t_{j+1}=(t_j-c_j a^{e-j})/b\quad(0\le j\lt e),
$$

starting with $`t_0=t`$, and take $`c_e=t_e`$. Inverses exist since
$`\gcd(a,b)=1`$; for $`b=1`$ take the intermediate digits zero.
The form $`H=\sum_{j=0}^e c_jX^{e-j}Y^j`$ satisfies

$$
H(a,b)=t,\qquad
|c_e|\le |t|/b^e+eb,\qquad
\|H\|_1\le |t|/b^e+2eb.
$$

These follow by unwinding the displayed integer recurrence, using
$`|a/b|\le1`$, without a small-coefficient existence oracle.

Apply it at $`(r,Q)`$, $`e=d-1`$, $`t=T`$, and put
$`F_0=\overline F+8YH`$. This is homogeneous, monic, has reduction
$`h`$, and satisfies both $`F_0(E)=W`$ and $`F_0(P_1)=1\pmod8`$.
The bounds $`|\overline F(E)|\le(d+7)Q^d`$ and $`W\le Q^d`$ give
$`|T|/Q^{d-1}\le(d+8)/8`$. Thus

$$
H_0=\|F_0\|_1\le2d+15+16(d-1)Q\le18dQ.
$$

## 3. Extend by square targets without a modular coefficient

At step $`i=r_1+1`$, let $`L=\prod_{j\lt i}(b_jX-a_jY)`$ and
$`\ell_i=L(P_i)`$. The exact attainable progression now has modulus

$$
M_i=2|G(P_i)|b_i|\ell_i|,\qquad
T_i=M_i\prod_{\ell\mid Z,\ \ell\nmid M_i}\ell.
$$

The square-target CRT from the earlier note applies to primes of
$`b_i`$ and the determinants. A new odd prime dividing $`G(P_i)`$ has
$`Q,b_i`$ units; with $`\lambda=b_i/Q`$ the point is $`\lambda E`$
modulo that prime. Its current value has the explicit nonzero root
$`\lambda^{d/2}`$, because $`F(E)=W=1\pmod\ell`$. Hensel lifting
supplies the required full exponent, including overlapping factors. As before impose $`s_i=1`$ at the remaining
primes of $`Z`$, and test the two short lifts $`s_i,s_i+T_i`$ against
$`N`$. This acquires a positive $`N`$-unit $`s_i\lt 2T_i`$ coprime to $`Z`$,
or a proper factor, without adding $`N`$ to the CRT modulus.

The first point already has $`F_0(P_1)=1\pmod8`$. This gives a
square root modulo every required power of two by the ordinary
bit-lifting algorithm. Explicitly, from an odd root $`u`$ modulo
$`2^k`$, $`k\ge3`$, choose between $`u`$ and $`u+2^{k-1}`$ to
correct the square modulo $`2^{k+1}`$. For smaller powers reduce
the root one modulo eight. After planting $`s_1^2`$, all other
same-cell values are again $`1\pmod8`$, so the identical algorithm
applies at every subsequent step. No derivative at the anchor or
generic modular square-root oracle is required.

Factor $`s_i`$ with $`A`$ and set $`v_i=s_i^2`$. The integer

$$
t_i=\frac{v_i-F(P_i)}{2G(P_i)b_i\ell_i}
$$

is acquired from the congruence. Use the carry at $`P_i`$ of degree
$`e=d-r_1-2`$ to construct $`H_i(P_i)=t_i`$, and update

$$
F_{r_1+1}=F_{r_1}+2GLYH_i.
$$

It preserves all old values, monicity, reduction modulo two and
the exact anchor $`F(E)=W`$, and sets the new value to $`v_i`$.
In particular no $`N`$-sized congruence representative occurs in this
update. The same retained-record and private-fiber scope applies as
in the earlier notes; a field changes during extension.

## 4. Whole-polynomial height and final ideal gates

Put $`H_{r_1}=\|F_{r_1}\|_1`$. Since $`a_i\le b_i`$, use the actual
bound $`|F(P_i)|\le H_{r_1}b_i^d`$, not a larger independent-coordinate
bound. The carry estimate gives

$$
\|H_i\|_1\le2dV+v_i/2+H_{r_1}V^{r_1+1}/2.
$$

Together with $`\|G\|_1\le2M`$ and $`\|L\|_1\le(2V)^{r_1}`$, this yields

$$
H_{r_1+1}\le8M(2V)^{2r_1+1}\max(H_{r_1},v_i,2dV).
$$

Hence, with $`B_0=\max(H_0,\max_i v_i,2dV)`$,

$$
H_m\le B_0(8M)^m(2V)^{m^2}.
$$

For the final derivative gates let $`R=\mathrm{rad}(\prod_i s_i)`$.
Use $`F_c=F_m+2cG L_mY^{d-m-1}`$. At a prime dividing a target root,
the derivative slope at its point is $`2G(z_i)L_m'(z_i)`$, a unit
because all $`s_i`$ avoid the enlarged $`Z`$. Those primes exceed $`m`$.
The earlier scalar forbidden-residue search and CRT therefore acquire
$`c_0\in[0,R)`$ satisfying every target-support derivative gate.

Now test the derivative at $`x_0=r/Q\pmod N`$ for $`c=c_0`$ and,
if necessary, $`c=c_0+R`$. A proper gcd is a factor. The difference
is the unit $`2RQ L_m(x_0)`$, so both derivatives cannot have gcd $`N`$;
this acquires an $`N`$-unit derivative with $`c\lt 2R`$. For $`R=1`$ the
same two choices work. All targets, parity, monicity and the exact
anchor survive. The final height satisfies

$$
H_{\rm final}\le B_0(8M)^m(2V)^{m^2}+8MR(2V)^m.
$$

The divided-difference and Taylor/Bezout proof from the square-ideal
note now supplies the explicit invertible ideals
$`\mathfrak J_i^2=(a_i-b_i\alpha)`$ in $`\mathbb Z[\alpha]`$ unchanged.
It asserts no local squarehood or real-sign property.

## 5. All later box norms and the complete component invoice

Here the actual root operands satisfy
$`\mathrm{bitlength}(s_i)=O(m\log M+m^2\log(2V)+m\log(m+1))`$.
The retained $`G,b`$ lists, new determinant calls and rational predicate
calls obey the same or smaller bound. For fixed polylogarithmic $`m`$ this is
$`n^{1/2+o(1)}`$, and the source/CRT/carry/ideal overhead is polynomial.
All failed source epochs and completed factorer calls are charged
as in the previous note; no large expanded value is factored during
construction. Every invocation is conditioned on its actual operand.

The displayed final height has $`\log_2H_{\rm final}=o(n)`$: its terms
are bounded by polynomials in $`m,\log n`$ times $`\sqrt n`$.
For every later integer pair with $`|a|,|b|\le V`$,

$$
|F_{\rm final}(a,b)|\le H_{\rm final}V^d,
\qquad
d\log_2V\le(3/\kappa+o(1))n\lt n/512-o(n).
$$

The last inequality uses $`3/4504\lt 1/512`$. We retain the existing
child-size cap. It is made executable by
testing the actual final coefficient norm and the guard

$$
\mathrm{bitlength}(H_{\rm final})+d\lceil\log_2V\rceil+1
\le\lfloor n/512\rfloor.
$$

Every nonzero later box norm can consequently be passed to a complete
factorer on at most $`\lfloor n/512\rfloor`$ bits. When used recursively, also test
the actual construction operands against the intended child-size cap
before calling the child. Guard failures use the independent finite
fallback, not a recursive call on $`N`$; for each fixed polylogarithmic
schedule all such exceptional input sizes are finite.

If only the $`m`$ retained atoms are tested, exhaustive $`2^m`$ individual
field-square tests cost polynomial work per candidate in the expanded
degree and height, by the existing bounded-list reader. Thus
$`m=O(\log n\,g(n))`$ has reader cost $`n^{O(g(n))}`$ without invoking
the external zero-free theorem or a growing-degree entire-kernel bound.
This prices a reader, not the probability of a useful relation. The
new whole-box child bound and acquired square ideals do not complete
that probability estimate or a factoring recurrence.

The two claims in [HomogeneousCarry.lean](../formalization/Wimmelbilder/HomogeneousCarry.lean)
check the actual nonnegative residue step and recursive list evaluation.
Frozen source SHA-256:
`f2853f463376377ae9874c66bbf592463a1b6358c35e7834be0c4d4a8424fe21`.
The pinned target-only receipt, with two clean standard axiom reports,
has SHA-256 `0b805476aaaea452532352d60508b6ab7f53665d3734ecf943212241965598e7`.
The [square-ideal note](incremental-square-ideal-records.md) separately
links the finite Taylor ideal identity. Finite-field acquisition, all
height and source-cost bounds, and any extraction probability remain
ordinary mathematics; no such assertion is attributed to these checks.

The 391-module umbrella passed with all nine dependency pins after
reusing these checked targets. The exact integration-source SHA-256 is
`245e7e8099f696c408ea7bf7142df11344914fa36f9243667b3d887279424ddc`;
log `/private/tmp/wimmelbilder-incremental-391-umbrella.log`, SHA-256
`a723a2198ddcabfc4336293a2e3fd73ebe67cd44de50082de227d3c139755a71`.
The pending external-theorem draft is excluded from that integration.

The prescribed-anchor and mod-eight refinements change the ordinary
CRT, irreducible-polynomial acquisition and height arguments. They
use the same checked carry recurrence with an initial multiplier
eight, and leave both Lean claims and the 391-module formal
integration source unchanged.
