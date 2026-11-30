# A polynomial class source on arbitrary composite inputs

The two-discriminant construction extends to quadratic orders without
knowing their conductors. The source has polynomial expected bit work,
and every returned public square has coefficients of bit length

$$
n/2+O(n/\log n),\qquad n=\mathrm{bitlength}(N).
$$

This supplies smaller coefficient inputs even when they are not
semiprimes. It does not compute a new class half from those coefficients.

The [fixed split-prime variant](fixed-split-prime-class-source.md)
selects two different public multipliers while preserving the bounds
below. It additionally acquires an explicit norm-three correction
ideal with a certified nonsquare class, without a small-prime search.

## 1. Two orders with one effective class-number bound

Handle the finite range of fewer than eight bits by trial division,
then primality, evenness, perfect powers and a gcd with three.
A proper power already gives a proper factor. Assume henceforth that
$`n\ge8`$, $`\gcd(N,6)=1`$, and $`N`$ is composite and
not a perfect power. For $`\nu\in\{1,3\}`$ use the **order**
discriminant

$$
D_\nu=
\begin{cases}
-\nu N,&-\nu N\equiv1\pmod4,\\
-4\nu N,&\text{otherwise},
\end{cases}
\qquad \Delta_\nu=|D_\nu|.
$$

These are valid negative discriminants with
$`N\le\Delta_\nu\le12N`$. They need not be fundamental.

For the proof only write $`D_\nu=f_\nu^2d_\nu`$, with
$`d_\nu`$ fundamental. The fields are distinct, since their
radicands have ratio three. Their primitive real characters are
therefore distinct. [Tatuzawa's Theorem 1](https://www.jstage.jst.go.jp/article/jjm1924/21/0/21_0_163/_pdf/-char/en),
with the common choice $`\epsilon=1/n`$, gives at least one

$$
L(1,\chi_{d_\nu})>\frac1{40n}.
$$

Here $`|d_\nu|\le\Delta_\nu\lt2^{2n}`$, and only one primitive
real character can be exceptional for this same $`\epsilon`$.

The order class-number formula, combined with the field formula, is

$$
h(D_\nu)=\frac{\sqrt{\Delta_\nu}}{\pi}L(1,\chi_{d_\nu})
 \prod_{\ell\mid f_\nu}\left(1-\frac{\chi_{d_\nu}(\ell)}{\ell}\right).
$$

The unit-index correction cancels: the order of discriminant
$`D_\nu\lt-4`$ has two units. This also handles field cores
$`-3,-4`$. The formula follows from the order ideal-class exact
sequence and the local unit indices; see
[Conrad, Section 5 and Theorem 5.3](https://kconrad.math.uconn.edu/blurbs/gradnumthy/conductor.pdf).

Order the $`r`$ distinct conductor primes increasingly. Since
$`\ell_j\ge j+1`$,

$$
\prod_{\ell\mid f_\nu}
 \left(1-\frac{\chi_{d_\nu}(\ell)}{\ell}\right)
\ge\prod_{j=1}^r\frac j{j+1}
=\frac1{r+1}\ge\frac1n.
$$

The last inequality follows from
$`2^r\le f_\nu\lt 2^{(n+4)/2}`$ and $`n\ge8`$. Thus at least
one order satisfies

$$
h(D_\nu)>\frac{\sqrt{\Delta_\nu}}{H(n)},\qquad H(n)=160n^2.
$$

The algorithm never computes the conductor, the fundamental core, or
which order has this bound. It redraws $`\nu`$ at every raw trial.

## 2. The existing source already covers nonmaximal orders

Use the [arbitrary-order raw source](quadratic-order-general-inputs.md#2-the-raw-class-source-is-unchanged).
For $`\Delta=|D|`$, take the least $`Q=2^s`$ with
$`Q\ge(100\Delta)^{20}`$. Its coprime-pair proposal uses exact
uniform factored integers and only ideals of norm coprime to $`D`$.
All local roots are consequently unramified. No conductor factorization
is required. All raw work has polynomial conditional mean in $`n`$,
including the [factored-integer generation](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf).
The numerical norms can exceed $`N`$, but arrive with their factors;
they are not sent to a factorization subroutine.

The existing proved lattice count gives each class
$`x\in G_D=\mathrm{Cl}(D)`$ raw mass $`\mu_D(x)`$ with

$$
\mu_D(x)\ge\frac1{2\sqrt\Delta(s+1)(1+\log\Delta)},\qquad
\frac{\max_x\mu_D(x)}{\min_x\mu_D(x)}\le2.
$$

We use the ratio bound, not exact uniformity. At the good order,
summing the lower bound gives raw success at least
$`1/[320n^2(s+1)(1+\log\Delta)]`$.
For $`n\ge8`$, $`s+1\le64n`$ and
$`1+\log\Delta\le2n`$. The fair two-order mixture therefore has
unguarded raw success at least $`1/(81920n^4)`$.

## 3. A conductor-sensitive count of small leading coefficients

Let $`\rho_D(a)`$ count all solutions of $`z^2=D\pmod a`$.
The genuine prime-power root bound is

$$
\rho_D(a)\le2^{\omega(a)+1}\sqrt{\gcd(a,\Delta)}.
$$

At an odd prime power the bound is $`2\sqrt{\gcd(p^e,\Delta)}`$;
at two replace two by four. If $`e\le v_p(D)`$, the exact count
is $`p^{\lfloor e/2\rfloor}`$. Otherwise $`v_p(D)`$ must
be even; dividing out that square reduces to the unit-root bound.
CRT proves the displayed inequality.

A centered interval $`-a\lt b\le a`$ contains two representatives
of every residue modulo $`a`$. Dropping the congruence modulo
$`4a`$, primitivity and reduction only increases the count. Hence,
for $`X\ge1`$, the number $`C_D(X)`$ of canonical reduced
forms with leading coefficient at most $`X`$ satisfies

$$
C_D(X)\le4\sum_{a\le X}2^{\omega(a)}\sqrt{\gcd(a,\Delta)}
\le4X(1+\log X)\sum_{d\mid\Delta}\frac{2^{\omega(d)}}{\sqrt d}
\le4X(1+\log X)6^{\omega(\Delta)}.
$$

For the middle step use
$`\sqrt{\gcd(a,\Delta)}\le\sum_{d\mid\gcd(a,\Delta)}\sqrt d`$,
$`2^{\omega(dm)}\le2^{\omega(d)}2^{\omega(m)}`$, and
$`\sum_{m\le Y}2^{\omega(m)}\le Y(1+\log Y)`$.
The last step bounds each prime's Euler factor by
$`1+2/(\sqrt p-1)\lt6`$. Arbitrary conductor exponents are
included in this bound.

## 4. An effective public size guard

Put $`b=\mathrm{bitlength}(\Delta)`$ and

$$
k=\max\{1,\lfloor(\mathrm{bitlength}(b)-1)/2\rfloor\},\qquad
K=2^k+\lfloor b/k\rfloor.
$$

There are at most $`2^k`$ prime divisors at most $`2^k`$.
The product of $`r`$ larger distinct prime divisors gives
$`2^{kr}\le\Delta\lt 2^b`$, hence $`r\le\lfloor b/k\rfloor`$.
Thus $`\omega(\Delta)\le K`$ and $`K=O(b/\log b)`$.
Computing this bound requires no prime enumeration or factorization.

The arbitrary-order bound
$`|G_D[2]|\le2^{\omega(\Delta)+1}`$ follows from
[Bosma–Stevenhagen, Section 3, pp. 291–292](https://www.numdam.org/item/JTNB_1996__8_2_283_0.pdf).
Set

$$
J=64H(n)(b+1)12^K,\qquad S=\lceil\sqrt\Delta\rceil.
$$

Square the saved class and reduce its public square to
$`F=(a_F,b_F,c_F)`$. Retain it precisely when $`a_FJ\ge S`$.
A failure gives $`a_FJ\le S-1\lt \sqrt\Delta`$.
It lies in $`a_F\lt X=\sqrt\Delta/J`$; if $`X\lt 1`$ no
positive leading coefficient fails.

Every class has normalized source mass at most $`2/h(D)`$.
Each square has exactly $`|G_D[2]|`$ roots. At the good order,
the discarded mass is therefore at most

$$
\frac{2|G_D[2]|C_D(X)}{h(D)}
\le\frac{16H(n)(b+1)12^KX}{\sqrt\Delta}
=\frac14.
$$

We used $`1+\log X\le b+1`$. This proof pays for the good
branch's contribution; no unknown class-number test is performed.

Every retained public form, from either order, satisfies

$$
|b_F|\le a_F\le\sqrt{\Delta/3},\qquad
0\lt c_F\le\frac{a_F}{4}+\frac{\Delta}{4a_F}
\le\frac{\sqrt\Delta(1+J)}4.
$$

All coefficients have absolute value at most $`\sqrt\Delta J`$.
Since $`\log_2J=O(n/\log n)`$, their bit lengths are
$`n/2+O(n/\log n)`$. The integer check $`J^4\le\Delta`$
gives the simpler bound $`3\,\mathrm{bitlength}(\Delta)/4+O(1)`$
and holds eventually. An application requiring a smaller recursive
input checks its actual bound and uses a finite fallback when that
size check fails. It never falls back on an unknown good/bad order
classification.

## 5. Cost, conditional fibers and factor extraction

Conservatively, the guarded raw rate is at least $`1/(163840n^4)`$.
A polynomial conditional mean bound $`P(n)`$ for each raw trial
therefore gives total mean at most $`163840n^4P(n)`$.
This includes all rejected proposals and needs no independence of
work and acceptance.

After preparation, optional complete factor records for the three
nonzero public coefficients require at most three calls to a complete
integer factorer $`A`$, on $`\ell(n)=n/2+O(n/\log n)`$ bits.
Thus their combined preparation cost is

$$
\mathrm{poly}(n)+3\mathcal T_A(\ell(n)).
$$

Zero and one need no factorization. This is a preparation bound, not
a recurrence for complete factoring.

The guard depends only on the public square. Its saved-class law
therefore retains probability ratio at most two on every full
square-root fiber. If a procedure using only the public square and
independent coins returns any verified half $`J_0`$, then
$`IJ_0^{-1}`$ has that same ratio bound on $`G_D[2]`$.

For these **order** discriminants, the ambiguous-class map gives
unordered coprime partitions of the full odd part of $`D`$, with
equal fibers. Conductor prime powers stay whole on one side. This is
the arbitrary-discriminant statement of
[Lenstra–Pomerance, Section 2.4 and Theorem 2.5](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf),
already used in the [general-input algorithm](quadratic-order-general-inputs.md).
With $`r=\omega(N)\ge2`$, the uniform fraction failing to split
$`N`$ is $`\beta=2^{1-r}`$. The known multiplier three
does not change this fraction. Under the ratio-two law,

$$
\Pr(\text{proper factor})\ge\frac{1-\beta}{1+\beta}\ge\frac13.
$$

Reduction and gcds perform the readout, using the ambiguous-form
identities $`D=-4ac`$, $`D=a(a-4c)`$, or
$`D=(b-2a)(b+2a)`$ at their respective boundaries.

Earlier proper-factor discoveries may preempt by coupling with this
unpreempted execution. Deleting those paths and asserting the same
conditional fiber law would be invalid. Proposal descriptors, private
orientations and timings stay private.

This supplies an actual source and a public coefficient-size reduction
on arbitrary recursive inputs. It neither supplies a new class half
nor derives one from the three coefficient factorizations.


The four new [finite Lean proofs](all-order-class-source-formalization.md)
check the conductor Euler inequality and the prime-divisor cutoff.
The remaining analytic, ideal and probability arguments above are
ordinary proofs, with the existing square-fiber identities reused.
