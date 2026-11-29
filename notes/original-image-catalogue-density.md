# Exact density bound for matching the quadratic catalogue to original images

For the canonical normalized source, matching the complete quadratic
atom catalogue only to the original seed images has a small,
explicitly bounded useful-outcome probability. The bound includes
proper matching gcds, not just full-modulus matches. It counts actual
outcomes under the acquired seed law; it is not a count of available
unit directions or primes.

This is an ordinary theorem about this specified matching operation.
It is not a lower bound for factoring, and it does not cover a general
public monomial pool or the source's earlier factor exits.

## 1. Fixed input, actual source law and the specified operation

Fix $N=pq$ for distinct odd primes, $s\ge3$, and $h\ge0$.
Use the actual
[canonical normalized field](normalized-helper-ratio-source.md),
with independent uniform unit seeds and exposed square images

$$
                 R_1,\ldots,R_s\ \text{independent uniform in }
                 G=\mathrm{QR}_N.
$$

This is the law on reaching the complete seed-batch output. A
proper gcd in seed acquisition, or a factor obtained by the source's
deterministic preprocessing, is a separate successful exit. The
argument does not condition on later catalogue tests or rejection
events. Conditional on any preceding history under which a new
batch has this same independent uniform law, the proof applies
without change.

Write

$$
 \begin{gathered}
 F(Y)=2+(Y+N)^2J(Y)H(Y)(Y+t),\\
 H(Y)=\prod_{i=1}^s(Y^2+C_iY-1),\\
 C_i\equiv R_i\pmod N,\qquad
 J(Y)=\prod_{j=1}^h(Y+N(2j+1)),\\
 t\prod_iR_i\equiv-\prod_iR_i-2\pmod N.
 \end{gathered}
$$

Acquire the complete integer catalogue from
[the normalized quadratic atom theorem](complete-normalized-quadratic-atoms.md).
For every catalogue coefficient $C$, compare its image with each
original $R_i$ using $\gcd(C-R_i,N)$. A proper gcd returns a
factor; every full match may retain its actual unit row and standard
original-seed incidence column. Keep the original kernel helpers,
and compute the exact projected relation lattice of those rows.

Call an outcome useful if this operation returns a proper matching
gcd or obtains positive projected seed-relation rank. Other factor
algorithms, arbitrary new units, and matching to additional monomials
are not part of the operation being bounded here.

## 2. The exact polynomial condition for every additional match

Put

$$
 \begin{aligned}
 R_F(X)&=\mathrm{Res}_Y(F(Y),Y^2+XY-1),\\
 M_-(X)&=\prod_i(C_i-X),\\
 Q_F(X)&=\frac{R_F(X)-4}{\prod_i(X-C_i)},\\
 T(Y)&=Y^s(Y+N)^2J(Y)(Y+t),\qquad m=s+h+2.
 \end{aligned}
$$

The quotient $Q_F$ is an actual integer polynomial. The trace/norm
identity from the catalogue theorem is

$$
 Q_F(X)=(-1)^s\left(2\mathrm{Tr}_{q_X}(T)
                   +M_-(X)\mathrm N_{q_X}(T)\right),
 \qquad q_X(Y)=Y^2+XY-1.
$$

The proved $s\ge3$ pruning excludes norm $-4$ catalogue values.
Thus every noncanonical catalogue coefficient, meaning
$C\notin\{C_1,\ldots,C_s\}$, satisfies $Q_F(C)=0$ exactly.

Let $\ell$ be either $p$ or $q$. If such a $C$ matches $R_i$
modulo $\ell$, then $Q_F(R_i)=0$ in $\mathbb F_\ell$.
This is a necessary event for every noncanonical match at that
prime simultaneously; it does not require a union bound over
catalogue coefficients.

Define the integer trace polynomials

$$
 L_j(X)=\mathrm{Tr}_{q_X}(Y^j),\quad
 L_0=2,\quad L_1=-X,\quad
 L_{j+2}=-X L_{j+1}+L_j.
$$

For every $j\ge1$, $L_j$ has degree $j$ and leading coefficient
$(-1)^j$. Modulo $N$, the actual polynomial $T$ becomes
$Y^m(Y+t)$. Also $M_-(R_i)=0$. Since two is invertible,
$Q_F(R_i)=0\pmod\ell$ therefore requires

$$
                  L_{m+1}(R_i)+tL_m(R_i)=0\pmod\ell.
$$

Write $P_{-i}=\prod_{j\ne i}R_j$. Multiplying by the unit
$R_iP_{-i}$ and using the actual defining congruence for $t$
gives the necessary scalar equation

$$
 E_i(R_i)=0,\qquad
 E_i(X)=XP_{-i}\bigl(L_{m+1}(X)-L_m(X)\bigr)-2L_m(X).
$$

After fixing all other public images, this is a nonzero polynomial
over either prime field, of degree exactly $m+2$ and leading
coefficient $(-1)^{m+1}P_{-i}$. That coefficient is a unit.
The statement remains valid when the degree exceeds the
characteristic; the root-count bound can simply be clipped at one.

The initialized trace recurrence, its root evaluation, the actual
filter degree and its finite root count are
[checked in Lean](catalogue-trace-filter-formalization.md).
The resultant specialization, source law and probability composition
remain ordinary proofs.

## 3. Bound including proper matching gcds

Let $D=m+2=s+h+4$ and put

$$
                  \omega_N=\frac{2}{p-1}+\frac{2}{q-1}.
$$

Conditional on all other seed images, $R_i$ is uniform on
$\mathrm{QR}_\ell$, which has $(\ell-1)/2$ elements.
A nonzero degree-$D$ polynomial has at most $D$ roots in the
field. Consequently

$$
 \Pr(E_i(R_i)=0\pmod\ell)
              \le\min\left\{1,\frac{2D}{\ell-1}\right\}.
$$

Summing over $i$ and the two primes bounds every noncanonical
match at either prime by $sD\omega_N$. This already includes
proper matching gcds; no independence between those events is used.

For canonical catalogue atoms $C_j$, a comparison against $R_i$
with $i\ne j$ can share a prime only when $R_i=R_j$ at that
prime. The probability for each unordered pair is at most
$\omega_N$. The comparison of $C_i$ with its own image is always
a full match and returns the already supplied canonical unit.

Outside these two kinds of events, the only retained rows are the
original canonical units and helpers, possibly copied with the same
incidence columns. The
[canonical independence theorem](normalized-seed-relation-rank.md)
gives zero projected seed rank, and such identical-incidence copies
cannot add a direction. There is also no proper matching gcd.
It follows that the specified operation has useful-outcome
probability at most

$$
 \boxed{\displaystyle
  \Pr(\text{useful outcome})\le
  \min\left\{1,\left(s(s+h+4)+\binom{s}{2}\right)
       \left(\frac{2}{p-1}+\frac{2}{q-1}\right)\right\}.}
$$

The bound is uniform over the actual catalogue computation and
does not assign a distribution to its integer roots or to terminal
CRT representatives. If an augmented useful score is the acquired
rank on continuation and $s$ on a proper matching-factor exit,
its expectation is at most $s$ times this probability bound.

## 4. Sharper bound for full-modulus matches alone

The two CRT coordinates of an independent uniform $R_i\in G$
are independent, even after fixing all the other seed images.
Thus

$$
 \Pr(E_i(R_i)=0\pmod p\ \text{and}\ E_i(R_i)=0\pmod q)
       \le\frac{D^2}{|G|}.
$$

A canonical cross-image collision modulo the full $N$ has
probability exactly $1/|G|$. Therefore the event of any
noncanonical full image match or canonical cross-image full
collision has probability at most

$$
             \min\left\{1,
             \frac{s(s+h+4)^2+\binom{s}{2}}{|G|}\right\}.
$$

This sharper expression omits proper matching-factor exits;
it must not replace Section 3 when bounding the complete
specified operation.

## 5. Interpretation and limits

All catalogue and matching work remains polynomial in the expanded
field, the original-image pool size and $\log N$. The small
probability bound is not an unpaid acquisition step: it is an
upper bound on the useful event after those operations have
actually been acquired. For polynomial $s,h$ and balanced large
prime factors, the displayed bound is correspondingly small.
No balanced-factor assumption is needed for the exact formula.

The scale $n/\log n$ for a count of available directions cannot
by itself supply a useful-outcome rate. Here the relevant estimate
comes from explicit nonzero polynomials under the actual public
source law. Adding original-image matching tests does not convert
their number into independent opportunities with a presumed
constant success probability.

This theorem does not classify the remaining integer norm-$4$
targets and does not bound matching to an arbitrary public
monomial pool. It also does not bound source-preprocessing or
unit-sampling factor exits, selected common-field component
events, unrelated factoring algorithms, or fresh source laws
obtained by changing the geometry. Conditioning on a later
public acceptance event can change the conditional probability;
that acceptance and its full cost must then be charged separately.
No general factoring lower bound follows.
