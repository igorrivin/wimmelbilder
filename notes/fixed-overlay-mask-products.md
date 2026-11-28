# Polynomial acquisition of products over fixed-overlay masks

For fixed $k$, the product of every physical odd residue in a supplied
$k$-overlay atom is computable modulo $2^n$ in polynomial bit work.
The number of points in the atom is not a loop length. This closes the
succinct-product acquisition premise of the
[earlier product decoder](../formalization/Wimmelbilder/OddMaskAlignment.lean)
for this particular representation.

The proof uses a fixed-dimensional polynomial-weighted lattice-counting
algorithm and finite reductions of the dyadic logarithm and exponential.
It is an ordinary algorithmic proof; no implementation, numerical run or
Lean proof of that counting theorem is asserted.

## 1. The two standard ingredients

For a bounded rational polytope in fixed dimension and an integer
polynomial of degree $D$, its weighted lattice sum is computable in time
polynomial in the input lengths and in $D$. The degree need not be fixed.
This follows from Lemma 3.1 and the evaluation argument in Lemma 3.3(i)
of [De Loera, Hemmecke, Köppe and Weismantel,
Integer Polynomial Optimization in Fixed Dimension, pp. 149–150](https://www.math.ucdavis.edu/~deloera/RECENT_WORK/fptasNLIP.pdf).
Signed coefficients are allowed. The elementary proof printed for
Lemma 3.1 treats fixed degree; its stated uniform-degree result is
attributed there to Barvinok. The uniform statement is the one used here.

The dyadic logarithm and exponential are inverse group isomorphisms
between $1+4\mathbb Z_2$ and $4\mathbb Z_2$; their series respect
reduction modulo $2^n$ on these domains.
See [Conrad, Infinite Series in p-adic Fields, Theorem 8.13 and the preceding isometry and homomorphism results](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf).
The truncation bounds and finite computational reduction follow below.

## 2. A degree-n integer polynomial for the logarithm

Assume $n\ge3$; the finitely many smaller widths are direct.
Write $K=2^n$, physical points $x=2u+1$, and split $u=2v+r$,
with $r\in\{0,1\}$. Then

$$
 (-1)^r x=1+4t_r(v),\qquad
 t_0(v)=v,\qquad t_1(v)=-v-1.
$$

For $1\le j\le n$, write $j=2^{a_j}o_j$ with $o_j$ odd, and take
the canonical coefficient modulo $K$

$$
 c_j=(-1)^{j+1}2^{2j-a_j}o_j^{-1}\pmod K.
$$

These coefficients are computed by extracting powers of two and inverting
only odd integers. In particular no even denominator is inverted modulo
$K$. Put $P_n(T)=\sum_{j=1}^n c_jT^j\in\mathbb Z[T]$.
For every integer $t$,

$$
                   P_n(t)\equiv\log(1+4t)\pmod K.
$$

Indeed the $j$-th series term has valuation at least $2j-v_2(j)$.
For $j>n$, this exceeds $n$ since $v_2(j)\le j-1$.
Every retained coefficient is divisible by four, so $P_n(t)$ is too.
The integer polynomial has degree at most $n$, at most $n$ nonzero
coefficients and $O(n^2)$ total coefficient bits.

## 3. Acquire the logarithm sum without expanding the mask

Each atom is a disjoint union of the branch polytopes from the
[fixed-overlay counting construction](fixed-overlay-alignment-acquisition.md).
Substitute $u=2v+r$ in each branch, separately for $r=0,1$.
This preserves dimension $k+1$ and the unique quotient tuple; it merely
changes the linear inequalities. The two parity pieces are disjoint.
They remain bounded with $O_k(n)$ input bits.

On the $r$-th piece use the integer weight $P_n(t_r(v))$. Expanding
$t_1(v)=-v-1$ costs polynomial work: its degree is at most $n$, its
coefficient lengths are $O(n)$, and its total description has $O(n^2)$
bits. The uniform-degree weighted-count theorem therefore acquires

$$
 L_A=\sum_{x\in A}\log((-1)^{r(x)}x)\pmod K
$$

in polynomial bit work for fixed $k$, together with the count $c_1(A)$
of points in the $r=1$ pieces. There are at most $2e3^k$ branch pieces
over the full atom partition.

The exact integer weighted sums also have polynomial output length.
There are fewer than $K$ admitted points, $|t|<K$, degree at most $n$,
and coefficients have $O(n)$ bits. A coarse bound is $O(n^2)$ bits per
sum, including its sign. The weighted count is not an exponentially long
integer hidden behind a modular answer.

## 4. Recover the actual product

Take the canonical representative $0\le L_A<K$; it is divisible by four.
Put $z=L_A/4$. For $j\ge1$, write $j!=2^{b_j}w_j$ with $w_j$ odd,
and define

$$
 d_0=1,\qquad d_j=2^{2j-b_j}w_j^{-1}\pmod K,\qquad
 Q_n(Z)=\sum_{j=0}^n d_jZ^j.
$$

Since $v_2(j!)\le j-1$, all exponents are nonnegative and the exponential
tail after $j=n$ vanishes modulo $K$. Thus

$$
 \boxed{\ \prod_{x\in A}x
       \equiv(-1)^{c_1(A)}Q_n(L_A/4)\pmod K.\ }
$$

The logarithm turns the finite product of the signed units into $L_A$;
the exponential recovers it, and the retained parity restores the signs.
Using $L_A$ modulo $K$ suffices because exponential preserves congruences
on $4\mathbb Z_2$. The factored coefficients give an entirely finite
modular computation. Factorials, inverses and polynomial evaluation all
have polynomial bit work. No factorization of an auxiliary integer is
required: only powers of two are stripped.

Empty masks have $L_A=c_1(A)=0$ and product one. All products, including
those of even masks with zero first moment, are units modulo $K$.
Products of atom unions are obtained by multiplying the disjoint atom
products, with their full preparation and storage charged.

## 5. Candidate scales controlled by cardinality

For an actual alignment of nonempty masks of common cardinality $\ell$,
the already checked finite product transport gives

$$
               \gamma^\ell=P(B)P(A)^{-1}\pmod K.
$$

The product ratio is now acquired in polynomial work for fixed $k$.
The dyadic unit group is $C_2\times C_{2^{n-2}}$.
For $t=v_2(\ell)$, a solvable power equation therefore has exactly

$$
 2^{\min(t,1)+\min(t,n-2)}
$$

solutions. For odd $\ell$ there is one; otherwise there are at most
$2^{t+1}$. An unsolvable equation has none.

These roots are algorithmically available at the stated output-sensitive
cost. Write an odd residue uniquely as $(-1)^\epsilon5^a$.
The exponent $a$ is acquired by bit lifting, using
$5^{2^i}\equiv1+2^{i+2}\pmod{2^{i+3}}$.
Solve the two linear congruences for the sign and exponent, then enumerate
their solutions. This takes polynomial preliminary bit work and
polynomial work per listed root. It does not treat a long root list as
one operation.

Enumerate equal-mass atom-union pairs with $v_2(\ell)\le h$ and acquire
the complete overlap graph at every distinct candidate. The same disjoint
component argument as for first moments proves coverage of every scale
with a component mass of valuation at most $h$.
The complete paid bound is

$$
                   4^E2^h\,\mathrm{poly}_k(n,e,E,q).
$$

This class can be combined with the first-moment class; neither need
contain the other at larger valuations. Products remove vanishing moments
as an acquisition obstacle but still charge the multiplicity of roots.
The remaining question is useful prefix relations at affordable acquisition
cost, or a shared evaluation of the many roots without enumerating them.
The old product transport and odd-exponent decoder are Lean-checked;
weighted product acquisition and the even-exponent catalogue here are
ordinary proofs.
