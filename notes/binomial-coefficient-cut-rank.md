# Exact binary cut ranks and the separating prefix

Let $N=pq$, where $p<q$ are distinct odd primes, and let $n$ be the bit length of $N$. Write the coefficient vector of

$$
f_N(T)=(1+T)^N-1
$$

in the $n$ binary exponent coordinates, padding by zero above degree $N$. The following exact rank computation concerns representation of this **whole coefficient tensor**. It does not bound the cost of contracting a specified prefix. In fact the separating prefix has rank one over $\mathbb Z/N\mathbb Z$.

## 1. Every low/high binary cut

Fix $0\le s\le n$ and $B=2^s$. Flatten the exponent as $k=r+Bh$, with $0\le r<B$ and $0\le h<2^{n-s}$. Over $\mathbb F_q$, the resulting coefficient matrix has rank

$$
\boxed{\quad \min\{p,B,\lfloor N/B\rfloor+1\}.\quad}
$$

Indeed Frobenius gives

$$
f_N(T)=(1+T^q)^p-1\pmod q.
$$

Its nonzero coefficients are exactly

$$
k=qj,\qquad 1\le j\le p,
\qquad w_j=\binom pj\ne0\pmod q.
$$

The last nonvanishing statement follows because $p<q$, so all factorials in these binomial coefficients are units modulo $q$. Each support entry has row $qj\bmod B$ and column $\lfloor qj/B\rfloor$.

If $B<q$, those columns strictly increase. Thus different rows have disjoint supports. Since $q$ is odd, the first $p$ consecutive multiples of $q$ occupy exactly $\min(p,B)$ residue classes modulo $B$. These nonzero rows are independent, giving rank $\min(p,B)$. Here $\lfloor N/B\rfloor+1>p$, so this is the displayed formula.

If $B>q$, then $p<q<B$, so the $p$ row residues are distinct. The column indices start at zero, increase at each step by either zero or one, and end at $\lfloor N/B\rfloor$. Consequently every column from zero through that endpoint occurs; the nonzero columns have disjoint supports and are independent. The rank is $\lfloor N/B\rfloor+1\le p$, again the displayed formula. The case $B=q$ cannot occur because $B$ is a power of two and $q$ is odd. These arguments include the two endpoint cuts $B=1$ and $B=2^n$.

## 2. A public cut with a large exact bond requirement

Take $B$ to be the largest power of two at most $\lfloor\sqrt N\rfloor$. Then

$$
p<\sqrt N<q,\qquad B>\sqrt N/2>p/2,
$$

so the rank at this publicly specified cut is $\min(p,B)>p/2$.

Any exact tensor train for the whole coefficient tensor over $\mathbb Z/N\mathbb Z$, in the ordinary low-bit/high-bit order, induces a matrix factorization through its bond at this cut. Reducing that factorization modulo $q$ preserves the factorization and bounds its matrix rank by the bond dimension. Thus that bond must exceed $p/2$. The same conclusion applies to any exact representation whose two sides factor through a space of that dimension at this specified cut.

This is a restriction on the full representation and this cut. It is not a lower bound for an arithmetic circuit for $f_N$, for a different contraction order, or for a scalar prefix query. The polynomial $f_N$ itself already has a short repeated-squaring circuit, as discussed in the [nilpotent separator note](nilpotent-frobenius-separator-thresholds.md).

## 3. The relevant masked tensor is exactly one delta

Let

$$
p\le C<\min(2p,q).
$$

In $\mathbb Z/N\mathbb Z$, the coefficient vector restricted to $1\le k\le C$ is exactly

$$
\boxed{\quad [1\le k\le C]\binom Nk=q\,[k=p].\quad}
$$

Modulo $p$, Frobenius shows that the only possible nonzero positive exponent below $2p$ is $p$, with coefficient $q$. Modulo $q$, every positive exponent below $q$ has coefficient zero. The Chinese remainder theorem therefore gives the identity, including the exact residue $\binom Np=q$ modulo $N$.

The masked binary tensor has bond one at every cut: write the unknown index $p$ in binary, use a one-point indicator on each bit, and attach the scalar $q$ to one factor. In particular, summing all its entries gives $q$, and weighting entry $k$ by $(-1)^{k+1}$ also gives $q$ because $p$ is odd. Either scalar exposes the factor by a gcd with $N$.

This rank-one description is existential until its unknown support or value is acquired. It does show that the full-tensor rank in Sections 1–2 cannot serve as a lower bound for the required masked contraction. A successful method could construct the scalar directly without ever constructing either tensor.

The public clipped dyadic prefix family contains a cutoff in this band. The separate [binomial boundary reduction](binomial-boundary-factor-reduction.md) develops the stronger cancellation

$$
\sum_{k=1}^{C}(-1)^{k+1}\binom Nk
=1-(-1)^C\binom{N-1}{C}.
$$

For even dyadic $C$, this is $1-\binom{N-1}{C}$. The exact identity removes the interior coefficient list; it does not by itself give a polynomial-time boundary-binomial evaluator. For example, the direct product formula has $C$ factors, and its denominators cease to be units modulo $N$ when the cutoff first reaches $p$. Logarithmic product-tree depth is not a bound on the number of factors. The remaining task is actual acquisition of this scalar from its short public description, with all intermediate work charged.

No numerical computation or tensor construction is asserted here. The rank formula, the scalar cancellation and the acquisition question are separate statements.

[SemiprimeThinBinomialBand.lean](../formalization/Wimmelbilder/SemiprimeThinBinomialBand.lean) checks the actual finite masked coefficient identity and its arbitrary weighted contraction using binomial recurrences, with the [checked scope](semiprime-thin-binomial-band-formalization.md) separating this identity from acquisition. The full coefficient flattening ranks and tensor-train consequence in Sections 1–2 are ordinary arguments here.
