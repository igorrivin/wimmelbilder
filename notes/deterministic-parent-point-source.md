# Deterministic clustered points for prescribed rational parents

Every supplied list of distinct odd prime parents admits primitive clustered
points with rational cofactor exactly one. The construction uses modular
inversion, two integer divisibility tests per point, and exact division. It
does not sample a prime square root, factor a coordinate, or inspect a saved
private root. The original parent labels and their incidence in the supplied
private rows remain unchanged.

This is a point-acquisition theorem. Its points have a new deterministic law;
the separated rectangles and coefficient-sampling guarantees of the
[square-rational-cofactor source](square-rational-cofactor-point-source.md)
are not inherited. In particular, constructing many points does not prove
that they have a prescribed common value in one irreducible field form.

## 1. Inputs and the actual two-candidate construction

Supply an odd prime $`Q`$, an integer $`1\le r<Q`$, and distinct verified odd
primes $`p_1,\ldots,p_m`$ with

$$
                         2<p_i\le P_{\max}<Q.
$$

For a modular application also supply an odd composite $`N`$ and verify that
$`Q`$ and every $`p_i`$ are units modulo $`N`$. A failed prime-unit test
returns a proper gcd factor. No unit hypothesis on $`r\bmod N`$ is needed.
The linear form is the actual supplied $`G(X,Y)=QX-rY`$.

Compute $`r^{-1}\bmod Q`$ once. For each parent set

$$
                b_{0,i}=[r^{-1}p_i]_Q,
                     \qquad 1\le b_{0,i}<Q.
$$

Choose any desired denominator parity $`\epsilon_i\in\{0,1\}`$.
Since $`Q`$ is odd, exactly one $`k_{0,i}\in\{1,2\}`$ makes
$`b_{0,i}+k_{0,i}Q\equiv\epsilon_i\pmod2`$.
If this denominator is not divisible by $`p_i`$, use $`k_i=k_{0,i}`$;
otherwise use $`k_i=k_{0,i}+2`$. The second choice cannot also be divisible
by $`p_i`$, because their difference is $`2Q`$ and $`p_i`$ is an odd prime
different from $`Q`$.

Return

$$
 b_i=b_{0,i}+k_iQ,\qquad
 a_i=(rb_i-p_i)/Q,\qquad P_i=(a_i,b_i).
$$

The numerator is divisible by $`Q`$ by construction. Thus the algorithm is
deterministic and never rejects an admissible supplied parent.

## 2. Exact arithmetic, clustering and determinants

Each returned point satisfies

$$
 Q<b_i<5Q,\qquad 0<a_i<b_i,\qquad a_i<5r,
 \qquad G(P_i)=-p_i,\qquad \gcd(a_i,b_i)=1.
$$

Indeed $`rb_i>Q>p_i`$, while $`r<Q`$ gives $`rb_i-p_i<Qb_i`$.
A common divisor of $`a_i,b_i`$ divides $`p_i`$; the chosen denominator
is not divisible by that prime. The cofactor in $`-G(P_i)=p_i z_i^2`$
is therefore the explicit square $`z_i^2=1`$.

The exact slopes obey

$$
 \frac{a_i}{b_i}=\frac rQ-\frac{p_i}{Qb_i},\qquad
 \frac rQ-\frac{P_{\max}}{Q^2}<\frac{a_i}{b_i}<\frac rQ.
$$

All points lie in this one interval without angular rejection. If
$`5P_{\max}<Q`$, its width is smaller than $`1/(5Q)`$.
For $`D_{ij}=a_i b_j-a_j b_i`$,

$$
 QD_{ij}=p_jb_i-p_ib_j,\qquad
             0<|D_{ij}|<5P_{\max},\qquad
             \gcd(D_{ij},p_ip_j)=1\quad(i\ne j).
$$

For example, modulo $`p_i`$ the right side is $`p_jb_i\ne0`$.
This proves that $`p_i`$ does not divide $`D_{ij}`$, and also proves
$`D_{ij}\ne0`$. The size bound follows because both positive products
on the right are smaller than $`5QP_{\max}`$.

Reducing the same identity modulo two gives

$$
                  D_{ij}\equiv b_i-b_j\pmod2.
$$

Consequently opposite denominator parities give an odd determinant.
Assigning at least one point parity opposite to a fixed anchor makes the
gcd of its determinants odd. This does not make every pair determinant
odd when the number of points grows.

Without prescribed parities, testing the two shifts $`k=1,2`$ instead
gives $`Q<b_i<3Q`$, $`a_i<3r`$ and $`|D_{ij}|<3P_{\max}`$.
The parity-preserving version above is the selected general construction.

## 3. Complete cost and the retained private law

Let $`L`$ be the bit length of the written input, including the list of
parents. Every integer computed above has $`O(L)`$ bits; more precisely the
coordinates have $`O(\log(Q+1))`$ bits. One extended gcd acquires the inverse,
and each parent uses a bounded number of modular products, divisions and gcd
or divisibility tests. The complete deterministic work is polynomial in
$`m,\log N,\log Q`$, including primality/unit verification if these records
are not supplied. No large factorization oracle is used.

A prime environment $`Q`$ may instead be acquired by the already charged
prime-interval sampler, with $`Q>P_{\max}`$ tested. The point construction
works for every admitted $`r`$; it has no exceptional-environment event.
For the old setup interval, $`Q\in(3M/4,M]`$ and
$`r\in(M/2,3M/4]`$, its coordinates are $`O(M)`$. Its denominators exceed
$`Q`$, and its values $`-G(P_i)=p_i`$ are much smaller than the previous
numerator rectangles. If a later argument requires $`a_i/b_i\le11/12`$,
the sufficient public condition $`r/Q\le11/12`$ can be imposed separately;
for instance $`r\in(M/2,5M/8]`$ guarantees $`r/Q\le5/6`$.

Suppose the original public rows are products of these verified parent
labels and have retained private roots. This procedure uses only those
public labels and public environment data, so it preserves their actual
conditional private law. It creates no new independent direction merely
by using a parent again. In particular,

$$
                         G(P_i)/G(P_j)=p_i/p_j.
$$

If a later acquired common field supplies the corresponding atom ratio,
the rational square-cofactor correction is exactly one. This identity does
not provide that common field or a relation among the original rows.
Unit checks for additional denominators or determinants needed by a later
field map remain explicit obligations; this point theorem does not assert
that $`b_i`$ or $`D_{ij}`$ is a unit modulo $`N`$.

## 4. What angular sampling would have cost in the old prime-root law

For one parent in the earlier square-cofactor source, the accepted prime-root
population has size $`\Theta(M/(\sqrt p\log M))`$ on its proved good event.
Width-$`1/V`$ slope bins number $`\Theta(V)=\Theta(M)`$. Thus the finite
angular sampler's richness condition cannot be inferred from that count.
In the full parent-congruence polygon, whose population is
$`\Theta(M^2/p)`$, these square-cofactor points have density only
$`\Theta(\sqrt p/(M\log M))`$.

For a fixed angular bin, rejecting prime-root proposals outside it is exact,
but its cost depends on that parent's actual bin population. Counting the
underlying congruence polygon by affine floor sums does not count the
additional prime-square condition. For several prescribed parents, separate
whole-box counts also give no lower bound on a common occupied bin: these
are different eligible sets, rather than repeated requests from one set.

The deterministic operation above replaces that unresolved conditional
sampling step. It does not transfer the old point law, separated-point
coefficient acceptance, common-value compatibility, signature, useful rank
or a complete factoring bound.

The [calibrated value bound](calibrated-prime-target-bound.md) now gives
an exact check on that completion. If a primitive irreducible degree-$`d`$
form has one real embedding, the actual root modulo $`N`$, at least
$`(d+3)/2`$ of these points at one positive value, and global-unit
atom ratios, then $`N\le(2P_{\max})^d`$. The guarded short-parent
schedule violates this inequality at its chosen degree. Larger
parents and different atom constructions require their own analysis.
The [formal scope](deterministic-parent-formalization.md) separates
the checked arithmetic from these ordinary source conclusions.
