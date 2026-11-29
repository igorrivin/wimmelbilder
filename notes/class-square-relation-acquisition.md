# Acquiring square relations in a quadratic class group

For every fixed semiprime $N$, the construction below has expected total
bit work

$$
 \mathbb E T_N\le
 \exp\!\left((1+o(1))\sqrt{\log N\log\log N}\right).
$$

It combines a raw factored-ideal proposal, elementary lattice counting,
split prime bins, shared smoothness testing and the deterministic sparse
kernel already described in this repository. The coefficient improves
our preceding $2/\sqrt3$ composition and agrees with the established
[Lenstra–Pomerance bound, Theorem 10.5](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf).
This is an ordinary algorithm and complexity proof. Its finite group
counting core is formalized separately; the complete bit bound is not
a Lean theorem or a numerical performance claim.

Throughout, logarithms in asymptotic estimates are natural. Parity and
an exact-square test handle even semiprimes and prime squares in
polynomial time. Hence write $N=p_1p_2$ with distinct odd primes, and
put $n=\mathrm{bitlength}(N)$ and $t_N=\sqrt{\log N\log\log N}$.
No factor of $N$ is an input to the algorithm.

## 1. The class square and its factor readout

Choose a known factored odd squarefree multiplier $c$ coprime to $N$.
Let $D=-cN$ when $-cN\equiv1\pmod4$, and $D=-4cN$ otherwise.
Then $D$ is a negative fundamental discriminant. Write $\Delta=|D|$
and $C$ for its ideal class group, represented by canonical reduced
primitive positive binary quadratic forms. Composition, inversion and
reduction take polynomial bit work in the encoded coefficients and
$\log\Delta$. After each composition, reduce again. The needed
algorithms and the ambiguous-form readout are given in
[Lenstra–Pomerance, Section 2](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf).

For every unramified split prime $\ell$ in a public base $\mathcal F$,
fix one prime ideal $P_\ell$ above it. Its conjugate represents
$[P_\ell]^{-1}$. An acquired class $I$ gives a reduced square

$$
 F=I^2=(a,b,d).
$$

If $a$ is supported on $\mathcal F$, its factorization and $b$ determine
signed integers $e_\ell$, with

$$
 I^2=\prod_{\ell\in\mathcal F}[P_\ell]^{e_\ell},
 \qquad |e_\ell|=v_\ell(a).
$$

The sign specifies which prime above $\ell$ occurs; it is read from
$b$ modulo $2\ell$. All forms used in this step are canonical, so the
row depends on $I^2$ alone. The prime base below contains only odd
unramified split primes. Ramified factors of $a$ fail the smoothness
test; a proper gcd with $N$ can instead finish the algorithm.

Acquire $h+1$ independent accepted rows, where $h=|\mathcal F|$.
Their parity matrix has a nonzero binary dependency $v$. Put

$$
 E_\ell=\sum_i v_i e_{i,\ell},
 \qquad
 A=\prod_i I_i^{v_i}\prod_\ell[P_\ell]^{-E_\ell/2}.
$$

Then $A^2=1$. Reduced forms of order dividing two are the ambiguous
forms: $b=0$, $b=a$, or $a=d$. In these cases the identities

$$
 D=-4ad,\qquad D=a(a-4d),\qquad D=(b-2a)(b+2a)
$$

give a coprime factorization of the odd part of $D$, after removing
powers of two and taking absolute values. Gcds of its parts with $N$
give a factor precisely when the parts separate $p_1,p_2$.

The finite group $K=\{x\in C:x^2=1\}$ maps onto those unordered coprime
factorizations with equal fibers. Exactly half of those factorizations
separate $p_1,p_2$: fixing the side of $p_1$, the side of $p_2$ is a
free binary choice. The other prime factors, from $c$, do not change
that fraction. This uses the explicit ambiguous-form map, rather than
a class-number computation.

## 2. A raw source with a proved class law

The [raw ideal source](raw-ideal-class-source.md) supplies the following
algorithmic statement. For a sufficiently large public power of two
$Q=\Delta^{O(1)}$, one proposal costs polynomial expected bit work in
$\log\Delta$ and either fails or returns a primitive ideal of norm
$q\in[Q,2Q)$ coprime to $D$. Every such actual ideal has exactly the
same raw probability

$$
                  \frac1{2Q(1+\log_2Q)}.
$$

Here is the source construction. Choose $j$ uniformly from
$0,\ldots,\log_2Q$. Generate a factored uniform integer
$u\in[2^j,2^{j+1})$, then use fresh randomness for a factored uniform
$v\in[1,\lfloor(2Q-1)/u\rfloor]$. Reject unless $uv\ge Q$ and
$\gcd(u,v)=1$, and retain with probability

$$
 \frac{2^j\lfloor(2Q-1)/u\rfloor}{2Q}.
$$

Each ordered coprime pair then has raw mass
$1/(2Q(1+\log_2Q))$. Thus $q=uv$ has mass proportional to
$2^{\omega(q)}$. The factors of $q$ are already known. Reject norms
sharing a factor with $D$, and norms having an inert prime divisor.
For the others, choose independently one of the two orientations at
each prime power. Exactly $2^{\omega(q)}$ primitive ideals have norm
$q$, so the orientation probability cancels the weight. Modular roots
are computed only at known primes. No root modulo $N$ is requested.
If a known prime factor of $q$ divides $N$, it is a verified factor;
this also handles $N\mid q$ without confusing it with a proper gcd.

Exact uniform factored integers have a polynomial expected algorithm;
see [Kalai's construction](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf).
All its retries, the extra range rejection, root computations and
class operations are included in the proposal cost. The algorithm
retains raw failures. It does not first condition on producing a class.

The class law follows by counting primitive lattice vectors in an
ellipse annulus, uniformly over all reduced forms. Specifically, the
number of eligible ideals in every class is between

$$
 (1-\varepsilon)\frac{\pi Q\delta_D}{\sqrt\Delta}
 \quad\text{and}\quad
 (1+\varepsilon)\frac{\pi Q\delta_D}{\sqrt\Delta},
 \qquad
 \delta_D=\frac6{\pi^2}\prod_{\ell\mid D}\frac\ell{\ell+1},
$$

with a public choice ensuring $\varepsilon\le1/3$. Moreover
$\delta_D\ge(6/\pi^2)/(1+\log\Delta)$. Consequently the raw mass
$\mu(x)$ of every class satisfies

$$
 \mu(x)\ge\frac1{\sqrt\Delta\,\mathrm{poly}(n)},
 \qquad \frac{\max_x\mu(x)}{\min_x\mu(x)}\le2.
$$

The count and its effective error are proved in the source note.
There is no class-number normalization, class-number lower bound or
mixing hypothesis in this argument.

## 3. Smooth square classes and an exact cancellation

Set $H=\lfloor\sqrt\Delta/4\rfloor$. For $J\ge1$ and $R=256$,
choose a power of two $Y$ such that

$$
                    Y^{2J}\le(H-1)R^{J(J-1)}.
$$

Let $\mathcal F_j$ be the split primes in
$(Y/R^{j+1},Y/R^j]$, put $h_j=|\mathcal F_j|$, and $M=\prod_j h_j$.
A word chooses one prime from each bin and forms the product of the
chosen oriented prime ideals. Its image in $C/C^2$ is used only in
the density proof, never computed by the algorithm.

Write $g=|C/C^2|=|K|$. Cauchy–Schwarz gives at least $M^2/g$ ordered
word pairs with the same image. Their product lies in $C^2$ and has
norm at most $H-1$. It is primitive: only the fixed orientation above
each rational prime occurs, so it has no rational integer ideal
divisor. After centering its middle coefficient, its form is already
reduced, since

$$
                  a\le H<\sqrt\Delta/2,
       \qquad d=\frac{b^2+\Delta}{4a}>a.
$$

Two such ideals in the same class therefore have the same canonical
reduced form. The boundary ambiguity $|b|=a$ cannot occur for $a>1$
coprime to $D$. Thus distinct actual norms among these products give
distinct classes. Unique factorization and disjoint bins bound each
norm's word-pair fiber by $2^J$, exactly as in the
[separated-prime-product argument](separated-prime-product-density.md).
There are at least $M^2/(g2^J)$ distinct smooth target classes in $C^2$.

Every target square has exactly $g$ preimages under $x\mapsto x^2$.
The raw source therefore accepts a smooth reduced square with probability

$$
 \rho\ge
 \frac{M^2}{g2^J}\,
 \frac{g}{\sqrt\Delta\,\mathrm{poly}(n)}
 =\frac{M^2}{2^J\sqrt\Delta\,\mathrm{poly}(n)}.
$$

The factor $g$ cancels before any normalization. Both the word pairs
and the class group serve as counting objects; neither is enumerated.
Integer-square norms may remain in this construction. The ambiguity
readout uses the class-square fiber, not a four-root integer-residue
argument that would require excluding them.

## 4. Acquiring the split bins

The [multiplier construction](split-bin-multiplier-density.md) proves
and prices the following choices. Fix $J$ from $N$ alone, with

$$
 J\sim\frac12\sqrt{\frac{\log N}{\log\log N}}.
$$

Generate a factored uniform $c$ from a public interval
$[1,L]$, with $\log L=O(t_N)$, and test oddness, squarefreeness,
coprimality and all the required split-bin populations. A polynomial
grid of power-of-two endpoints covers the choices for every possible
actual $D(c)$. Elementary character second moments show that all grid
bins have at least a quarter of their primes split with probability
$1-o(1)$. Odd squarefree multipliers have constant density, so the
combined public test accepts in constant expected trials.

The construction checks effective finite guards before rejection
sampling and uses direct factoring when a guard fails. All guards
hold for sufficiently large $N$, so this defines one total algorithm
without an unknown stopping condition. Sieving the largest base,
checking every multiplier and every prime root costs
$\exp((1/2+o(1))t_N)$ in expectation.

Crucially, $H$ and $Y$ are computed from the selected $\Delta$, not
from $N$ alone. The multiplier changes $\sqrt\Delta$ by a
subexponential factor; that factor must be present in the word norm
budget as well as in the class-source denominator. Uniformly over
accepted multipliers,

$$
 \log Y=(1/2+o(1))t_N,
 \qquad
 2\log M\ge\log H-(1/2+o(1))t_N.
$$

The preceding cancellation now gives

$$
        h\le\exp((1/2+o(1))t_N),
       \qquad \rho\ge\exp(-(1/2+o(1))t_N).
$$

## 5. Conditional success and complete expected work

Conditional on a reduced square $F_i$, the selected class $I_i$ ranges
over its full $K$-coset, with probability ratio at most two. Independent
raw proposals, accepted only by their square forms, produce independent
such conditional laws in a fresh block. The binary dependency is a
deterministic function of the exponent rows. Choose any one selected
index and condition on all other classes. Its contribution makes $A$
range over all of $K$, still with ratio at most two. Since half of $K$
gives a factor, the conditional probability of a factor is at least
$1/3$.

Use the existing [product/remainder tree](batched-square-relation-acquisition.md)
on batches of $h$ raw proposals, putting a dummy value at each failure.
It tests the leading coefficients for smoothness in
$h\,\mathrm{poly}(n)$ work per batch. Fully factor only the first
$h+1$ accepted leading coefficients, obtain their signed rows, and
compute the [sparse kernel](sparse-square-relation-kernel.md) in
$h^2\mathrm{poly}(n)$ work. The coefficients have $O(n)$ bits, so
each parity row has $O(n)$ nonzero entries. Store $I_i$ as its reduced
class throughout. The final class products and ambiguous readout also
fit within $h^2\mathrm{poly}(n)$.

The expected number of raw proposals, including the final batch, is
$O(h/\rho+h)$. Proposal durations need not be independent of their
outputs: each new raw proposal has a uniform polynomial conditional
mean cost before its random choices are made. Summing those conditional
means until the required number of accepted rows gives the stated
bound. Never select accepted rows by completion time or inspect their
unsquared classes when choosing the dependency.

Discard the whole block after a failed readout. Fresh blocks have
success probability at least $1/3$ conditional on the fixed accepted
multiplier. Restarting charges their entire cost, including correlations
between a block's duration and success. Early proper-factor exits can
be coupled to a virtual process that continues and treats those exits
as failures; the real algorithm stops no later. We do not condition
the class law on having avoided earlier factor exits.

Thus the complete bound, with base preparation paid once, is

$$
 T_{\mathrm{base}}+
       \mathrm{poly}(n)\left(\frac h\rho+h^2\right)
 \le \exp((1+o(1))t_N).
$$

## 6. What would make this a bootstrap

More generally, set $\log Y=(\beta+o(1))t_N$ at
$H\asymp\sqrt\Delta$. The bin calculation gives
$\rho\ge\exp(-(1/(4\beta)+o(1))t_N)$, so this proof has coefficient

$$
        \max\left\{\beta+\frac1{4\beta},\ 2\beta\right\}.
$$

Its minimum is one, attained at $\beta=1/2$. This is an optimization
of this particular upper-bound calculation, not a lower bound on
factoring algorithms.

Reducing the norm cutoff to $H\ll\sqrt\Delta$ reintroduces the
factor $\sqrt\Delta/H$ in the raw acceptance estimate. Repeating
Gauss reduction does not change the discriminant or remove that
factor. The next concrete contraction can discard the proposal's factorization
metadata. Every eligible primitive ideal is represented exactly once by
an integer pair

$$
 Q\le q<2Q,\qquad 0\le b<2q,\qquad \gcd(q,D)=1,
                 \qquad b^2\equiv D\pmod{4q}.
$$

Write $I(q,b)=(q,(-b+\sqrt D)/2)$ and impose the additional predicate

$$
 \mathrm{lead}(\mathrm{reduce}([I(q,b)]^2))
                     \text{ is supported on }\mathcal F.
$$

The form $(q,b,(b^2-D)/(4q))$ and its reduced square can be computed
without factoring $q$. The raw source proved above assigns the same
mass to every actual pair, so ordinary integer counts suffice; there
are no residual proposal weights in this canonical description. Its
ambient domain has $3Q^2-Q$ pairs. Counts and all binary-prefix counts
therefore have $O(n)$ bits, and $O(n)$ successive prefix queries suffice
for exact uniform unranking.

Conditioning only on the reduced square preserves every $K$-fiber and
the factor law. With a polynomial base, polynomial expected total
acquisition of these prefix counts would give polynomial expected
factoring. The factored source proves the current baseline; the proposed
counting procedure would not need to factor the sampled $q$. The missing
construction is the complete restricted count, including the modular
root mask and reduction predicate. Polynomial evaluation of those
predicates at one supplied pair does not supply their sum. This is the
shared contraction to improve, rather than merely reapplying the same
norm reduction.

### Eliminating the local reduction history

For the restricted target with leading coefficient at most
$H<\sqrt\Delta/2$, one can replace the reduction trace by a unique
short-vector predicate. This gives a concrete arithmetic form of the
remaining sum; it does not improve the complete cost above.

For a canonical pair $(q,b)$, put

$$
 c_0=(b^2+\Delta)/(4q),\qquad
 k=[-c_0b^{-1}]_q,\qquad B=b+2qk,
 \qquad C_0=(B^2+\Delta)/(4q^2).
$$

The inverse exists since $\gcd(q,D)=1$ and $b^2\equiv D\pmod q$.
The chosen $k$ makes $C_0$ integral. The square ideal has the form

$$
 f(u,v)=q^2u^2+Buv+C_0v^2
       =q^2\left(u+\frac{Bv}{2q^2}\right)^2
                              +\frac{\Delta v^2}{4q^2}.
$$

Its reduced leading coefficient is at most $H$ exactly when there is
a primitive integer vector with $v>0$ and $f(u,v)\le H$.
Such a vector is unique. Indeed two independent vectors have product
of their form values at least $\Delta/4$, by the determinant identity
for this quadratic form. Primitive parallel vectors differ only by
sign. A vector with $v=0$ has norm at least $q^2>H$, so choosing
$v>0$ removes exactly the sign ambiguity. Conversely, extend a short
primitive vector to an integral determinant-one basis and center the
middle coefficient. The resulting last coefficient exceeds its first,
so the form is reduced and its first coefficient is the short norm.

The chosen $Q$ gives $q^2>4H$. For fixed $v$, the interval for $u$ has length at most
$2\sqrt H/q<1$, so its only possible integer is obtained by nearest
integer rounding. The $v$ range obeys
$v\le2q\sqrt{H/\Delta}$, but it need not be scanned. With
$\alpha=B/(2q^2)$, the displayed form and AM–GM give

$$
 v|u+\alpha v|\le H/\sqrt\Delta,
 \qquad
 \left|\alpha-\frac{-u}{v}\right|<\frac1{2v^2}.
$$

Every primitive candidate is therefore a continued-fraction convergent
of the rational $\alpha$. One Euclidean chain acquires its
$O(\log q)$ candidates in polynomial bit work. The $H$-restricted
eligible ideal count is exactly the sum of the primitive, positive-$v$, smooth-short-norm
predicate over these candidates and over the canonical $(q,b)$ domain;
there is no reduction-path multiplicity.

The next possible sharing is across common continued-fraction prefixes
as $(q,b)$ varies. Their rational cylinders must retain the original
variable-modulus congruence and the lift from $b$ to $B$. Counting a
rational interval alone would drop those conditions. The local
convergent calculation is acquired; their correlated aggregate is the
remaining count.
