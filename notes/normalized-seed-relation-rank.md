# The canonical normalized source has no seed relation

The [normalized source](normalized-helper-ratio-source.md) acquires an
irreducible field and preserves every original private square-root
fiber. Its canonical supplied units are nevertheless independent:
the full generated free rank is $g=s+h$, so the projected seed-relation
rank $r=s+h-g$ is zero. This holds for every admitted public seed
vector, not only with high probability.

The proof below is ordinary mathematics. It uses actual embeddings,
including one obtained by Rouché's theorem, and a finite weighted
maximum argument. It does not approximate logarithms or assume an
unknown unit basis. No numerical experiments are used.

The [finite companion](weighted-relation-extrema-formalization.md)
checks the actual weighted-sum identities and extrema inequalities.
The embeddings, logarithmic estimates and full number-field rank
conclusion remain ordinary arguments.

## 1. The exact canonical data

Let $N=pq$ for distinct odd primes, so $N\ge15$, and let $s\ge1$,
$h\ge0$. As in the source, let $c_i$ be the even representative in
$[0,2N)$ of the unit square image $R_i$, and set

$$
 C_i=c_i+2N(i-1),\qquad
 k_i(Y)=Y^2+C_iY-1,\qquad H=\prod_{i=1}^s k_i.
$$

In particular

$$
 2N(i-1)+2\le C_i\le2Ni-2,\qquad C_{i+1}-C_i\ge4.
$$

Put

$$
 a_0=N,\quad a_j=N(2j+1),\quad L_j=Y+a_j,
 \quad J=\prod_{j=1}^h L_j.
$$

The canonical $t$ is the odd representative in $[0,2N)$ of
$-1-2H(1)^{-1}$ modulo $N$. Write $G=Y+t$ and

$$
 P=L_0^2JHG,\qquad F=2+P,\qquad d=\deg F=2s+h+3.
$$

The source proves that $F$ is irreducible by translation and
Eisenstein at two. For a root $\alpha$, its supplied units are

$$
 U_i=\frac{k_i(\alpha)}{L_0(\alpha)^2},\qquad
 W_j=\frac{L_j(\alpha)}{L_0(\alpha)}.
$$

Their integrality and literal polynomial inverses are already
acquired. Here the claim is that these $s+h$ elements are
multiplicatively independent modulo torsion. The extra ratio
$G(\alpha)/L_0(\alpha)$ is not among the supplied units in this
claim.

## 2. Embeddings at the linear factors

At each helper center $-a_j$, $1\le j\le h$, the source already
supplies a real root $\alpha_j$ in
$(-a_j-1/2,-a_j+1/2)$. At this root every other distinct linear
factor has magnitude greater than $3/2$, and every quadratic
factor has magnitude greater than $3/2$. For the quadratics,
throughout this interval,

$$
 |k_i(z)|\ge |z|\,|z+C_i|-1
   \ge(3N-1/2)/2-1>3/2.
$$

The parity of $C_i$ and $a_j$ gives $|z+C_i|>1/2$ in the open
interval. The canonical bound $t<2N$ keeps $G$ far from these
helper centers.

We also require an embedding near the reference center $-N$.
If $t=N$, merge $G=L_0$ into the reference factor and give that
factor multiplicity three; otherwise its multiplicity is two.
On the complex circle $|z+N|=1/2$, every quadratic satisfies

$$
 |k_i(z)|\ge(N-1/2)/2-1\ge25/4.
$$

Every other linear factor has magnitude at least $3/2$. If
$s\ge2$, it follows that

$$
 |P(z)|\ge\frac18\left(\frac{25}{4}\right)^2>2.
$$

If $s=1$ and $t\ne N$, instead use

$$
 |P(z)|\ge\frac14\frac{25}{4}\frac32>2.
$$

The remaining case is $s=1,t=N$. The defining congruence for $t$
forces $C_1\equiv-2\pmod N$, and its canonical even representative
is $C_1=2N-2$. Hence on this circle

$$
 |k_1(z)|\ge(N-1/2)(N-5/2)-1>16,
$$

so again $|P(z)|>2$. Every factor other than the reference is
nonzero throughout the closed disk by these same bounds. Rouché's
theorem gives as many roots of $F=P+2$ in the disk as the
reference multiplicity, in particular at least one root
$\alpha_0$ with $|\alpha_0+N|<1/2$.

At this embedding every other distinct linear factor has
magnitude greater than $3/2$, and every quadratic has magnitude
greater than $3/2$. The embedding may be complex; its absolute
values are all that the argument uses.

Thus each distinct linear atom with a possibly nonzero exponent
in a relation among the supplied units has an actual embedding
where all other atoms have magnitude greater than $3/2$.

## 3. Embeddings at the negative quadratic roots

For this section assume $s\ge2$. Fix $i$ and consider

$$
 I_i=(-C_i-1/2,-C_i).
$$

The factor $k_i$ changes sign across the endpoints. Every other
factor of $P$ is nonzero and has fixed sign on the closed
interval: the linear centers are odd, while the other quadratic
centers differ by at least four.

At $x=-C_i$, every linear magnitude is a nonzero integer, and
every other quadratic magnitude exceeds seven. Since $k_i(x)=-1$,
we have $|P(x)|>2$.

At $x=-C_i-1/2$,

$$
 k_i(x)=C_i/2-3/4,\qquad
 |k_j(x)|>7C_i/2-1\quad(j\ne i).
$$

Among the distinct odd linear centers, only $C_i+1$ can have
magnitude $1/2$ at this endpoint. Every other such magnitude is
at least $3/2$. Its multiplicity is at most three, including
the possible coincidence $G=L_0$.

If $C_i\ge N-1\ge14$, the two displayed quadratic bounds are
greater than six and greater than forty-eight, respectively.
Therefore $|P(x)|>6\cdot48/8>2$. If $C_i<N-1$, parity gives
$C_i\le N-3$. The reference square is then at least $25/4$,
all helper magnitudes exceed one, and $|G(x)|\ge1/2$. Using
$k_i(x)\ge1/4$ and any other quadratic magnitude greater than
$31/4$ gives

$$
 |P(x)|>\frac{25}{4}\frac12\frac14\frac{31}{4}
       =\frac{775}{128}>2.
$$

Adding two consequently preserves the opposite endpoint signs
of $P$. The intermediate value theorem supplies a real root
$\beta_i\in I_i$ of $F$. These intervals are disjoint.

Two bounds at this root will be used. Every other quadratic has
magnitude greater than seven. More precisely, writing
$\beta_i=-C_i-\delta$ with $0<\delta<1/2$, for $j>i$ its
magnitude is

$$
 (C_i+\delta)(C_j-C_i-\delta)+1>7C_i/2+1,
$$

and for $j<i$ its magnitude exceeds $4C_i-1$. Thus all are
greater than $7C_i/2-1$, and the universal strict bound greater
than seven also holds when $C_i=2$ because then $j<i$ is
impossible. Every linear magnitude exceeds one except possibly
the atom centered at $C_i+1$, whose magnitude belongs to
$(1/2,1)$.

## 4. The balanced logarithm argument

Use the distinct atoms $k_i$, $L_j$ for $1\le j\le h$, $L_0$,
and $G$ when $t\ne N$. Let $m_a$ be their multiplicities in
$P$: seeds and helpers have multiplicity one, the reference
has multiplicity two or three, and a distinct $G$ has
multiplicity one. Let $\delta_a$ be the polynomial degree of
atom $a$, so

$$
                         \sum_a m_a\delta_a=d.
$$

Suppose a product of the supplied units with integer exponents
is torsion. Its raw atom exponents are

$$
 e_{k_i}=u_i,\qquad e_{L_j}=w_j,\qquad
 e_{L_0}=-2\sum_i u_i-\sum_j w_j,
$$

and $e_G=0$ if $G$ is distinct. The degree balance is literal:

$$
                             \sum_a\delta_a e_a=0.
$$

Put $q_a=e_a/m_a$. If the original exponent vector is nonzero,
these numbers have a strictly positive maximum $q_+$ and a
strictly negative minimum $q_-$. At every embedding $z$ of
the field, the torsion relation and $P(z)=-2$ give

$$
 0=q_j\log2+
       \sum_{a\ne j}m_a(q_a-q_j)\log|a(z)|.
$$

Also, directly from the degree balance,

$$
 \sum_{a\ne j}m_a\delta_a(q_a-q_j)=-dq_j.
$$

A maximum or minimum cannot occur at a linear atom with
nonzero exponent. Use its embedding from Section 2. Since
$d\ge5$ and $(3/2)^5>4$, every off-diagonal atom satisfies

$$
 \frac{\log|a(z)|}{\delta_a}
       >\frac12\log(3/2)>\frac{\log2}{d}.
$$

At a positive maximum all the coefficients $q_a-q_j$ are
nonpositive and at least one is negative. Substitution in the
logarithm identity makes its right side strictly less than
$q_j\log2-dq_j\log2/d=0$, a contradiction. At a negative
minimum the same substitution makes it strictly positive.
The distinct $G$ already has $q_G=0$ and cannot be an extremum.

Both extrema must therefore be seed atoms. For $s=1$ this is
impossible, proving that case immediately.

For $s\ge2$, let $i$ attain $q_+$ and let a distinct seed $j$
attain $q_-$. Use the actual embedding $\beta_i$ from Section 3,
and set $\Delta=q_+-q_->q_+$. All contributions in the
logarithm identity are nonpositive except possibly the one
linear atom centered at $C_i+1$. Write $m_*$ for its
multiplicity, or zero if it is absent. Its contribution is
at most $m_*\Delta\log2$. The minimum seed contributes
$-\Delta\log K$, where $K=|k_j(\beta_i)|$.

If $m_*\le1$, then $K>7>2^{m_*+1}$. If $m_*\ge2$, the
exceptional center must be the reference $N=C_i+1$, so
$C_i=N-1\ge14$, $m_*\le3$, and

$$
                         K>7C_i/2-1\ge48>16.
$$

In either case $K>2^{m_*+1}$. The right side of the exact
logarithm identity is therefore strictly less than

$$
 \Delta\bigl((m_*+1)\log2-\log K\bigr)<0,
$$

the final contradiction. Every original exponent is zero.

## 5. Exact source consequence and scope

All $s+h$ canonical normalized units are independent modulo
torsion. In particular

$$
                  h_0=h,\qquad g=s+h,\qquad r=s+h_0-g=0.
$$

The acquired field, its unit inverses, and all saved private
root fibers remain valid. What closes is the proposed relation
readout on this exact supplied list: its projected rational
seed-relation lattice is zero for every canonical public
seed vector. Computing that lattice cannot create a positive
rank or a useful trial in this family. Early gcd factor exits
are separate.

In particular, arbitrary public reseeding or public rejection
within this same canonical family still gives $r=0$ on every
retained model. Retrying these models cannot acquire a positive
mean seed-relation rank. This is a pointwise consequence and
requires no distributional assumption about the retry law;
it makes no claim about the frequency of the separate raw-gcd
factor exits.

The theorem uses the canonical positive even $C_i$, their
spacing by at least four, the odd helpers $N(2j+1)$, and the
canonical odd $0<t<2N$. It does not assert independence for
arbitrary coefficient lifts, arbitrary additional supplied
units, or different factor geometries. In particular a
conclusion about the enlarged list containing $G/L_0$ has
not been used. No expected factoring-rate improvement or
source-acquisition difficulty is inferred merely from the
validity of the unit compiler.
