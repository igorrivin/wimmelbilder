# Public matrix probes for the thin binomial band

Let $N=pq$ with distinct odd primes $p<q$, and suppose
$p\le B<\min(2p,q)$. Put $d=B+1$ and work in $R=\mathbb Z/N\mathbb Z$.
On the basis $e_0,\ldots,e_B$, let $Je_i=e_{i+1}$ for $i<B$ and
$Je_B=0$. Define the public implicit matrices

$$
U=I+J,\qquad A=U^N-I.
$$

The [checked thin-band coefficients](semiprime-thin-binomial-band-formalization.md)
give the actual identity

$$
A=qJ^p,\qquad A^2=0,
$$

since $J^{2p}=0$ when $d\le2p$. This produces exact public probes of
the factor, but no fast acquisition of their values is asserted.

## 1. Ordinary spectral invariants discard the factor

The matrix $A$ is strictly lower triangular. Thus

$$
\mathrm{tr}(A)=0,\qquad
\det(\lambda I-A)=\lambda^d,\qquad
\det(I+sA)=1.
$$

More generally, a polynomial in $A$ is $aI+bA$, whose trace and
characteristic polynomial depend only on $a,d$. These ordinary
invariants do not identify the unknown shift or coefficient. The
prime-component ranks are $d-p$ modulo $p$ and zero modulo $q$;
acquiring such rank information is a different operation.

For a supplied vector $v$, the Krylov span of $A$ is contained in
$\langle v,Av\rangle$. Its two-state recurrence does not acquire
the vector $Av$. This is the same distinction as the unknown initial
state of the [affine singular-stride sequence](semiprime-singular-stride.md).

## 2. A rank-one determinant with exact value $q$

Let $u$ be the all-ones vector. Counting the actual nonzero entries of
the shift gives

$$
u^{\mathsf T}Au=q(d-p)=qd\pmod N.
$$

First compute $g=\gcd(d,N)$. Since $1\le d\le q<N$, every $g>1$
is a proper divisor. Otherwise $d$ is a unit in $R$, and set
$\alpha=d^{-1}$. The public rank-one perturbation satisfies

$$
\boxed{\qquad \det(U^N-\alpha uu^{\mathsf T})=q\pmod N.\qquad}
$$

Indeed $\det U^N=1$ and $(U^N)^{-1}=I-A$. The determinant lemma
therefore gives

$$
\det(U^N-\alpha uu^{\mathsf T})
 =1-\alpha u^{\mathsf T}(I-A)u
 =1-\alpha(d-qd)=q.
$$

All matrix descriptors and the unit test use only $N,B$. This is an
exact factor-or-determinant interface. Evaluating the compressed
determinant still requires the boundary scalar
$u^{\mathsf T}U^{-N}u$; the rank-one formula does not supply it.

There is a related two-state compression. Set $v=Au$ and
$M=A+uu^{\mathsf T}$. Then

$$
Mu=du+v,\qquad Mv=qd\,u.
$$

The update on these two named generators has matrix
$\left(\begin{smallmatrix}d&qd\\1&0\end{smallmatrix}\right)$.
It is an exact generated-module description even when the generators
are not a free basis. Its unknown entry $qd$ is precisely the scalar
that must be acquired; it is not free initialization data.

## 3. A reflected trace without normalization

Let $R_Be_i=e_{B-i}$ be the public reversal, and let $\varepsilon=0$
when $B$ is odd and $\varepsilon=1$ when $B$ is even. Directly from
the matrix entries,

$$
\mathrm{tr}(J^rR_B)=[r\le B\text{ and }r\equiv B\pmod2].
$$

The only possible diagonal entry has index $(B+r)/2$. Since $p$ is
odd, the thin band implies $p+\varepsilon\le B$ and the required
parity. Consequently

$$
\boxed{\qquad\mathrm{tr}(AJ^{\varepsilon}R_B)=q\pmod N.\qquad}
$$

This removes the normalization by $d$. Expanding its actual public
matrix power also identifies the readout exactly:

$$
\mathrm{tr}(AJ^{\varepsilon}R_B)
 =\sum_{\substack{1\le k\le B\\ k\text{ odd}}}\binom Nk\pmod N.
$$

Thus reflection preserves the relevant information, but its trace is
another weighted prefix contraction. A compact reversal tensor or a
short circuit for $U^N$ does not yet acquire that trace.

These identities make the branch distinction precise. Unreflected
nilpotent traces and determinants discard the factor; a rank-one
boundary or reflection retains it. Both retained probes still require
an actual scalar acquisition bound. They neither lower-bound arbitrary
contraction nor improve the existing paid factorial-block method.
No numerical computation or additional formalization is claimed here.
