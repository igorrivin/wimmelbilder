# An acquired endpoint source with a square coefficient

The endpoint construction permits an integer square as its scalar
coefficient. Its irreducibility follows from its positive values between
the nodes, without a congruence condition at two. Public square
corrections also give a complete source procedure with polynomial mean
work for every fixed distinct odd semiprime. The procedure returns a
factor, a useful modular square certificate, or the acquired field.
It does not supply a useful global square relation on the field branch.

## 1. Irreducibility for every coefficient of the selected sign

Let $`w_0,\ldots,w_k`$ be distinct integers, $`k\ge1`$, and let
$`e`$ index their minimum or maximum. Put

$$
 h(X)=(X-w_e)\prod_{j\ne e}(X-w_j)^2,\qquad
 f(X)=1+C h(X).
$$

Choose any positive integer $`C`$ at the minimum, or any negative
integer $`C`$ at the maximum. Then $`f`$ is irreducible over
$`\mathbb Q`$.

Indeed, $`f`$ is primitive because it takes the value one at every
node. It is at least one on the interval between the extreme nodes:
the single linear factor has the selected sign there, and all other
factors are squares. If $`f=A B`$ were a nontrivial integer
factorization, neither factor would vanish on this interval. Continuity
therefore gives a constant sign for each factor on the interval.
At every node their integer values multiply to one, so all the values
of $`A`$ are the same sign $`\varepsilon\in\{1,-1\}`$.
Since $`\deg f=2k+1`$, at least one nonconstant factor has
degree at most $`k`$. Its difference from $`\varepsilon`$
has the $`k+1`$ distinct nodes as roots and must vanish identically.
This makes that factor a constant unit, a contradiction. Gauss's lemma
gives the rational conclusion.

The one-real-root proof is unchanged. At the minimum, the polynomial is
positive on $`[w_e,\infty)`$; to the left, the positive product
$`(w_e-X)\prod_{j\ne e}(w_j-X)^2`$ strictly decreases from
infinity to zero. There is exactly one real root there. The maximum
case is reflected. Thus the field still has degree $`2k+1`$
and signature $`(1,k)`$.

This enlarges the allowed coefficient law. It does not assert that
arbitrary rational coefficients have the same integer-factor argument.

## 2. The actual public procedure

Let $`N=pq`$ for distinct odd primes, and let
$`R_1,\ldots,R_k`$ be supplied units modulo $`N`$.
Any proper gcd encountered below is returned. Original saved roots, if
supplied, are not consulted by this procedure.

In one epoch choose independent uniform public units
$`t_1,\ldots,t_k`$ and form

$$
                   R_i'=R_i t_i^2\pmod N.
$$

If some $`R_i'=1`$, return the certificate
$`R_i=(t_i^{-1})^2`$. If two images coincide, return

$$
 R_iR_j=\left(R_j\,t_j/t_i\right)^2\pmod N.
$$

Both are nonzero binary incidences on the original list. These checks
precede field construction. On the remaining branch acquire the CRT
representatives

$$
 w_0=1,\qquad 0<w_i<8N,\qquad
 w_i\equiv R_i'\pmod N,\qquad w_i\equiv1\pmod8.
$$

The nodes are distinct and $`w_0`$ is their minimum. Compute

$$
                 S=1+2\sum_{i=1}^k(R_i')^{-1}\pmod N.
$$

A proper gcd of $`S`$ and $`N`$ gives a factor. If
$`S=0\pmod N`$, fail this epoch and start afresh. Otherwise
$`S`$ is a unit. Take the least positive representative

$$
 c=\left[\left(\prod_{i=1}^kR_i'\right)^{-1}\right]_N,\qquad
 C=c^2,
$$

and construct

$$
 f(X)=1+c^2(X-1)\prod_{i=1}^k(X-w_i)^2.
$$

Here $`1\le c<N`$, so this is an actual nonzero integer square,
not merely a quadratic residue. Its acquired calibration is

$$
 c^2\prod_{i=1}^kw_i^2\equiv1\pmod N,\qquad
 f(0)=0,\qquad f'(0)=S\pmod N.
$$

Section 1 gives the irreducible field $`K=\mathbb Q(\alpha)`$.
The [common-value argument](common-field-endpoint-source.md) gives
the norm-one global units

$$
                  \eta_i=\frac{w_i-\alpha}{1-\alpha}
                         \longmapsto R_i'.
$$

The monic integral model $`\gamma=C\alpha`$ and
$`G(Y)=C^{2k}f(Y/C)`$ still have
$`G'(0)=C^{2k-1}S`$ a unit modulo $`N`$. The earlier trace-dual
specialization therefore applies to any acquired integral square root.
It does not require a discriminant factorization.

The raw field units are retained. Dividing their modular square roots
by the appropriate product of the known $`t_i`$ transports a
certificate back to the original list; dividing the field units by
rational $`t_i^2`$ is not part of the unit construction.

## 3. The complete mean cost and retained root law

Let $`H`$ be the subgroup of squares in
$`(\mathbb Z/N\mathbb Z)^\times`$. The CRT square map has four
preimages per element of $`H`$, so

$$
                         |H|=\frac{\varphi(N)}4.
$$

For fixed old input residues, every $`R_i'`$ is uniform on the
coset $`R_iH`$, independently of the other images. Condition on
all but the first public multiplier. The equation $`S=0`$
specifies at most one value of $`R_1'`$: if
$`L=1+2\sum_{i=2}^k(R_i')^{-1}`$ is a unit, that value is
$`-2L^{-1}`$; if $`L`$ is not a unit, there is no solution.
Consequently the only repeated-epoch event satisfies

$$
 \Pr(\text{epoch fails})
 \le\Pr(S=0\pmod N)
 \le \frac4{\varphi(N)}\le\frac12.
$$

The last inequality includes $`N=15`$, the smallest permitted
semiprime. Collisions and proper gcds are successful returns of the
source procedure, not rejected field draws. There are at most two
epochs in expectation. Exact uniform unit sampling by raw draws and
gcd tests has constant mean overhead; keeping its proper-factor exits
can only shorten the procedure.

All node and multiplier bits are $`O(n)`$, the coefficient
$`C`$ has at most $`2n`$ bits, and each expanded coefficient
of $`f`$ has $`O(kn)`$ bits. Products, gcds, CRT and polynomial
arithmetic give polynomial mean bit work in $`n,k`$. The bound
includes the failed epochs and the scalar calibration.

Every random choice and stopping decision uses public data only.
Conditional on the original $`R_i`$ and on the complete public
transcript, an originally uniform joint $`4^k`$ saved-root fiber
remains uniform. Multiplication by the known $`t_i`$ is a bijection
on each fiber. A returned modular certificate therefore has the
usual one-half factor-extraction probability. If that comparison fails,
the encompassing factoring trial must refresh its original saved roots
unless a separate reuse law is proved. Internal public retries above
have made no such comparison and preserve the original law.

This source-work bound is not a positive estimate for a useful
global square on its returned-field branch.

## 4. Dyadic splitting without an Eisenstein condition

The stronger congruence $`w_i\equiv1\pmod8`$ makes every
$`\eta_i`$ square at every place of $`K`$ above two, for
any allowed integer coefficient $`C`$. Normalize such a valuation
arbitrarily and write $`e=v(2)>0`$.

The actual defining equation gives

$$
                     C(1-\alpha)\prod_i(w_i-\alpha)^2=1.
$$

If $`v(1-\alpha)>0`$, each
$`w_i-\alpha=(w_i-1)+(1-\alpha)`$ has positive valuation.
Since the integer $`C`$ has nonnegative valuation, the left side
would have positive valuation, a contradiction. Hence
$`v(1-\alpha)\le0`$, and directly

$$
                  v(\eta_i-1)
                   =v\left(\frac{w_i-1}{1-\alpha}\right)
                   \ge3e-v(1-\alpha)\ge3e>2e.
$$

The strict Hensel test makes each ratio square. There
need not be a unique dyadic place. Positivity at the unique real place
and the global-unit property again make the generated quadratic
extensions everywhere unramified. This proves no favorable bound on
the actual class-group two-rank.

## 5. The new square coordinate and its exact incidence

There is an explicitly acquired square in this field. With

$$
 H=\prod_{i=1}^k(w_i-\alpha),\qquad b=(cH)^{-1},
$$

the defining equation gives

$$
 b^2=1-\alpha,\qquad
 b\longmapsto1\pmod N.
$$

Write $`U=\prod_i\eta_i`$. Since $`H=(1-\alpha)^kU`$,

$$
                 c\,b^{2k+1}U=1,\qquad
                 (cb)U=b^{-2k}.
$$

Thus $`cb`$ has exactly the old squareclass $`[U]`$.
This is not an additional independent unit direction. In particular,
the global square $`b^2`$ maps to the already known square one.

There is also an explicit monic equation for $`v=cb`$:

$$
             v\prod_{i=1}^k\bigl(v^2+c^2(w_i-1)\bigr)=c^{2k}.
$$

It proves $`v`$ integral. Its field norm is $`c^{2k}`$,
while $`\mathrm{Nm}(b)=1/c`$; these follow from the displayed
product identity and $`\mathrm{Nm}(U)=1`$. The element $`b`$
need not be integral or a global unit. Obtaining a public modular
square root of $`v`$'s image $`c`$ would already obtain a
square root of the original product, after the known corrections.
It has not been acquired by replacing $`C`$ with a square.

The useful change is the paid coefficient family itself. Selecting a
global square relation with sufficient probability, rather than merely
selecting this square coefficient, remains the next arithmetic task.

The [twelve Lean statements](endpoint-square-coefficient-formalization.md)
prove actual sign-based irreducibility, the acquired coordinate
identities and the finite retry-root counts. The probability, local
field and complete-cost interpretations above remain ordinary proofs.
