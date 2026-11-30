# A planted linear equation and its local quotient dimensions

Let $N=pq$ for distinct odd primes, and put
$n=\mathrm{bitlength}(N)$. There is an exact polynomial-cost source
of public linear equations satisfied by retained unit roots. Its
likelihood ratio is $N$ per equation, although one coefficient row
contains $kn$ written bits. For one equation and $k=2n+1$ roots,
the corresponding finite algebra has unequal dimensions at $p$ and
$q$ with probability at least $3/4$.

These are source and dimension statements. The explicit finite algebra
has a presentation on $2^k$ basis elements before taking its quotient.
No polynomial-cost procedure for the required compressed dimension
comparison is supplied here.

## 1. An explicit source over the composite residue ring

Retain any units $h_0,h_1,\ldots,h_m$ modulo $N$, where $k=m+1$,
and publish $R_i=h_i^2$. For each of $r$ rows, independently choose
$c_1,\ldots,c_m$ uniformly modulo $N$ and set

$$
 c_0=-h_0^{-1}\sum_{i=1}^{m}c_i h_i\pmod N.
$$

Publish the complete coefficient row. Its equation is literal:

$$
                       \sum_{i=0}^{m}c_i h_i=0\pmod N.
$$

For each fixed retained tuple, the $m$ free coefficients give a
bijection onto the coefficient hyperplane. Thus every row satisfying
the equation has probability $N^{-m}$ and every other row has
probability zero. Under the comparison law in which all $k$
coefficients are independent and uniform, each row has probability
$N^{-k}$. The exact likelihood ratio is consequently $N$ on the
hyperplane and zero elsewhere. For $r$ independent rows it is $N^r$
on their common support.

The construction uses one retained unit inverse and $O(rk)$ modular
operations. With elementary arithmetic its work is polynomial in
$(n,r,k)$. The equations are acquired directly; they are not an
acceptance event of probability $N^{-r}$.

## 2. Extraction under the actual likelihood cap

Suppose initially that, conditional on the published squares, the
retained roots are independent uniform choices on their complete
four-element fibers. Let $\sigma\in\mathbb F_2^k$ be their relative
sign vector at $p$ and $q$. It is initially uniform.

For the comparison law, let $\pi(C)$ be the uniform law on full
coefficient matrices, independent of the retained roots. Let
$w(C,\sigma)$ be the joint mass under the planted source, restricted
to any admitted public output. The source calculation gives

$$
                  w(C,\sigma)\le N^r\pi(C)2^{-k}.
$$

Suppose the public output, before retained-root comparisons, contains
$u$ independent useful parity relations and their actual public
roots. Fix any fresh root-independent public reader coins first,
and average over them after the following calculation. For each
fixed public coefficient matrix and those coins, simultaneous
comparison failure is one affine fiber of size $2^{k-u}$.
Summing its joint mass, and then summing the normalized weights
$\pi(C)$, gives

$$
 \Pr(\text{admission and comparison failure})\le N^r2^{-u}.
$$

If raw admission has probability $q$, then

$$
                \Pr(\text{success})\ge q-N^r2^{-u}.
$$

This uses the likelihood ratio rather than the number $N^{rk}$ of
possible public coefficient matrices. In particular,
$N<2^n$ shows that

$$
 q\ge n^{-Bg(n)},\qquad
 u\ge rn+Bg(n)\log_2 n+1
 \quad\Longrightarrow\quad
 \Pr(\text{success})\ge q/2.
$$

If a complete attempted reader has mean work $\mu_N$, fresh attempts
then have expected work at most $2\mu_N/q$. Every root-dependent
choice beyond the planted rows needs its own likelihood accounting.
The linear equations alone do not supply these multiplicative
relations.

## 3. One row has an exact local counting law

For the rest of the note take $r=1$. Fix the retained unit tuple;
no average over it is needed. At a prime $\ell\mid N$, put

$$
 a_i=c_i h_i\in\mathbb F_\ell\quad(1\le i\le m),\qquad
 a_0=-\sum_{i=1}^{m}a_i.
$$

Multiplication by each $h_i$ is a bijection. Thus the $a_i$ with
$i\ge1$ are independent uniform field elements. Their collections
at $p$ and $q$ are independent by the Chinese remainder theorem.

Consider the finite algebra

$$
 A_\ell=
 \mathbb F_\ell[X_0,\ldots,X_m]\big/
 \left(X_i^2-R_i,\ \sum_{i=0}^{m}c_iX_i\right).
$$

Every $R_i$ is a unit square and $\ell$ is odd. Before the last
relation, the algebra is a product of $2^k$ copies of
$\mathbb F_\ell$, indexed by $X_i=\varepsilon_i h_i$ with
$\varepsilon_i\in\{1,-1\}$. The linear relation retains exactly
the factors where $\sum_i\varepsilon_i a_i=0$.

Opposite sign vectors form pairs. In each pair choose
$\varepsilon_0=1$. The equation becomes

$$
 \sum_{i=1}^{m}(\varepsilon_i-1)a_i=0
 \quad\Longleftrightarrow\quad
 \sum_{i\in S}a_i=0,\qquad
 S=\{i:\varepsilon_i=-1\}.
$$

Consequently, writing

$$
 Z_\ell=\#\left\{S\subseteq\{1,\ldots,m\}:
                          \sum_{i\in S}a_i=0\right\},
 \qquad d_\ell=\dim_{\mathbb F_\ell}A_\ell,
$$

we have the exact identity $d_\ell=2Z_\ell$.

Put $M=2^m-1$. Each nonempty subset sum is uniform on
$\mathbb F_\ell$. Distinct nonempty subsets have linearly
independent incidence vectors: a nonzero scalar multiple of a
nonzero $0/1$ vector with the same support must have scalar one.
Their two sums are therefore jointly uniform, so their zero
indicators are pairwise independent. The empty subset contributes
one deterministically. Hence

$$
 \mathbb E Z_\ell=1+\frac M\ell,\qquad
 \mathrm{Var}(Z_\ell)=\frac{M(\ell-1)}{\ell^2}.
$$

These are finite counting identities. They do not assume independent
zero indicators for three or more subsets.

## 4. Constant probability of unequal local dimensions

The two local counts are independent under the actual source law.
For $D=Z_p-Z_q$,

$$
 |\mathbb E D|=\frac{M|q-p|}{N},\qquad
 \mathrm{Var}(D)
 =M\left(\frac{p-1}{p^2}+\frac{q-1}{q^2}\right)
 \le\frac{M(p+q)}N.
$$

Since $\mathbb E D\ne0$, Chebyshev's inequality gives

$$
 \Pr(d_p=d_q)=\Pr(D=0)
 \le\frac{N(p+q)}{M(q-p)^2}
 \le\frac{N^2}{4M}.
$$

The last step uses $p+q\le pq=N$ and $|p-q|\ge2$.
Choose $m=2n$, so $k=2n+1$. Since $N<2^n$ is an integer,
$M=2^{2n}-1\ge N^2$. Therefore

$$
                         \Pr(d_p\ne d_q)\ge\frac34.
$$

An acquired unequal local dimension of a finite presented module
over $\mathbb Z/N\mathbb Z$ yields a proper factor by gcd-tested
linear algebra. This supplies a constant arithmetic admission law
for the displayed presentation.

## 5. The remaining operation is a compressed dimension comparison

Before imposing the linear equation, multiplication acts on the
squarefree monomial basis $\prod_iX_i^{e_i}$, $e_i\in\{0,1\}$.
There are $2^k$ such monomials. The quotient is the cokernel of
multiplication by $\sum_i c_iX_i$ on this algebra, so the matrices
have a concise tensor description but exponential order.

Writing those matrices or the sign-sum resolvent has exponential
cost at $k=2n+1$. Ordinary matrix elimination and black-box
matrix-vector methods on that full basis do not satisfy
$n^{O(g(n))}$ for slowly growing $g$.

There is a more specific limitation on an explicit minimal-polynomial
approach. For any nonzero $\tau\in\mathbb F_\ell$, the number of
nonempty subsets with sum $\tau$ has mean $M/\ell$ and variance
$M(\ell-1)/\ell^2$, by the same pairwise calculation. Chebyshev
and a union bound show that every field value is a subset sum
except on an event of probability at most

$$
                         \frac{(\ell-1)^2}{M}.
$$

When this coverage holds, multiplication by the linear form on the
full tensor algebra has every element of $\mathbb F_\ell$ as an
eigenvalue. Its minimal polynomial is exactly $T^\ell-T$.
Thus, except with probability at most
$((p-1)^2+(q-1)^2)/M$, every explicit monic annihilator over the
composite ring has degree at least $\max(p,q)\ge\sqrt N$.
Acquiring that annihilator explicitly is not the desired compressed
operation.

## 6. A deterministic comparison isolates the same cost issue

Unequal local dimensions also admit a deterministic short presentation.
Consider

$$
 B_N=(\mathbb Z/N\mathbb Z)[Y_0,\ldots,Y_{n-1}]
       \big/\left(Y_i^2-Y_i,\ \sum_{i=0}^{n-1}2^iY_i\right).
$$

At a prime $\ell\mid N$, Boolean assignments are binary expansions
of the integers from zero to $2^n-1$. Its dimension is therefore

$$
 \dim_{\mathbb F_\ell}(B_N\otimes\mathbb F_\ell)
                  =1+\left\lfloor\frac{2^n-1}{\ell}\right\rfloor.
$$

Put $T=2^n-1\ge N$. If $p<q$, then
$T/p-T/q=T(q-p)/N\ge2$. The two displayed dimensions are
consequently unequal. The presentation has $O(n)$ variables and
$O(n^2)$ coefficient bits, but its Boolean monomial basis still
has $2^n$ elements.

Thus unequal dimensions in a short presentation are available even
without a retained-root source or a probability estimate. An efficient
general rank procedure for such presentations would itself yield an
efficient factorization algorithm. The randomized dimension theorem
above must not be substituted for that missing procedure.

For the planted source, the constructive target remains either
enough efficiently acquired multiplicative relations under the proved
likelihood cap, or a directly priced operation that exploits its
specific algebra. A short presentation alone supplies neither.

The [Lean companion](planted-linear-source-formalization.md)
records the finite source and extraction statements checked
formally.
