# Known square factors at the calibrated point scale

The [calibrated bound](calibrated-prime-target-bound.md) depends on
the actual values of $`|G(P_i)|`$. A known square factor can enlarge
these values while preserving the original parent incidence. A common
factor can, however, disappear after an integer change of lattice.
We therefore use distinct auxiliary primes, with supports disjoint
from every supplied parent. All weights are then pairwise coprime.

The construction below acquires the points and all their rational
square factors in polynomial expected work, with deterministic
polynomial arithmetic once $`Q`$ is supplied. The prime labels are supplied.
Their original acquisition cost and private law are retained; neither
is replaced by an assumption about independently known roots of primes.

## 1. The actual primitive points

Supply an odd composite $`N`$, distinct verified primes $`p_i>3`$,
and nonnegative integers $`e_i`$. Choose distinct odd primes
$`\ell_i`$ different from every parent $`p_j`$. Gcd tests return
a proper factor or verify that every $`p_i,\ell_i`$ is an
$`N`$-unit. Put

$$
                 z_i=\ell_i^{e_i},\qquad w_i=p_i z_i^2.
$$

Supply an odd prime $`Q>\max_i(w_i,\ell_i)`$ and $`1\le r<Q`$.
A gcd test on $`Q`$ returns a factor or verifies its inverse
modulo $`N`$. Compute $`r^{-1}\bmod Q`$ once, and let

$$
                 b_{0,i}=[r^{-1}w_i]_Q,\qquad 0<b_{0,i}<Q.
$$

For any requested denominator parity, choose $`k_{0,i}\in\{1,2\}`$
giving that parity. Test the three candidates

$$
               b_{0,i}+(k_{0,i}+2j)Q,\qquad j=0,1,2.
$$

At most one is divisible by $`\ell_i`$, and at most one by $`p_i`$.
Indeed, a difference between two candidates is $`2Q`$ or $`4Q`$,
divisible by neither prime. Some candidate therefore avoids both.
Choose the first such candidate, call it $`b_i`$, and set

$$
               a_i=\frac{rb_i-w_i}{Q},\qquad P_i=(a_i,b_i).
$$

Exact division and the size inequalities give

$$
 Q<b_i<7Q,\qquad 0<a_i<b_i,\qquad a_i<7r,\qquad
                     Qa_i-rb_i=-w_i.
$$

Every common divisor of $`a_i,b_i`$ divides $`w_i`$. Its only
possible prime divisors are $`\ell_i,p_i`$, both excluded from $`b_i`$.
Thus the point is primitive. This is an acquired choice among three
candidates; no successful candidate is assumed.

For distinct parents, write $`D_{ij}=a_i b_j-a_j b_i`$. Then

$$
 QD_{ij}=w_jb_i-w_ib_j,\qquad
                    0<|D_{ij}|<7W,\qquad W=\max_i w_i.
$$

The weights have disjoint prime supports. Since
$`\gcd(w_i,w_j)=\gcd(w_i,b_i)=1`$, the same identity gives
$`\gcd(D_{ij},w_i)=1`$. Interchanging the indices gives
$`\gcd(D_{ij},w_iw_j)=1`$ and also $`D_{ij}\ne0`$.
Both $`Q`$ and all $`w_i`$ are odd, so

$$
                 D_{ij}\equiv b_i-b_j\pmod2,\qquad
                              w_i\equiv p_i\pmod8.
$$

One denominator parity opposite to an anchor makes their determinant
odd. It does not make all pair determinants odd for a growing list.
No denominator or determinant factorization is produced by this point
operation.

The construction does not require $`b_i`$ to be an $`N`$-unit.
If a later formula does, its gcd test must be included: a proper gcd
returns a factor, while a full-$`N`$ gcd rejects that candidate.
The additional guard $`7Q<N`$ excludes a full-$`N`$ gcd.

## 2. Reaching the required scale with small written operands

Let $`n`$ be the bit length of $`N`$, let $`d\ge3`$ be the intended
field degree, and put
$`L=\lceil N^{1/d}\rceil`$. Suppose the supplied parents satisfy
$`p_i\le L`$, and let $`m\ge2`$ be their number. Sieve up to
$`B_0=16(m+1)^2`$, omitting $`2`$ and every parent.
[Rosser–Schoenfeld, Corollary 1, (3.5)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
gives $`\pi(B_0)>B_0/\log B_0>4(m+1)`$.
Here $`B_0\ge17`$, and the last inequality follows from
$`\log(16x^2)<4x`$ for $`x\ge2`$. There are therefore
more than $`m`$ available odd primes after the exclusions.
The sieve and gcd tests either return a proper factor or acquire all
$`m`$ auxiliaries with $`B=\max_i\ell_i\le B_0`$ in polynomial work.

Choose the least $`e_i\ge0`$ with
$`p_i\ell_i^{2e_i}\ge L`$. Minimality gives the exact interval

$$
                         L\le w_i<\ell_i^2L\le B^2L.
$$

Acquire a prime $`Q\in(B^2L,2B^2L]`$ by the usual integer prime-interval
sampler and exact primality tests, with gcd exits as above.
The interval prime-count bound in Corollary 3, (3.8), of the same
reference gives a prime proportion bounded below by a constant
times $`1/\log(B^2L)`$. Thus this step has polynomial expected
work using exact primality tests. Each exponent is
$`O(n/d+1)`$, and the expanded integers $`z_i,w_i,Q,a_i,b_i`$
have $`O(n/d+\log(m+2))`$ bits. The exponent's binary encoding is smaller;
the expanded operands are what enter the cost.

The complete factors of $`w_i`$ are already known: $`p_i`$
and $`\ell_i`$ with their exponents. No auxiliary integer factorer is
used. Integer root computation, the exponent choices, prime supply
and all point arithmetic have work polynomial in the written input
and number of labels.

The necessary comparison from the calibrated bound now holds:

$$
                        N\le L^d\le W^d<(2W)^d.
$$

It is the enlarged rational value $`w_i`$ that enters this
comparison. Section 4 also checks that the entire list has no
common lattice factor to remove. Common field values,
irreducibility, signature and useful relation acquisition remain
additional requirements on the returned points.

## 3. The original root directions and the field units

The operation uses public labels and public arithmetic only.
For example, suppose original saved roots satisfy

$$
                  h_i^2=p_i/p_0\pmod N.
$$

If a later common-field construction acquires raw global units
$`\eta_i`$ with their actual point-ratio images, then

$$
            \psi(\eta_i)=\frac{w_i}{w_0}
                  =\frac{p_i}{p_0}\left(\frac{z_i}{z_0}\right)^2.
$$

Use the corrected saved roots $`h_i z_i/z_0`$. This is a public
bijection of each original root fiber. More generally, every
original product row receives its explicit product of known
$`z_i`$ factors; its incidence on the original private choices
is unchanged.

Keep the raw $`\eta_i`$ as global units. Dividing a field unit
by the rational square $`(z_i/z_0)^2`$ generally leaves the unit
group. The correction is made during modular evaluation. If a
verified relation is $`\beta^2=\prod_i\eta_i^{c_i}`$, the root
to compare with the original saved product is

$$
                \psi(\beta)\prod_i(z_0/z_i)^{c_i}.
$$

These inverses exist by the acquired auxiliary-prime unit gates.

The changed points also have genuine geometric freedom. Let
$`E=(r,Q)`$ and let $`P_i^{(0)}`$ be any primitive integer
point with $`G(P_i^{(0)})=-p_i`$. Since $`\gcd(r,Q)=1`$,
there is an integer $`t_i`$ with

$$
                       P_i=z_i^2P_i^{(0)}+t_iE.
$$

When $`e_i>0`$, this is not pure scaling: $`t_i=0`$ would
contradict primitivity. Nor can the two primitive points
be projectively equal, since their $`G`$ values differ.
After division by $`z_i^2`$, the normalized points are rational
and their determinants are $`D_{ij}/(z_i^2z_j^2)`$.
The integer determinant-gcd bound cannot simply be reapplied to
those rational points with the old short labels.

This is a new point law. It does not inherit the old denominator
roughness predicate, separated rectangles, coefficient distribution,
or common-field rank estimate. In particular, polynomial point work
does not yet provide a smaller complete factoring exponent.

## 4. The common lattice factor must also be removed

Here is why distinct auxiliary primes matter. More generally, suppose
positive $`N`$-unit weights $`w_i`$ and pairwise projectively distinct
primitive points satisfy
$`G(P_i)=-w_i`$, and put $`s=\gcd_iw_i`$. Since
$`E=(r,Q)`$ is primitive, extended gcd supplies an integer vector
$`V`$ with $`\det(E,V)=1`$. In this basis,

$$
                 P_i=c_iE+w_iV=c_iE+s u_iV,\qquad u_i=w_i/s.
$$

The lattice generated by $`E`$ and the points has index exactly
$`s`$. Each normalized point $`(c_i,u_i)`$ is still primitive.

Suppose an actual primitive irreducible form $`F`$ of odd degree
$`d\ge3`$ has equal
positive values at these points, global-unit atom ratios, one real
embedding, and $`F(r,Q)\equiv0\pmod N`$. Substitute the
integer matrix $`T=[E,sV]`$. If $`c`$ is the content of
$`F\circ T`$, composition with the integer adjugate gives

$$
                      c\mid s^d.
$$

Indeed $`c`$ divides $`s^d`$ times every coefficient of the
primitive $`F`$. All weights are $`N`$-units, hence so are
$`s`$ and $`c`$. Removing this content preserves the root
modulo $`N`$ and gives an integer primitive form with a nonzero
$`N`$-multiple value at $`(1,0)`$. The field, signature and
ratios of the linear atoms are unchanged by this common rational
change of coordinates. The target is divided by $`c`$.

Applying the weighted center argument directly to the normalized
points therefore gives, when there are at least $`(d+3)/2`$ of them,

$$
                     N\le\left(2\max_i\frac{w_i}{s}\right)^d.
$$

The proof uses the homogeneous leading coefficient at $`(1,0)`$;
it does not require a finite coordinate for that source point.
This is a stronger test than substituting the unnormalized maximum.

For example, using a common base $`3`$ with at least two distinct
balanced parent primes
gives $`s=3^{2\min_i e_i}`$. If
$`p_{\max}/p_{\min}\le2`$, the least exponents differ by at most
one, so the normalized weights are at most $`9p_{\max}`$.
The old short-parent size contradiction then returns. The fact that
the individual primitive points changed did not exclude this common
integer lattice normalization.

For the distinct auxiliary primes used here, all $`w_i`$ are
pairwise coprime. If $`m\ge2`$, then $`s=1`$ and

$$
                 \mathbb ZE+\sum_i\mathbb ZP_i=\mathbb Z^2.
$$

This equality is constructive. For two weights, extended gcd gives
$`a w_i+b w_j=1`$, and then
$`V=aP_i+bP_j-(a c_i+b c_j)E`$. Thus no proper integer
sublattice can contain $`E`$ and all these points. This removes
the specific common-factor collapse above. It does not prove a
field-admission rate or exclude every different arithmetic reduction.

The [Lean scope](known-square-parent-formalization.md) identifies the
five checked finite statements. Prime acquisition, the bit bounds,
preservation of private fibers and the lattice-normalized field
inequality above are ordinary mathematical proofs.
