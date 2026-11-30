# Repeated prime columns for a retained vector of squares

For a distinct odd semiprime $N$, let $n=\mathrm{bitlength}(N)$.
Given $k,m\ge1$, a source-or-factor algorithm acquires $k$ saved
private roots and $m$ distinct prime columns

$$
 (u_{1j},\ldots,u_{kj},v_j)\in(N/2,N)^{k+1},\qquad
 h_i^2=R_i=u_{ij}/v_j\pmod N.
$$

Every displayed coordinate is a known prime. The denominators
$v_j$ are distinct; coincidences between other coordinates are
allowed. Conditional on the complete public transcript, the saved
roots have the product of their $k$ full four-element fibers. The
expected work is $n^{O(k)}\mathrm{poly}(m)$, including the
finite fallback and every failed proposal. Thus
$k=O(\log^*n)$ permits $n^{O(\log^*n)}\mathrm{poly}(m)$ work.

This extends the [one-ratio repeated source](repeated-prime-coordinate-source.md).
The new operation replaces an entire shared-denominator column
without changing any of the saved ratios. It supplies $k$ private
directions, not $km$. It does not assert a useful field-admission
rate for the resulting columns. In particular, the public ratios
need not be independent, although their conditional private fibers
are a product.

Section 7 also gives a history-uniform version for any supplied
vector of unit squares: multiply each image by a fresh public
square, retaining its explicit correction. This version preserves
the original saved directions and has the same proved cost and
returned corrected-vector law.

## 1. Finite guards and the column count

Use the exact preprocessing of the
[full-size prime source](full-size-prime-seed-source.md).
On the remaining branch $N=pq$ for distinct odd primes, whose
values are not given to the algorithm. Put

$$
 A=(8n)^{k+1},\qquad I=(N-1)/2,
$$

and require

$$
                         N\ge2^{200},\qquad N\ge4Am.
$$

Below the first threshold, complete trial division is a charged
fixed finite fallback. If the second guard fails, trial division
uses fewer than $2\sqrt{Am}$ candidate divisors. Its bit work is
$n^{O(k)}\mathrm{poly}(m)$, so the complete statement covers
every requested output count. Computing $A$ and testing the guards
uses integers with $O(k\log n+\log m+n)$ bits.

Let $\mathcal P$ be the primes in $(N/2,N)$ and let $S=|\mathcal P|$.
There are exactly $I$ interval integers. All primes in this interval
are units modulo $N$, since a prime divisor of the odd composite
$N$ is at most $N/3$. The
[existing explicit interval estimate](full-size-prime-seed-source.md#1-finite-guards-and-polynomially-charged-fallback)
gives $S\ge N/(8n)$. Neither $\mathcal P$ nor $S$ is acquired or
enumerated by the algorithm.

For a vector $R=(R_1,\ldots,R_k)\in\mathrm{QR}_N^k$, define

$$
 \mathcal C_R=\{v\in\mathcal P:
                    [R_i v]_N\in\mathcal P\text{ for every }i\},
 \qquad n_R=|\mathcal C_R|.
$$

Each denominator determines its whole column uniquely. Partition
$\mathcal P$ into its four square classes, of sizes $S_a$. Counting
ordered columns within one class gives the exact identity

$$
 Z:=\sum_{R\in\mathrm{QR}_N^k}n_R
       =\sum_a S_a^{k+1}
       \ge\frac{S^{k+1}}{4^k}.
$$

The inequality is the finite power-mean inequality. Coordinate
coincidences are deliberately allowed, so no falling-factorial
correction is needed. Write

$$
                      K=|\mathrm{QR}_N^k|=(\varphi(N)/4)^k.
$$

These are proof quantities. The algorithm computes none of the
square classes, their populations, $n_R$, $Z$, or $\varphi(N)$.

## 2. Initial acquisition and its exact vector law

One initial proposal draws $v$ uniformly from the interval integers
and draws $h_1,\ldots,h_k$ independently and uniformly from
$\{1,\ldots,N-1\}$. Compute $u_i=[vh_i^2]_N$. Accept precisely
when $v,u_1,\ldots,u_k$ are prime interval members. On failure,
draw the entire tuple afresh. On success, retain the $h_i$ privately
and publish the column and $R_i=u_i/v\pmod N$.

Accepted $h_i$ are automatically units. A nonunit square multiplied
by an interval prime cannot be another interval prime. For the
exact reference law, do not preempt rejected private proposals
with a gcd factor exit; optional exits require the usual separate
source-or-factor accounting.

Each admissible column has exactly $4^k$ private preimages.
Consequently the literal initial success probability is

$$
 \frac{4^kZ}{I(N-1)^k}
       \ge\frac{S^{k+1}}{I(N-1)^k}
       \ge\left(\frac SN\right)^{k+1}
       \ge\frac1A.
$$

Every primality test is exact and polynomial in $n$; rejected
integers are not factored. Each proposal uses $k+1$ such tests and
polynomially many modular operations. The first column therefore
has expected work $A\mathrm{poly}(n,k)$.

Its exact returned vector law and first-column law are

$$
 \Pr(R=r)=\frac{n_r}{Z},\qquad
            v_1\mid R=r\text{ is uniform on }\mathcal C_r.
$$

This size bias is essential. For an externally supplied vector
whose images must remain unchanged, no comparable acquisition
claim is made. Section 7 obtains the actual size-biased law by
public square corrections instead.

For example, a fresh public flat denominator succeeds with
probability $n_R/I$. Under the actual initial vector law,

$$
 \mathbb E[I/n_R]
   =\frac{I\,\#\{r:n_r>0\}}Z
   \le\frac{IK}Z
   \le\frac{I\varphi(N)^k}{S^{k+1}}
   \le A.
$$

Thus whole columns can already be repeated with replacement at
the stated mean cost. The next construction acquires distinct
denominators with a complete restart bound.

## 3. A constant-mass set of vectors with many columns

For analysis only, set $T=Z/(2K)$ and call a vector good if
$n_R\ge T$. The actual initial law satisfies

$$
 \Pr(n_R<T)=\frac1Z\sum_{n_r<T}n_r\le\frac{KT}Z=\frac12.
$$

The count above also gives

$$
 T\ge\frac{S^{k+1}}{2\varphi(N)^k}
      \ge\frac{N}{2A}.
$$

The executable guard $N\ge4Am$ therefore ensures $m\le T/2$.
If a good vector has already produced $j<m$ distinct columns,
exactly $n_R-j$ fresh interval denominators are eligible and new.
At every reached history, the next public proposal succeeds with
probability

$$
 \frac{n_R-j}{I}\ge\frac{T}{2I}
       =\frac{Z}{4KI}\ge\frac1{4A}.
$$

Only the denominator must be compared with previous columns.
For each coordinate, multiplication by its unit $R_i$ is a
permutation, so denominators determine distinct whole columns.
There is no assertion of independence between the coordinates of
one column or between its primality tests.

## 4. Capped public completion and total work

Put

$$
              \ell_m=\mathrm{bitlength}(2m),\qquad L=8A\ell_m.
$$

An epoch acquires the initial column by Section 2, then requests
$m-1$ more columns. At each row it uses at most $L$ fresh uniform
interval denominator proposals, accepting only when all $k+1$
coordinates are prime and the denominator is new. A timeout
discards the entire epoch, including its saved roots, and starts
again with fresh randomness.

For a good vector, each reached row times out with probability at
most

$$
                (1-1/(4A))^L\le e^{-2\ell_m}
                            <2^{-\ell_m}<1/(2m).
$$

A conditional union bound gives completion probability at least
$1/2$ on the good vectors. Since those vectors have initial mass
at least $1/2$, a whole epoch succeeds with probability at least
$1/4$. For $m=1$ the completion loop is empty.

If $P(n)$ bounds exact primality and the required elementary
arithmetic, naive denominator comparisons give the unconditional
epoch mean bound

$$
 O\!\left(A(k+1)P(n)
       +mA\log(2m)\big((k+1)P(n)+mn\big)\right).
$$

Exact uniform interval sampling may use padded fair-bit rejection;
its expected overhead is paid. The cap counts interval proposals,
so this is an expected bit-work assertion, not a deterministic
bound on every random-bit path. Failed tests and timed-out epochs
are included.

Regenerating the entire epoch uses independent fresh randomness.
The total mean work is at most four times the unconditional epoch
mean. This does not assume that an epoch's duration and outcome
are independent: sum its expected cost over the geometric sequence
of events that it is reached. The fallback and the output cost are
within the same $n^{O(k)}\mathrm{poly}(m)$ bound.

## 5. Returned column law and private fibers

For an integer $t\ge m$, define

$$
 C_m(t)=\prod_{j=1}^{m-1}
              \left[1-\left(1-\frac{t-j}{I}\right)^L\right],
$$

and set $C_m(t)=0$ for $t<m$. For $m=1$ the product is empty.
Conditional on $R=r$, the probability that an epoch completes is
$C_m(n_r)$. At each stage all remaining denominators have equal
proposal mass, and the cap-completion probability depends only on
their number. Hence, conditional on $R=r$ and completion, the
ordered $m$ denominators are uniform without replacement in
$\mathcal C_r$. The terminal vector law is proportional to

$$
                            n_r C_m(n_r).
$$

It should not be replaced by the initial law $n_r/Z$ when applying
the output theorem.

The initial acceptance tests use each private root only through
its square. All later proposals, tests, cap decisions and field
choices can use only the public vector and columns. For every
fixed complete public transcript, replacing each saved $h_i$ by
any of the four roots of $R_i$ preserves that transcript and has
the same probability. The conditional private law is therefore
exactly the product of the $k$ four-root fibers, including when
some $R_i$ coincide. Public selection among returned columns
does not spend a private sign direction.

## 6. What this changes for subsequent arithmetic

The first batch of full-size shared prime coordinates already has
a [polynomial acquisition algorithm](full-size-prime-seed-source.md).
The new, differently biased source acquires many *joint*
representations of the same saved vector with a proved
$n^{O(k)}\mathrm{poly}(m)$ total cost. It can supply a list of
alternative anchor columns before selecting a field, or retain
that list for public selection after a field is acquired. It uses
no coordinate factorization, lattice reduction, prime enumeration,
or prime-residue equidistribution estimate.

Keeping every supplied image unchanged is not covered by a uniform
extension bound. Public square corrections remove that restriction
as proved next, but give no lower bound for a subsequent field or
norm condition. Conditioning on such an event changes the public
law and must be charged. Repeated columns carry the same $k$
private directions; neither the column count nor a tautological
relation among representations raises that rank.

The primes still lie in $(N/2,N)$ and therefore do not satisfy
the smaller-parent range of the existing complete descent. The
[one-value field sampler](planted-smooth-value-field-source.md)
does not turn all these alternatives into relations in one field.
Those source and field-admission requirements remain separate.
No new complete factoring bound is asserted here. The
[finite Lean companion](representation-reuse-formalization.md)
checks the actual fiber counts and weight identities used in the
cost proof; the source, conditional private law and restart analysis
remain ordinary mathematics.

## 7. Public square corrections at every reached state

Fix any reached public history and a supplied vector
$R_1,\ldots,R_k\in\mathrm{QR}_N$. Suppose its saved roots
$h_i$ have the product of the complete four-element fibers,
conditional on that history. The vector may have been chosen
adaptively, and its public distribution need not be the source
law of Section 2.

Replace the initial proposal by the following public computation.
Draw a flat interval denominator $v$ and independent public
integers $t_i\in\{1,\ldots,N-1\}$. Set

$$
                  u_i=[vR_it_i^2]_N.
$$

Accept precisely when $v,u_1,\ldots,u_k$ are prime interval
members, restarting this entire public proposal on failure. On
acceptance all $t_i$ are units; acquire their inverses by extended
Euclid. Publish the corrections $t_i$ and put

$$
                   R'_i=R_it_i^2=u_i/v\pmod N,
                   \qquad h'_i=h_it_i\pmod N.
$$

The latter multiplication uses the saved root only to retain its
corrected private record. Neither acceptance nor any public choice
uses that root. Run Sections 3--5 for the corrected vector $R'$.
If a completion row times out, discard only the new public proposal
and its tentative columns and corrections, then repeat with fresh
public randomness. The original $R,h$ can remain fixed throughout.

For every fixed supplied vector $R$ and every admissible prime
column, each equation

$$
                         t_i^2=u_i/(vR_i)\pmod N
$$

has exactly four roots: its right side is a unit square because
both $u_i/v$ and $R_i$ are unit squares. Conversely, any accepted
proposal produces such a column. Thus the raw success probability
is exactly $4^kZ/[I(N-1)^k]$, independently of the supplied
vector and reached history. The corrected vector after the first
column has exactly the law $n_{R'}/Z$. After all $m$ columns it
has exactly the completion-weighted law

$$
              \Pr(R'=r)\ \text{ proportional to }\ n_rC_m(n_r),
$$

also independently of the supplied vector. The joint transcript
of the old vector and the public corrections is of course richer
than the corrected vector alone; no independence from that joint
transcript is asserted.

All previous cost estimates consequently hold conditional on every
reached history, with the same constants. They include all failed
public multiplier proposals and every timed-out column completion.
The old private fibers remain unchanged even conditional on these
failures: the complete public procedure is a function only of the
fixed old images and fresh public coins. Conditional on the final
transcript, multiplication by each displayed unit $t_i$ is a
bijection from the roots of $R_i$ to the roots of $R'_i$.
Therefore the corrected saved roots still have their full product
law. A public certificate for an original binary parity is recovered
from a corrected one by the exact legal division

$$
 \left(d'\big/\prod_i t_i^{b_i}\right)^2
       =\prod_iR_i^{b_i}\pmod N
 \quad\text{whenever}\quad
 (d')^2=\prod_i(R'_i)^{b_i}\pmod N.
$$

This gives an actual uniform source interface for aggregate seeds
as well. If binary rows $b_1,\ldots,b_\ell$ are independent and
$H_j=\prod_i h_i^{(b_j)_i}$, their images have the product of
$\ell$ complete root fibers conditional on the old public history.
Indeed, at each prime the sign map is the surjective binary linear
map with those rows. Public square corrections and column acquisition can be
applied to these aggregate images at
$n^{O(\ell)}\mathrm{poly}(m)$ conditional expected cost, and every
resulting parity certificate pulls back to the actual old seed rows.
If selected aggregate rows overlap, put
$z_i=\sum_j e_j(b_j)_i$ and divide the pulled-back root by
$\prod_iR_i^{\lfloor z_i/2\rfloor}$ to obtain the exact binary
parity $z_i\bmod2$.

There is also an exact squareclass transport for already supplied
field atoms. If $r_i$ has legal image $R_i$ in an acquired field,
replace it by $r'_i=t_i^2r_i$. This has image $R'_i$ and the same
global squareclass; its rational norm differs by the square
$t_i^{2[K:\mathbb Q]}$. It adds only polynomial coefficient length
and preserves the original legal modular denominators. Thus this
transport preserves the already acquired square kernels, including
the quadratic two-pass inputs. It does not create a new kernel
direction, and $r'_i$ need not remain a global unit when $r_i$ was
one. A construction requiring a particular unit, norm-value or
coefficient-window identity must check that additional condition.

In particular, reducing the number of aggregate rows is not itself
a completed shrinking-degree or shrinking-support descent: a useful
parity in the new field or pooled rational matrix still has to be
acquired. The positive conclusion here is the history-uniform
corrected prime-column source, with its explicit corrections,
complete work bound and retained original private directions.
