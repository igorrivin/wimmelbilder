# Positive layered contraction with fixed boundary states

This note gives an acquired operation for a specific positive transfer
class. A fixed-boundary product of permanental compounds is exactly one
ordinary permanent of a polynomially larger, explicitly written matrix.
Its positivity is therefore decidable deterministically by matching.
This makes a proposed coupling of the two
[reviewed repositories](integer-factoring-half-rate-review.md) more
precise: the missing step for the [fine-collar query](polynomial-critical-step.md)
is an acquired positive representation of the actual query, not an
additional spectral-gap assumption once such a representation is supplied.

The construction is ordinary mathematics, not a local Lean theorem or
an implementation. It does not assert that the multiplication tensor or
the external half-rate evaluator belongs to the positive class below.

## 1. The supplied transfer word and its boundary entry

Let $r\ge1$, $L\ge1$, and $0\le k\le r$. Supply explicit
nonnegative rational matrices $A_0,\ldots,A_{L-1}$ of order $r$ and
two $k$-subsets $U,V\subseteq\{1,\ldots,r\}$. For $k$-subsets
$S,T$, define the permanental compound by

$$
                 P_k(A)_{T,S}=\mathrm{per}(A[T,S]).
$$

The target is the actual boundary entry

$$
 Z_{V,U}=\bigl(P_k(A_{L-1})\cdots P_k(A_0)\bigr)_{V,U}.
$$

Equivalently, with $S_0=U$ and $S_L=V$,

$$
 Z_{V,U}=\sum_{|S_1|=\cdots=|S_{L-1}|=k}
       \prod_{i=0}^{L-1}\mathrm{per}(A_i[S_{i+1},S_i]).
$$

The individual compound matrices need not be written. Their order can
be $\binom rk$. The input does include every entry of the $L$ base
matrices; a succinct exponential-order matrix is a different input.
For an empty word $L=0$, the boundary entry is simply $[U=V]$ and
needs no construction below.

## 2. One explicit permanent, with the boundary forced

Choose any public bijection $\phi:V\to U$, for example by sorted order.
Index a matrix $M$ of order $m=r(L+1)$ by pairs $(i,u)$ with
$0\le i\le L$ and $1\le u\le r$. Rows represent the source of
a selected edge and columns its destination. Its only nonzero entries are:

* $M_{(i,u),(i,u)}=1$, except when $i=L$ and $u\in V$;
* $M_{(i,u),(i+1,v)}=(A_i)_{v,u}$ for $0\le i<L$;
* $M_{(L,v),(0,\phi(v))}=1$ for $v\in V$.

These cases do not overlap because $L\ge1$. The transpose in the
forward block is intentional: the compound convention uses destination
as its first index. Then

$$
                            \boxed{\mathrm{per}(M)=Z_{V,U}.}
$$

To prove this, consider any nonzero perfect-matching term. A final-layer
row indexed by $v\in V$ has no identity entry and must take its one
closing edge. Every other final-layer row must use its identity entry.
Thus exactly the initial columns in $U$ receive closing edges.

An initial row in $U$ consequently cannot use its identity column and
must go forward. Any other initial row must use its identity entry:
its own column has no possible closing edge and otherwise would be
unmatched. Let $S_1$ be the destinations of these $k$ forward edges.
At the next layer exactly those columns are already occupied, forcing
exactly the rows in $S_1$ to go forward. Induction gives $k$-subsets
$S_i$ at every layer, ending at the forced set $V$.

Conversely, any such sequence of subsets and a bijection from $S_i$
to $S_{i+1}$ at each step gives exactly one matching after adding the
forced closing edges and all remaining identities. Its weight is the
product of the selected $A_i$ entries. Summing the bijections at each
step gives the displayed product of permanents. There is no extra
$k!$ factor: the closing bijection is fixed, not summed.

For $k=0$, all closing edges are absent. The same argument forces
every identity entry, so both sides are one. Zero entries of the
$A_i$ simply remove the corresponding matching terms; no positivity
of every entry or irreducibility is required.

## 3. The complete acquisition cost

Suppose each rational entry is encoded by a numerator and denominator
of at most $H$ bits. The new matrix has $m^2$ entries of at most
$O(H+1)$ bits; constructing it, including all zeros and the boundary
sets, costs polynomial work in $r,L,H$. No transfer state of size
$\binom rk$ is enumerated.

Because every term is nonnegative,

$$
 Z_{V,U}>0\quad\Longleftrightarrow\quad
 \text{the positive support of }M\text{ has a perfect matching}.
$$

A direct augmenting-path bipartite matching algorithm decides this with
$O(m^3)$ edge inspections after reading the matrix; indexing and its
bit work add a polynomial factor in $\log(m+1)$. Its only use of
the rational weights is the exact sign/zero test. This is already a
deterministic polynomial positivity constructor for the supplied word.

For its magnitude, the
[Jerrum–Sinclair–Vigoda nonnegative-permanent algorithm](https://www.dcs.ed.ac.uk/home/mrj/PermanentRev.pdf)
gives relative error $\varepsilon$ and failure probability $\delta$
in time polynomial in $m,H,1/\varepsilon,\log(1/\delta)$, with
zero detected first by matching. This uses the theorem for an ordinary
explicit nonnegative matrix. It assumes neither a new permanent oracle
nor a precision-free real computation. For example, a common product
of all input denominators clears rational weights using polynomial
bit length; the bit accounting does not depend on their numerical size.

If $Z_{V,U}\in\{0,1\}$ is promised, the support test computes it
exactly. No approximation theorem, limiting trace, or relative spectral
gap is then needed. This is the relevant special case for the
fine-collar prefix count.

## 4. What must be compiled from the arithmetic query

The desired input-to-input construction would take only $(N,I)$ and
produce $r,L,k,U,V,A_0,\ldots,A_{L-1}$ satisfying

$$
 Z_{V,U}=C_N(I)=[p\in I],\qquad
 r,L,H\le\mathrm{poly}(\mathrm{bitlength}(N)).
$$

Its **total** construction cost must obey the same polynomial bound.
Then Section 3 supplies an exact prefix bit, and ordinary binary
bisection locates $p$ in polynomial deterministic work. A supplied
factor, an exponential base matrix, or an entry requiring the unknown
prefix count would not meet this interface. The existing external
half-rate algorithm instead writes its large row tables and uses
signed crossing pieces; those facts alone do not construct the
positive word above.

This boundary compiler is inspired by the cyclic-permanent operation
in the [stable-transfer review](solved-conjectures-acquisition-review.md).
For the specified word, fixed start and end subsets are now paid by
the explicit deleted-loop construction. No stability theorem for a
generic arithmetic tensor is being assumed.

A randomized compiler may target a weaker expected endpoint, but the
same bookkeeping remains necessary. It must prove a success and work
law for the actual complete prefix-search attempt, or supply the
uniform per-query correctness and mean-cost guarantees in the critical
step. There is no free test that a sampled representation is faithful.
All failed constructions, wrong-history queries and candidate rejection
are charged; only the final divisor is directly verified. Once an
actual complete attempt has mean work $\mu_N$ and verified success
$s_N>0$, fresh restarts cost $\mu_N/s_N$. This note supplies no bound
on that pair for an arithmetic compiler.

## 5. A spectral clock has a useful gap, but still needs its states acquired

There is a separate elementary way to give the same query a positive
spectral gap. Guess a fixed-width candidate $P$, run the deterministic
integer verifier for $P\in I$ and $P\mid N$, and merge its accepting
configurations into one final vertex. Padding all computations gives
a layered nonnegative verification DAG with unique start $s$, accept
$a$, and exactly $h-1$ forward steps. Every accepted candidate has
one path, so the number of $s$-to-$a$ paths is $C_N(I)$. Add one
disjoint public baseline path of the same length, sharing only its
endpoints. Here $h$ is polynomial in the input length and is chosen
at least three, so the baseline has a separate internal vertex.

Let $A$ be the adjacency matrix acting on column vectors and $D$ its
order. Close the accept vertex to the start by setting

$$
                        B=A+e_s e_a^{\mathsf T}.
$$

The DAG gives $A^h=0$ and
$e_a^{\mathsf T}A^j e_s=0$ unless $j=h-1$, when it equals
$1+C_N(I)$. Over rational functions in $z$, the rank-one determinant
identity therefore gives

$$
 \det(zI-B)
 =z^D\left(1-e_a^{\mathsf T}(zI-A)^{-1}e_s\right)
 =z^{D-h}\bigl(z^h-(1+C_N(I))\bigr).
$$

Thus

$$
                  \rho(B)=(1+C_N(I))^{1/h}.
$$

The two cases have radii $1$ and $2^{1/h}$. Since
$2^{1/h}\ge1+(\ln2)/h>1+1/(2h)$, a relative approximation
with $\varepsilon=1/(8h)$ separates them at the explicit rational
threshold $1+1/(4h)$. Indeed the no-case upper estimate is
$1+1/(8h)$, whereas the yes-case lower estimate exceeds
$1+5/(16h)$. The gap is inverse polynomial; it is not exponentially
diluted by the number of verifier paths.

However, the configuration set can have $D=2^{\mathrm{poly}(n)}$
vertices. Polynomial pointwise access to its transitions does not
permit application of an algorithm whose input is the explicit matrix.
The clock proves a gap for a succinct large transfer; it does not
compile it into a polynomial-order base matrix or a permanental
compound of one. The boundary construction in Sections 1–3 is the
stronger readout when that positive word representation is available.

There is also a specific dilution to avoid. Replacing a signed result
$U-V=C_N(I)$ by separate positive approximations only bounds the
subtraction error by $\varepsilon(U+V)$. Likewise adding a large
known background $R$ to the target creates relative separation
$1/R$. A constant-accuracy positive algorithm does not preserve a unit
difference under either transformation when the background is large.
The single baseline path above uses background one, but pays for its
large configuration representation.

## 6. A local test against the literal bit-copy tensorization

The stable transfer associated with a nonnegative base matrix is

$$
                f(x)\longmapsto\mathcal M_x f(A^{\mathsf T}x),
$$

where $\mathcal M_x$ retains multiaffine monomials. It preserves real
stability, as checked in the reviewed stable-transfer proof. Fixed
per-coordinate vacancy pins (real specialization at zero), fixed
occupancy pins ($x_i\partial_i$), fixed monomial ancillas, and real
nonnegative specializations of discarded coordinates also preserve
stability or give zero.

Now encode a bit by one of two occupied variables. The stable input
$(x_0+x_1)y_0$ represents either source bit with an ancilla fixed at
zero. Literal deterministic copying would produce

$$
                           x_0y_0+x_1y_1.
$$

This output is not stable: take
$x_0=y_0=1+i$ and $x_1=y_1=-1+i$. All four variables have
positive imaginary part, but the displayed polynomial is zero.
Therefore a composition of precisely the stability-preserving
operations just listed cannot implement this literal copy map.

This test does not include a projection onto “exactly one occupied
coordinate in every dual-rail pair”; that joint projection is not
being assumed stability preserving. Nor does the test exclude an
input-specific global compiler: the final unique accepted monomial is
itself stable. It directs the next construction toward an actual
global arithmetic representation, rather than an automatic
replacement of ordinary verifier gates by positive stable transfers.
