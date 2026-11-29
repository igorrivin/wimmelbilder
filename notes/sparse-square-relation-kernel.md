# A paid sparse kernel for square relations

The separated-prime construction can replace dense online elimination by
one deterministic sparse kernel computation on a fresh block of accepted
relations. This changes its complete expected cost to

$$
T_{\mathcal F}+\widetilde O\!\left(
\frac{h(A_H(N)+\mathrm{poly}(n))}{\rho_H}
+h^2\mathrm{poly}(n)\right).
$$

Reoptimizing the public prime bins gives the classical two-thirds-window
bound

$$
\mathbb E T_N\le
\exp\!\left((2/\sqrt3+o(1))\sqrt{\log N\log\log N}\right).
$$

The linear-algebra construction below specializes
[Wiedemann, *Solving Sparse Linear Equations Over Finite Fields*,
Section II, Algorithm 2, and Section III](https://www.enseignement.polytechnique.fr/informatique/profs/Francois.Morain/Master1/Crypto/projects/Wiedemann86.pdf).
It uses the original field $\mathbb F_2$, without a random projection,
extension field, preconditioner, or supplied kernel oracle. This is an
ordinary algorithm and cost proof, not an implemented engine or a Lean
complexity theorem. It is not a new best factoring bound: the established
[Lenstra–Pomerance comparison](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf)
has constant $1+o(1)$.

The [Lean companion](sparse-relation-kernel-formalization.md) checks the
actual padded operator, its iterated vectors and the nonzero kernel
obtained from a first monic dependence. It proves finite existence of
that dependence, but leaves the sharp dimension bound, coordinate
recurrence algorithm, probabilities and bit costs ordinary.

## 1. The actual matrix and a forced singular vector

Use the acquired prime base $\mathcal F$ of size $h\ge1$, after its gcd
tests against the fixed distinct odd semiprime $N$. Acquire $h+1$ fresh
positive smooth square relations by the
[paid batch algorithm](batched-square-relation-acquisition.md).
Their full exponent vectors give the matrix

$$
A\in\mathbb F_2^{h\times(h+1)},\qquad A_{ji}=e_{ij}\bmod2.
$$

Each column has at most $n=\mathrm{bitlength}(N)$ nonzero entries:
its underlying positive integer is below $N$, so it has fewer than $n$
distinct prime divisors. Write $D=h+1$ and let $\omega\le Dn$ be the
number of nonzero entries. Append a zero bottom row to obtain a square
matrix $B\in\mathbb F_2^{D\times D}$, and put $b=e_D$. Every vector
in $\mathrm{im}(B)$ has last coordinate zero, so $b\notin\mathrm{im}(B)$.

Let $m_b(X)$ be the monic polynomial of least degree annihilating $b$
under $B$. Its degree is between one and $D$. If $m_b(0)\ne0$, the
identity $m_b(B)b=0$ would express $b$ as an element of $\mathrm{im}(B)$.
Consequently $X\mid m_b$, and

$$
v=(m_b/X)(B)b
$$

is nonzero by minimality, while $Bv=0$ and hence $Av=0$. The task is to
compute this particular polynomial and vector at the claimed cost.

## 2. Saved powers and coordinate recurrences

Compute and save

$$
b,Bb,\ldots,B^{2D-1}b.
$$

Initialize $g=1$. Process the $D$ coordinates in fixed order, stopping
early if $\deg g=D$. The invariant is that the monic polynomial $g$
divides $m_b$. At a coordinate $i$, put $d=\deg g$. The saved scalar
sequence $s_j=(B^jb)_i$ yields

$$
r_j=\sum_{k=0}^{d}g_k s_{j+k}
    =(B^j g(B)b)_i,
\qquad 0\le j<2(D-d).
$$

All these terms are available: the largest power index used is
$2D-d-1\le2D-1$. The vector $g(B)b$ has minimum polynomial $m_b/g$,
so its degree is at most $D-d$. The scalar sequence has a monic minimum
polynomial $f$ dividing $m_b/g$. Berlekamp–Massey on the displayed
$2(D-d)$ terms therefore computes $f$. Set $g\leftarrow gf$.

Here the recurrence polynomial is in the **forward monic convention**.
If the usual connection-polynomial implementation returns register span
$e$ and $C_0=1,C_1,\ldots,C_e$, use
$X^eC(X^{-1})$. Retain the span even when $C_e=0$; a zero constant term
in the forward polynomial is essential for a singular matrix. An
identically zero sequence has $f=1$ and span zero.

For completeness, $2L$ terms suffice when a scalar sequence has
recurrence degree at most $L$: a fitted monic recurrence of degree
$e\le L$ has a residual sequence satisfying the original recurrence,
and its first $2L-e\ge L$ terms vanish. All its terms therefore vanish.
Minimality on the finite prefix agrees with minimality on the infinite
sequence in this setting.

Multiplying by $f$ kills coordinate $i$ of every shifted vector
$B^j g(B)b$. It preserves that property at coordinates already processed,
because polynomial multiplication is a linear combination of shifts.
After all coordinates, $g(B)b=0$. Since $g\mid m_b$, this proves
$g=m_b$. The early-stop case also gives equality, since both polynomials
are monic and $\deg m_b\le D$. No nonsingularity hypothesis was used.

## 3. Paid sequence and bit operations

Wiedemann's Algorithm 2 bounds this computation by
$O(D(\omega+D\log D\log\log D))$ field operations, with
$O(D^2)$ saved field elements. The following implementation details give
the needed bit bound without unit-cost indexed memory assumptions.

For each coordinate, all residual terms are one polynomial convolution.
If $S_i(X)=\sum_{j<2D}s_jX^j$ and
$\widetilde g(X)=\sum_{k=0}^d g_kX^{d-k}$, then

$$
r_j=[X^{j+d}]\,\widetilde g(X)S_i(X).
$$

There are at most $D$ such convolutions of length $O(D)$. Over
$\mathbb F_2$, encode coefficients as integer digits in a base larger
than $4D$, multiply the resulting $O(D\log D)$-bit integers, and reduce
each product digit modulo two. No coefficient sum reaches the digit
base, so there is no carry between encoded coefficients. Fast integer
multiplication gives total $\widetilde O(D^2)$ bit work for these
convolutions. The same fast-arithmetic source used for the batch trees
is [Bernstein, *Integer factorization*, Sections 3 and 14](https://swc-math.github.io/aws/2006/06BernsteinNotes.pdf).

For a scalar output of span $e_i$, Berlekamp–Massey costs
$O(D(1+e_i))$ binary field operations. Since each update increases
$\deg g$ by $e_i$ and the total degree is at most $D$, the sum of
these costs is $O(D^2)$. Naive multiplication of the successive factors
into $g$ also costs $O(D^2)$ in total. Zero-span coordinates are charged.

A sparse matrix-vector product can scan matrix entries sorted by column
along with the input vector, write their row-labelled contributions,
sort those contributions by row, and combine them by xor. Including
indices and sorting, its bit work is
$(\omega+D)\mathrm{poly}(\log D)$. Thus the saved powers cost
$D(\omega+D)\mathrm{poly}(\log D)$. Transpose their saved table once
by sorting indexed records; the coordinate sequences are then contiguous.
This costs $\widetilde O(D^2)$ bit work and avoids rescanning the entire
table separately for every coordinate. The final polynomial-vector
combination uses another $O(D^2)$ bit operations. Retained storage and
all its construction are paid.

Here $\omega\le Dn$ and $\log D=O(n)$. The complete deterministic
kernel computation therefore costs $h^2\mathrm{poly}(n)$ bit work.
Checking $v\ne0$ and $Av=0$ is cheap at the same scale. Full exponent
acquisition by trial division for these $h+1$ accepted relations also
costs $h^2\mathrm{poly}(n)$.

## 4. One fresh block per factoring trial

Select the relation from the nonzero binary kernel vector. The kernel
algorithm uses only exponent vectors; it does not inspect roots, sampling
durations, or auxiliary sampler data. Condition on all accepted residues
and on all roots except one in the selected support. The remaining root
is uniform on its four possibilities. It appears once in the modular
product, so exactly two possibilities yield a proper gcd. Each complete
trial has success probability $1/2$.

After a failed gcd, discard this block and start a fresh trial, retaining
the acquired prime base. No adaptive reuse of failed roots is needed.
The expected number of raw proposals to acquire $h+1$ accepted relations
is $(h+1)/\rho_H$; the final batch adds fewer than $h$ proposals. Thus a
trial costs, in expectation,

$$
\widetilde O\!\left(
\frac{h(A_H(N)+\mathrm{poly}(n))}{\rho_H}
+h^2\mathrm{poly}(n)\right).
$$

Fresh trials give the complete bound at the start. Their cost and success
within a trial need not be independent: the event of starting the next
trial depends only on preceding trials. Modular readout uses exponent
sums of size at most $(h+1)n$ and never writes the unreduced square root.
Every returned factor is verified. Even inputs and perfect squares use
the elementary preprocessing already specified in the batch construction.

## 5. Reoptimizing the separated bins

Keep $R=256$, $H=4\lceil\sqrt[3]{N}\rceil^2$, and the bins and finite
guards in [the separated-product proof](separated-prime-product-density.md).
Change only the public number of bins to

$$
J=\max\left(1,\left\lfloor
\sqrt{\left\lfloor n_H/(2\lceil\log_2n_H\rceil)\right\rfloor}
\right\rfloor\right),\qquad n_H=\mathrm{bitlength}(H),
$$

and retain
$Y=\lfloor((H-1)R^{J(J-1)})^{1/(2J)}\rfloor$.
Use trial division on the public exceptional branches $2H\ge N$,
$Y\ge N$, or an empty bin. Only finitely many inputs enter them.
The exact parameter construction still has polynomial bit cost.

Put $v_H=\log H$ and $t_H=\sqrt{v_H\log v_H}$. Now

$$
J=(1+o(1))\sqrt{v_H/(2\log v_H)},\qquad
\log h=(1/\sqrt2+o(1))t_H.
$$

The same labelled-product count gives

$$
2\log M\ge v_H-2J\log\log Y-O(J)
          =v_H-(1/\sqrt2+o(1))t_H,
$$

so $\rho_H\ge\exp(-(1/\sqrt2+o(1))t_H)$.
Both $h/\rho_H$ and $h^2$ now fit within
$\exp((\sqrt2+o(1))t_H)$. The base sieve and all other preparation
fit as well. Since $\log H=(2/3)\log N+O(1)$, this is the complete
expected bound stated above, with coefficient $2/\sqrt3$.

The gain here is a priced kernel algorithm and the consequent smaller
balance between relation acquisition and linear algebra. It acquires no
new residue-window sampler and leaves the proposed subthreshold
bootstrapping step open.
