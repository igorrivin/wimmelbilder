# Balanced prime coordinates with all private root fibers

For a semiprime $N=pq$ with distinct odd prime factors and every
requested integer $h\ge2$, a source-or-factor algorithm has
expected bit work $n^{O(h)}$, where $n=\mathrm{bitlength}(N)$.
On its source branch it returns $2h$ distinct known unit primes in

$$
I=(N/2,N),
$$

with an exact balanced sum

$$
\sum_{i=0}^{h-1}u_i=\sum_{i=h}^{2h-2}u_i+v.
$$

It retains $k=2h-1$ private roots $H_i^2=u_i/v\pmod N$.
Conditional on the entire public source transcript, all $4^k$ root
tuples have equal mass. The public coordinate law is correlated; it is
not the law of independently sampled prime ratios.

This is an unconditional acquisition theorem for these coordinates and
their root law. It does not acquire a maximal isotropic plane, a useful
squareclass kernel, or a better complete factoring bound.

## 1. Uniform private chart

First handle even inputs, prime powers, and the fixed finite range below
the prime-interval guard. On the distinct odd semiprime branch write

$$
N=pq,\qquad N\ge2^{200},\qquad
D=h(32n)^{2h},\qquad T=64h^2D.
$$

Trial divide through $\min(T,\lfloor\sqrt N\rfloor)$. If no factor
has been found, both unknown prime factors exceed $T$, and therefore

$$
                             N>T^2.
$$

An epoch draws $k-1=2h-2$ independent uniform private parameters modulo
$N$, divided into $h-1$ positive parameters and $h-1$ negative
parameters. Write

$$
Q=\sum_{i=1}^{h-1}s_i^2-\sum_{i=1}^{h-1}t_i^2,\qquad d=1+Q.
$$

Require $d$ to be a unit, and acquire its inverse. The chart is

$$
H_0=\frac{1-Q}{d},\qquad
H_i^+=\frac{2s_i}{d},\qquad H_i^-=\frac{2t_i}{d}.
$$

Its literal equation is

$$
                 H_0^2+\sum_i(H_i^+)^2-\sum_i(H_i^-)^2=1.
$$

Require every coordinate and $H_0^2-1$ to be units. For the reference
source, reject an epoch on any failed unit gate. Returning a proper gcd
instead is an additional terminal success.

The chart is bijective onto this unit-coordinate part of the split
quadric. Given a point there, its unique inverse parameters are

$$
                   s_i=H_i^+/(1+H_0),\qquad
                   t_i=H_i^-/(1+H_0).
$$

Indeed, $(H_0-1)(H_0+1)=H_0^2-1$ makes both factors units,
and the recovered chart denominator is $2/(1+H_0)$. These are ring
identities with actual unit inverses, so they hold modulo the composite
input as well as over its prime fields.

Each eligible point consequently has exactly one parameter preimage
among the $N^{k-1}$ equally likely parameter tuples. No separate
conditional uniformity assumption about quadric points is needed.
The successful epoch's parameters, $Q$, $d$, inverse and Euclidean
intermediates stay private. Its public output contains the squares
and the accepted prime coordinates.

## 2. The public prime gate

Independently draw an integer $v$ uniformly from $I$. Set

$$
R_i=H_i^2\pmod N,\qquad
u_i=\text{the least nonnegative residue of }vR_i\pmod N.
$$

Require $v,u_0,\ldots,u_{k-1}$ to be distinct primes in $I$.
All primality decisions use exact polynomial-time testing. Finally test
the displayed balanced sum as an **integer equality**.

For $h=2$, congruence of the two half-sums already implies equality:
both sums lie in $(N,2N)$. For general $h$, congruence alone allows
nonzero multiples of $N$; the explicit equality test is retained.

All of these tests depend only on the squares and public coordinates.
The parameters and roots remain private. Every epoch has polynomial
conditional mean bit cost in $n,h$, including exact interval sampling,
all failed gates and prime tests.

## 3. Count favorable prime tuples without a character oracle

The prime-interval estimate used by the
[full-size seed source](full-size-prime-seed-source.md) gives at least

$$
                              N/(8n)
$$

primes in $I$. They are automatically units modulo $N$. Partition
them into their four CRT quadratic-character classes, and let $A$
be a largest class. This is a proof device, not a set constructed by
the algorithm. Then

$$
                              |A|\ge N/(32n).
$$

Let $r_h(s)$ count ordered $h$-tuples from $A$ having sum $s$.
There are at most $hN$ possible integer sums. Finite
Cauchy–Schwarz gives the actual additive energy bound

$$
E_h(A)=\sum_s r_h(s)^2
       \ge\frac{|A|^{2h}}{hN}
       \ge\frac{N^{2h-1}}D.
$$

Every tuple counted by this energy supplies the exact balanced sum.
Since all its primes have the same two quadratic characters, each
ratio $u_i/v$ is a unit square modulo both prime factors of $N$.

Delete repeated coordinates. There are fewer than $2h^2$ pairs of
positions. Specifying an equality of two positions and the balanced
sum leaves at most $2h-2$ independent integer coordinates, so this
deletes at most

$$
                         2h^2N^{2h-2}
$$

tuples. This argument also covers positions on opposite sides of the
balanced sum: the common value is free and the remaining sum still
has a coefficient of absolute value one.

The chart gate fails exactly when $u_0\equiv v\pmod\ell$ for
at least one $\ell\in\{p,q\}$. For a fixed $\ell$, there are at
most $N^2/\ell+N$ choices of the pair $(u_0,v)$ satisfying that
congruence. The remaining balanced equation leaves at most
$2h-3$ further independent coordinates. Thus the union of the two
bad-chart events deletes at most

$$
N^{2h-1}(1/p+1/q)+2N^{2h-2}.
$$

Relative to $N^{2h-1}/D$, all deletions are therefore less than

$$
\frac{2D}{T}+\frac{(2h^2+2)D}{T^2}\lt\frac12,
$$

using $p,q>T$, $N>T^2$, $h\ge2$, and $D\ge1$. At least

$$
                         \frac{N^{2h-1}}{2D}
$$

distinct-coordinate, good-chart prime tuples remain.

## 4. Raw success and the exact private fibers

Each remaining prime tuple gives $4^k$ root tuples, because each
of its $k$ ratios has four roots modulo the distinct odd semiprime.
Their squares satisfy the split-quadric equation. The good-chart
gate depends only on $R_0$, so **all** these root choices lie in
the chart and have unique parameter preimages.

The complete raw proposal domain has size $N^{k-1}|I|\lt N^k$.
Consequently its reference source success probability is at least

$$
\frac{4^k}{N^{k-1}|I|}\frac{N^k}{2D}
                         \ge\frac1{2D}.
$$

Every admissible output tuple has exactly the same $4^k$ equally
likely private preimages. Conditional on the output, every private
root tuple therefore has the same mass. Independent retries preserve
this statement, including when the number and public outcomes of
earlier failed epochs are retained. A real implementation may stop
at any proper gcd; the reference rejection process supplies a coupling
which charges those earlier successful exits without conditioning its
source law on avoiding them.

## 5. Complete source cost and scope

The trial-division bound and inverse raw success bound satisfy

$$
              T=64h^3(32n)^{2h},\qquad 2D=2h(32n)^{2h}.
$$

Their bit lengths are $O(h\log n+\log h)$, and their numerical
sizes are $n^{O(h)}$. Trial division is stopped at
$\lfloor\sqrt N\rfloor$ when that is smaller, so that branch
also fits the stated bound. All rejected epochs have polynomial
cost, and at most $2D$ epochs occur in expectation. The fixed
prime-interval guard is handled by a charged finite fallback.
The complete expected source-or-factor work is therefore

$$
                                  n^{O(h)}.
$$

For $h=O(\log^{\ast} n)$ this is within $n^{O(\log^{\ast} n)}$.
There is no independent-uniform prime-ratio claim: the exact balanced
sum is part of the acquired joint law. In the corresponding signed
diagonal form, the all-ones vector is an acquired rational isotropic
vector. This does not supply a maximal isotropic plane or the remaining
useful relation frequency.

The finite companion [SplitSphereSource.lean](../formalization/Wimmelbilder/SplitSphereSource.lean)
checks the weighted stereographic identities, their actual inverse
certificates, root-square compatibility, finite additive energy, and
zero-carry criterion. Prime supply, deleted-tuple bounds, CRT root
counts, sampling interpretation, and complete bit costs above remain
ordinary mathematical proofs.
