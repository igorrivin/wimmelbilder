# Public root readout from commuting square matrices

The [Fourier order-fiber reader](order-fiber-fourier-readout.md)
needs only a finite matrix representation. A number field,
integral global roots and an order are not necessary inputs.
This note gives the exact replacement interface and its paid
deterministic readout.

The new source obligation is still substantial: construct the
matrices from the public seed squares while preserving the
saved private-root law. The universal tensor representation
does not by itself satisfy the useful representation condition.

## 1. A completely verifiable modular input

Let $N=pq$ for distinct odd primes and put $R=\mathbb Z/N\mathbb Z$.
Supply positive integers $a,k$, unit square images
$R_1,\ldots,R_k\in\mathrm{QR}_N$, and public matrices

$$
 M_i\in\mathrm{Mat}_a(R),\qquad
 M_i^2=R_iI_a,\qquad M_iM_j=M_jM_i.
$$

Unit status and all matrix square and commutation identities are
checked by ordinary matrix arithmetic modulo $N$. The matrices may depend on the
public squares and public randomness, but their acquisition and
selection must precede any use of the saved private roots.
There is no promise of irreducibility, a field interpretation,
integral lifts of matrix square identities or a nonsingular
defining polynomial.

Trial-divide by primes at most $a$, retaining any proper factor.
The work is polynomial in $a$ and $\log N$, hence in the expanded
matrix input. On the remaining branch $p,q>a$. The input
$a\times a$ matrices act on the free module $R^a$.

The square images come with saved roots $X_i^2=R_i$, which
establish their square status without revealing them to the
public matrix constructor. For subsequent factor probabilities,
require that their signs at $p$ and $q$ are two independent
uniform binary vectors of length $k$, conditional on all public
preparation. Publicly acquired independent parity rows on
original full-root fibers suffice. The deterministic algebraic
operation below does not need or inspect these saved roots.

## 2. The actual weighted sign spaces

At $\ell=p$ or $q$, every $M_i$ is diagonalizable: its polynomial
$Z^2-R_i$ splits into two distinct roots in $\mathbb F_\ell$.
A commuting family of these matrices is simultaneously
diagonalizable. One elementary proof decomposes into the two
eigenspaces of the first matrix, observes that all other matrices
preserve them, and repeats on those subspaces.

Choose reference roots $r_{i,\ell}$ for this proof only.
The simultaneous eigenspace with sign label
$u\in\mathbb F_2^k$ has an integer multiplicity

$$
 w_\ell(u)\ge0,\qquad
 \sum_u w_\ell(u)=a.
$$

Let $S_\ell$ be its positive support. The generated commutative
operator algebra

$$
 \mathcal C=R[M_1,\ldots,M_k]\subseteq\mathrm{Mat}_a(R)
$$

has reduction

$$
 \mathcal C_\ell\simeq\mathbb F_\ell^{S_\ell},
 \qquad \dim\mathcal C_\ell=|S_\ell|\le a.
$$

Indeed the joint spectral projectors are the products of
$(I_a\pm M_i/r_{i,\ell})/2$. They lie in the generated algebra,
so every function on the occupied sign labels is present.
This is a proof of the structure, not an algorithm using the
unknown primes or the reference roots.

The trace used throughout this note is the **module trace**
on $R^a$, rather than the regular trace of $\mathcal C$.
For a parity mask $e$ it gives

$$
 z_e=\mathrm{Tr}_{R^a}\!\left(\prod_iM_i^{e_i}\right)
     =r_{e,\ell}\widehat w_\ell(e)\pmod\ell,
 \qquad
 \widehat w_\ell(e)=\sum_u w_\ell(u)(-1)^{e\cdot u}.
$$

The Fourier count is an integer in $[-a,a]$. Since $\ell>a$,
it is zero modulo $\ell$ exactly when it is the integer zero.
On $\mathcal C_\ell$, the trace pairing is

$$
 \langle f,g\rangle
        =\sum_{u\in S_\ell}w_\ell(u)f(u)g(u).
$$

Every positive weight belongs to $\{1,\ldots,a\}$ and is a unit
in $\mathbb F_\ell$. The pairing is therefore nondegenerate.
This is precisely where module multiplicities must be retained.

## 3. A deterministic public root from degree nondivisibility

For any mask $e$, the magnitude scan of the
[Fourier reader](order-fiber-fourier-readout.md#2-one-trace-yields-a-public-root-or-a-factor)
applies unchanged. Compute $R_e=\prod_iR_i^{e_i}$ and $z_e$.
A proper $\gcd(z_e,N)$ factors. A gcd equal to $N$ means that
both integer weighted Fourier counts vanish. Otherwise test

$$
                 \gcd(z_e^2-t^2R_e,N),\qquad 1\le t\le a.
$$

The actual nonzero magnitude at $p$ occurs in this list.
It yields a proper factor or a gcd equal to $N$, in which
case $y_e=z_e/t$ is an acquired public root of $R_e$.
All divisions are by verified units. No multiplicity or
reference root is supplied to the algorithm.

Suppose $2^k\nmid a$. Put $h=v_2(a)+1\le k$ and choose any
$h$ original coordinates. Their marginal multiplicities
$n_u$ are nonnegative integers of total $a$. If all nontrivial
Walsh coefficients vanished, inversion would give
$n_u=a/2^h$ for every $u$, contrary to $2^h\nmid a$.
Therefore the at most

$$
                           2^h-1\le2a-1
$$

nonzero masks on these coordinates contain an active trace.
Their deterministic scan acquires a proper factor or a public
root of a nonzero seed parity in polynomial expanded work.
In particular $a<2^k$ is a sufficient, but not necessary,
degree condition.

## 4. Acquire the full weighted Fourier span

The entire weighted Fourier-span root basis is also acquired
deterministically, even when $2^k$ divides $a$.

First construct a monomial basis of the actual generated
algebra. Regard matrices as vectors in the ambient free module
$R^{a^2}$. Start with $I_a$ and close a linearly independent
list under multiplication by each $M_i$. Gaussian elimination
uses gcd-tested pivots. A nonzero nonunit pivot gives a proper
factor of $N$; a unit pivot is inverted; a zero residual is
an exact dependence. Until a factor is found, independence
and dependence agree at both primes.

On a factor-free run, at most $c\le a$ monomials enter the
basis. Once closed under the generators, their span is exactly
$\mathcal C$. Retain the original basis monomials and their
parity labels. Since $M_i^2=R_iI_a$ with unit $R_i$, normalize
them as

$$
                 m_b=M^{e_b},\qquad e_b\in\mathbb F_2^k,
                 \qquad e_1=0,\qquad 1\le b\le c.
$$

At most $kc$ generator products are processed. The ambient
dimension is $a^2$, not an unpriced field degree; all pivots,
normalizations and matrix products have polynomial binary cost.
Different algebra dimensions at the two primes cannot be
silently identified: a failure of common rank gives a
nonunit pivot and a factor.

Enumerate the at most $(k+1)c^2$ parity masks

$$
                  e_b+e_{b'},\qquad
                  \epsilon_i+e_b+e_{b'},
$$

where $\epsilon_i$ is the $i$th coordinate vector. Ignore zero
and duplicate masks. Apply the trace and magnitude scan to
each. A proper gcd terminates. Otherwise retain the masks
with nonzero trace, their public roots, and a binary basis
of their span $V$.

We prove that $V$ is the full weighted Fourier span at both
primes. Write $L_i$ for multiplication by $M_i$ on the
$c$-dimensional monomial basis of $\mathcal C_\ell$. Put

$$
 G_{bb'}=\mathrm{Tr}_{\mathbb F_\ell^a}(m_bm_{b'}),\qquad
 (K_i)_{bb'}=\mathrm{Tr}_{\mathbb F_\ell^a}(m_bM_i m_{b'}).
$$

Then $K_i=GL_i$, and the weighted trace pairing makes $G$
invertible. Each entry is a tested mask trace times a known
unit product of the $R_j$.

If $v\in V^\perp$, set
$D_v=\mathrm{diag}((-1)^{v\cdot e_b})$ and
$\chi_i=(-1)^{v_i}$. The tested entries give

$$
                        D_vGD_v=G,\qquad
                        D_vK_iD_v=\chi_iK_i.
$$

Consequently $D_vL_iD_v=\chi_iL_i$. The linear map $\sigma$
represented by $D_v$ fixes one and respects multiplication by
every generator. It is the algebra automorphism
$M_i\mapsto\chi_iM_i$, which translates the support by $v$.

Support preservation alone is not enough. The first Gram
identity also gives

$$
 \mathrm{Tr}(\sigma x)
   =\langle\sigma x,1\rangle
   =\langle\sigma x,\sigma1\rangle
   =\langle x,1\rangle
   =\mathrm{Tr}(x).
$$

Evaluating this on the primitive idempotents shows that the
permuted multiplicities agree modulo $\ell$. They lie between
zero and $a<\ell$, so they agree as integers. Thus $v$ is in
the weighted stabilizer

$$
 \mathrm{Stab}(w_\ell)=
       \{v:w_\ell(u+v)=w_\ell(u)\text{ for every }u\}.
$$

Conversely, a weighted stabilizing translation induces the
sign automorphism and preserves module trace. Every tested
nonzero Fourier mask is therefore orthogonal to it. Fourier
inversion now proves

$$
                  V^\perp=\mathrm{Stab}(w_p)
                          =\mathrm{Stab}(w_q).
$$

Hence the computed $V$ is exactly the full weighted
Fourier-support span at both primes, not a supplied rank
premise. Trace gcd tests account for a mask nonzero at just
one prime by returning a proper factor.

If $r=\dim V$, each orbit under $V^\perp$ has size $2^{k-r}$,
and the integer weight is constant on it. Therefore

$$
                         2^{k-r}\mid a,\qquad
                         r\ge k-v_2(a).
$$

Moreover $r=0$ holds exactly when the weight function is
constant on the entire cube. That constant is a positive
integer because $a>0$. This zero case is certified by the
algorithm; it does not cause an indefinite search.

## 5. Private law, total cost and the changed source obligation

On a factor-free public acquisition, let $v_1,\ldots,v_r$
be the retained independent masks and $y_j^2=R^{v_j}$ their
public roots. Conditional on the complete public transcript,
the original private law makes

$$
                         X^{v_j}/y_j,\qquad1\le j\le r,
$$

independent uniform square roots of one modulo $N$.
All comparisons fail with probability exactly $2^{-r}$.
No private sign was used to acquire the matrices, select a
mask or obtain its public root.

The input checks, small-prime division, ambient $a^2$ basis
closure, at most $(k+1)c^2$ traces, at most $a$ magnitude
tests per trace and binary elimination are deterministic
polynomial work in the expanded matrices and $\log N$.
The input dimension $a$ and all written entries are charged.
There is no $2^k$ tensor construction hidden in this theorem.

For a complete history-uniform source with expected charged
proposal work at most $\mu$ and probability at least $\rho$
of reaching $r>0$, the full factoring cost is at most
$2\mu/\rho$. This charges every failed attempt to acquire
the matrices and all readout work. The sufficient event
$2^k\nmid a$ can replace $r>0$ when its probability is proved.
Earlier factor exits improve the bound. No positive value
of either source probability is established here.

The interface is strictly less demanding as a certificate:
only modular matrix square and commutation identities must
be supplied, rather than rational number-field roots with
integral-order acquisition. For example, a monic modular
quotient $R[T]/(f)$ of rank $a$ together with actual polynomials
$b_i$ satisfying $b_i^2\equiv R_i\pmod f$ gives the input by
multiplication matrices. No lift of these identities to
$\mathbb Q[T]$ is needed. This is a verifiable construction
format, not a method that already acquires such $f,b_i$ for
fresh independent images.

There is an important ineffective construction. Tensor the
standard two-dimensional representations of
$T_i^2-R_i$ for all $k$ coordinates. Its dimension is $2^k$,
every sign has weight one, and $r=0$. Direct sums of copies
give the same obstruction with constant positive weights.
Merely writing these universal matrices does not advance
the source. A useful new constructor must acquire a
nonuniform weighted representation, or a dimension with
$2^k\nmid a$, from the actual public images at a proved
fully charged rate while preserving their private fibers.

The [finite Walsh companion](binary-trace-mask-formalization.md)
already treats arbitrary integer counts, so it applies to the
weighted marginal nondivisibility argument. Simultaneous
diagonalization, the weighted trace identification, Gram proof,
matrix acquisition and complete factoring cost remain ordinary.
