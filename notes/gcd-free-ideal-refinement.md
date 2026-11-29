# Polynomial residual-ideal refinement without integer factorization

For an acquired pool of partial rows, the exact outside-$S$ valuation
kernel can be computed in deterministic polynomial time in the full
written pool and field data. There is no need to factor either the
individual norms or the pairwise point determinants. Saturation removes
the terminal support; ideal sums and quotients then refine the remaining
ideals into pairwise coprime factors with a saved exponent matrix.

This is an application of classical ideal factor refinement. The
primary [Ge, *Recognizing units in number fields*, §§2 and 5](https://cr.yp.to/bib/1994/ge.pdf)
([readable copy](https://scispace.com/pdf/recognizing-units-in-number-fields-22ujptd4qa.pdf))
gives polynomial ideal arithmetic and a more general refinement
algorithm that can enlarge the order. Here the known bad-prime support
allows a simpler specialization in one fixed order. We give its
termination and bit-cost proof below. No new factoring exponent or
positive expected rank drift is asserted.

## 1. Integral atom ideals and the terminal support

Use one source field at a time. For the primitive irreducible polynomial
$f$ of degree $d$, leading coefficient $A$, and root $\alpha$, put

$$
 \beta=A\alpha,\qquad
 g(T)=A^{d-1}f(T/A),\qquad
 \mathcal O=\mathbb Z[\beta].
$$

The polynomial $g$ is monic integral. The order is supplied by its
power basis and integer multiplication table; its maximal order is
not computed. At a primitive point $P=(a,b)$ use the integral atom

$$
                   \zeta_P=Aa-b\beta=A\xi_P\ne0,
                   \qquad I_P=\zeta_P\mathcal O.
$$

Its ideal norm, meaning the additive index, is

$$
       \mathcal N(I_P)=[\mathcal O:I_P]
                =|A|^{d-1}|F(P)|.
$$

This integer is computed by evaluating $F$, or by the determinant of
the multiplication matrix. Its prime factorization is not used.

Let $D=eA\mathrm{disc}(f)$ as in the source and form the public integer

$$
                         T_S=|D|\prod_{p\le B}p.
$$

Its prime support is precisely the declared rational terminal support.
It includes all primes dividing the discriminant of $\mathcal O$,
since
$\mathrm{disc}(g)=A^{(d-1)(d-2)}\mathrm{disc}(f)$.
The prime base and the product $T_S$ are written and paid; this is
not a polynomial-in-$\log B$ construction of the prime base.

The finite-index relation
$\mathrm{disc}(\mathcal O)=[\mathcal O_K:\mathcal O]^2
\mathrm{disc}(\mathcal O_K)$ implies

$$
                     \mathcal O[1/T_S]=\mathcal O_K[1/T_S].
$$

Thus outside the declared support the fixed order has the usual
Dedekind ideal arithmetic. This equality is used as a theorem; neither
the index nor $\mathcal O_K$ has to be acquired.

## 2. Saturation with an explicit finite exponent

For any nonzero integral ideal $I\subseteq\mathcal O$, let
$M=\mathrm{bitlength}(\mathcal N(I))$. Compute the **integral** colon

$$
 J=\{x\in\mathcal O:T_S^M x\in I\}
            =\mathcal O\cap T_S^{-M}I.
$$

The intersection with $\mathcal O$ is essential: the unrestricted
fractional colon by $T_S^M\mathcal O$ would just be $T_S^{-M}I$.

To verify the exponent, let $F=\mathcal O/I$ as a finite additive
group and let $\mu$ be multiplication by $T_S$. The kernels
$\ker\mu^k$ form an increasing chain. Each strict increase multiplies
their cardinality by at least two. Equality at one step forces equality
at every subsequent step, because the next kernel is the preimage of
the preceding kernel under $\mu$. Since $2^M>|F|$, the chain has
stabilized by step $M$.

Multiplication by $T_S$ is therefore injective on
$F/\ker\mu^M\simeq\mathcal O/J$, and hence bijective. A finite
abelian group admits this bijection only when its cardinality is
coprime to $T_S$. Consequently

$$
                   \gcd(\mathcal N(J),T_S)=1.
$$

At every prime outside the terminal support, $T_S$ is a local unit,
so $J$ has exactly the same local valuation as $I$. At primes over
$T_S$, $J$ is the unit ideal locally, by its coprime norm. It is
therefore exactly the nonterminal part of $I$. In particular it is
an invertible integral $\mathcal O$-ideal: its only nontrivial local
components lie where the order agrees with the maximal order.

Apply this to every $I_P$, and call the result $J_P$. Since the
rational factor $A$ is terminal, the valuations of $J_P$ are precisely
the outside-$S$ valuations of the original atom $\xi_P$.

## 3. Refinement and its decreasing norm potential

Keep a list of nonunit invertible integral ideals and one nonnegative
integer exponent row for each. Initially the list is the $J_P\ne
\mathcal O$, with the corresponding unit coordinate rows. An initial
$J_P=\mathcal O$ has a zero column in the saved factorization matrix.

If a pair $I,J$ has

$$
                          G=I+J\ne\mathcal O,
$$

replace that pair by

$$
                        G,\qquad IG^{-1},\qquad JG^{-1},
$$

omitting occurrences of $\mathcal O$. All three are integral,
invertible and supported away from $T_S$. Locally their exponents
are $\min(v(I),v(J))$, $v(I)-\min(v(I),v(J))$ and
$v(J)-\min(v(I),v(J))$. The identities
$I=G(IG^{-1})$ and $J=G(JG^{-1})$ are exact. If the removed exponent
rows were $u,v$, the new rows are $u+v,u,v$, with unit factors omitted.
This preserves the factorization of **each** original $J_P$, not
only the product of the input ideals.

Duplicates need no special arithmetic: splitting an identical pair
keeps one copy of that ideal with the sum of their exponent rows.
Otherwise duplicates may be retained until such a pair is processed.

Define the potential, counting every current list occurrence, by

$$
                   \Phi=\sum_{I\text{ in the list}}\log_2\mathcal N(I).
$$

Norms are multiplicative for these invertible ideals. A split changes
the pair's contribution from
$2\log_2\mathcal N(G)+\log_2\mathcal N(IG^{-1})+
\log_2\mathcal N(JG^{-1})$ to the same expression with only one
copy of $\log_2\mathcal N(G)$. It decreases $\Phi$ by at least one.
Omitting unit ideals changes no potential.

Thus there are at most

$$
             W=\sum_P\mathrm{bitlength}(\mathcal N(I_P))
$$

splits. Every nonunit list entry contributes at least one, so its
length is also at most $W$. A naive scan of all pairs after every
split is already polynomial. At termination the remaining ideals
$B_1,\ldots,B_r$ are pairwise coprime and nonunit, and the saved
integer matrix $E$ satisfies

$$
                          J_P=\prod_{k=1}^r B_k^{E_{kP}}.
$$

## 4. Exact kernel without prime decomposition

Every nonunit $B_k$ has some prime-ideal divisor. Because the bases
are pairwise coprime, any such divisor occurs in no other $B_{k'}$.
That is a proof-only prime ideal; it is not factored or listed by the
algorithm. For any integer atom exponent vector $u$,

$$
 \prod_P\xi_P^{u_P}\in\mathcal O_{K,S}^{\times}
       \quad\Longleftrightarrow\quad Eu=0.
$$

Indeed the product's outside-$S$ ideal is
$\prod_kB_k^{(Eu)_k}$. A private prime divisor of $B_k$ forces its
exponent $(Eu)_k$ to vanish, and the converse follows immediately.
Negative atom exponents are allowed because all the saturated ideals
are invertible.

The [checked finite companion](pooled-valuation-kernel-formalization.md)
proves the resulting integer-kernel identity from the private nonzero
labels and the actual saved exponent matrix. It does not formalize
ideal saturation, refinement, invertibility, HNF acquisition or any
cost bound; those are the ordinary constructions proved here.

For multiple fields use the block diagonal collection of their saved
matrices. With the actual signed row matrix $C$, the full pooled
S-unit lattice is exactly $\ker_{\mathbb Z}(EC)$. The acquired
rank defect, its sufficient odd-relation stopping test, its monotonicity
under genuine fresh rows, and its private-root qualifications are
those proved in [the pooled-kernel note](pooled-ideal-valuation-kernel.md#5-an-acquired-monotone-rank-defect).
Here they require no determinant or norm factorizations.

## 5. All ideal operations and heights are paid

Represent an integral ideal by an integer HNF basis in the fixed
order basis. Its entries are bounded by its index. Ideal sums are
integer span operations; products use the at most $d^2$ products
of basis elements followed by HNF. Saturation is an intersection of
two rational lattices, $\mathcal O\cap T_S^{-M}I$. The integer
$T_S^M$ has $O(M\log T_S)$ bits, polynomial in the written input,
so even writing this particular scalar is permitted by the bound.
Equivalent integer congruence kernels give the same integral colon.

For inversion, if $G$ has norm $q$, then $q\mathcal O\subseteq G$.
Consequently its fractional inverse has the explicit form

$$
 G^{-1}=\frac1q
   \{y\in\mathcal O:yG\subseteq q\mathcal O\}.
$$

Membership on the right is a finite system of linear congruences
modulo $q$ in the order coordinates. Integer lattice kernel/HNF
arithmetic computes its basis in polynomial time. Products with
$G^{-1}$ then give the quotients above. Their integrality is proved
by the local exponent calculation, not assumed from a fractional
matrix representation.

The norms of every saturated or refined ideal are at most the largest
original ideal norm: a sum has index at most either summand's index,
and each quotient has norm at most its numerator's norm. Thus all
HNF entry lengths are uniformly bounded by the original norm bit
lengths. Inverses have denominator dividing their ideal norm, as the
displayed formula shows. The fixed multiplication-table bits and
the polynomial lattice dimensions are included in every operation.

There are at most $W$ exponent-row additions. Starting from unit
coordinate vectors, even the crude bound $2^W$ on an entry gives
only $O(W)$ bits per entry. The list length, all matrix dimensions,
and all intermediate rational denominators therefore have polynomial
bit size. Together with the polynomial operation count, this proves
deterministic polynomial total bit work in the supplied field/order,
point and row data and the written terminal-support product.

These are the ordinary HNF ideal operations described in Ge's §2;
his Algorithm 5.3 and Proposition 5.4 give the more general refinement
with order enlargement. The present support saturation removes the
need for that enlargement. Integer lattice kernels can also use
[Lenstra, §14](https://library.slmath.org/books/Book44/files/06hwl.pdf).

This improves the acquisition of the residual kernel, not the supply
of useful rows. The number and bit length of all input atoms and
all earlier searches remain charged. A pool can still have full
residual valuation rank, so this construction does not prove any
positive expected increment of the rank defect or a faster complete
factoring bound.
