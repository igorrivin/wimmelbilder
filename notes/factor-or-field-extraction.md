# Extracting a usable field or a factor from a supplied polynomial

Irreducibility need not be an admission condition on a supplied
integer interpolation polynomial. Its rational factorization and
component evaluations acquire either a proper factor of $N$ or an
irreducible component retaining the same unit images. A public
signature test determines whether that component has the required
unit-rank bound.

All costs below are polynomial in the full explicit polynomial input
and $\mathrm{bitlength}(N)$. This does not acquire the interpolation
polynomial, its resultant conditions or its modular root.

## 1. Input and the actual algorithm

Let $N\ge2$, let $s\ge1$, and supply a nonconstant monic
$F\in\mathbb Z[T]$, integer polynomials $h_1,\ldots,h_s$, and a
public integer $u$ such that

$$
             F(u)=0\pmod N,
             \qquad \mathrm{Res}(F,h_i)\in\{1,-1\}
             \quad(1\le i\le s).
$$

These are exact conditions that can be verified from the input. Reduce
$u$ modulo $N$ and factor

$$
                         F=\prod_{j=1}^m f_j^{e_j}
$$

over $\mathbb Q$, with distinct monic irreducible factors and positive
multiplicities. Monicity and Gauss's lemma put every $f_j$ in
$\mathbb Z[T]$. For each component compute

$$
               d_j=\deg f_j,\qquad
               r_j=\#\{\text{real roots of }f_j\},\qquad
               g_j=\gcd(f_j(u),N).
$$

Call component $j$ eligible when $d_j+r_j\le2s$. The algorithm is:

1. Return any $g_j$ with $1<g_j<N$ as a verified proper factor.
2. Otherwise select any eligible component with $g_j=N$, and return
   its field $K_j=\mathbb Q[T]/(f_j)$, generator $\alpha_j$, the
   atoms $h_i(\alpha_j)$ and evaluation $\alpha_j\mapsto u$.
3. If no eligible full-gcd component exists, return an explicit
   rejection. This branch is impossible when every component is
   eligible.

Indeed, $F(u)=0\pmod N$ ensures some $f_j(u)$ has nontrivial gcd
with $N$. If every $g_j$ were one, their product, including all
multiplicities, would be a unit modulo $N$. In the absence of a
proper-factor exit, a nontrivial gcd is therefore $N$ itself. This
argument works for any $N\ge2$ and does not require its factorization.

## 2. Units and specialization survive component selection

Multiplicativity of the literal resultant gives, for every $i$,

$$
       \mathrm{Res}(F,h_i)
          =\prod_j\mathrm{Res}(f_j,h_i)^{e_j}\in\{1,-1\}.
$$

All factors on the right are integers. Thus every
$\mathrm{Res}(f_j,h_i)$ is $1$ or $-1$, including when $F$ has
repeated factors. Since $f_j$ is monic, this is precisely

$$
                  \mathrm N_{K_j/\mathbb Q}(h_i(\alpha_j)).
$$

The atoms are integral global units. They have inverses already in
$\mathbb Z[\alpha_j]$: multiplication by $h_i(\alpha_j)$ has an
integer matrix in the power basis with determinant $1$ or $-1$, and
the integer adjugate gives its inverse. No maximal order or unit
group computation is needed.

For a selected component $f_j(u)=0\pmod N$. Consequently

$$
       \mathbb Z[\alpha_j]\longrightarrow\mathbb Z/N\mathbb Z,
       \qquad P(\alpha_j)\longmapsto P(u)
$$

is a well-defined unital ring map. The retained unit images are
exactly the original residues $h_i(u)$. Their polynomial inverses
evaluate to inverses modulo $N$, and the scalar $-1$ retains its
ordinary residue. There are no denominator or derivative gates.

Dirichlet's unit-rank formula gives

$$
       r_j+\frac{d_j-r_j}{2}-1
                   =\frac{d_j+r_j}{2}-1\le s-1
$$

for every eligible component. Therefore the same $s$ indexed atoms
exceed the ambient free unit rank. Their exact relation lattice is
nonzero, even if some atoms coincide or have additional relations.
The supplied-model readout in
[torsion-image pooling](torsion-image-pooling.md) then applies when
its private-root and acquisition conditions hold.

## 3. Two sufficient whole-polynomial signature tests

The criterion $d_j+r_j\le2s$ holds for every component in either of
the following cases.

* $\deg F=2s$ and $F$ has no real roots. Every component then has
  $r_j=0$ and $d_j\le2s$.
* $\deg F=2s-1$ and $F$ has exactly one distinct real root. Every
  component has at most one real root, so $d_j+r_j\le2s$.

Repeated factors are allowed in both statements. In the second case,
the single real root may occur with multiplicity; the degree bound
and the component root counts still prove the inequality.

The second test does not ensure that the selected component has odd
degree. The modular root may lie only in an even-degree, totally
imaginary factor of the original odd-degree polynomial. Thus the
general pooling bound with degree cap $D=\deg F$ is always available;
the sharper three-call bound requires that the actually selected
component have odd degree. Restricting selection to odd components
may reject and needs its own admission analysis.

If neither whole-polynomial test holds, the algorithm still examines
the actual component counts. It may return a factor or an eligible
full-gcd component. It makes no assertion about the probability of
avoiding rejection in that more general case.

## 4. Explicit cost and private-root conditions

Polynomial-time factorization over $\mathbb Q$ is the actual
algorithmic input supplied by
[Lenstra--Lenstra--Lovasz, *Factoring polynomials with rational coefficients*](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf).
Here the input is monic, so there is no nontrivial integer content
to factor. The degrees, coefficient heights and output multiplicities
are charged; the field degree is not fixed.

Resultants, modular evaluations and gcds have polynomial integer bit
cost. Sturm counting can use fraction-free signed subresultants;
their coefficients are determinants of matrices of polynomial
dimension in the supplied coefficients, giving polynomial bit sizes
and polynomial computation. The irreducible component polynomials,
their power-basis multiplication tables, reduced atom coordinates and
adjugate inverses likewise have polynomial output size and work.
No integer factorization, field oracle or enumeration of embeddings
is provided for free.

All choices in this extraction use only $F,h_i,u,N$ and public
deterministic arithmetic. If these inputs were selected using only
exposed square images and independent public coins, extraction does
not inspect their private roots. Conditional on the full past and
the selected public component, the original joint root-fiber law is
therefore unchanged. A construction that already disclosed private
CRT signs is not repaired by factorization.

For the fixed semiprime setting of pooling, the returned model keeps
the same $s$ public square images and saved roots. Any proper gcd is
an earlier success. The extraction adds polynomial work per supplied
polynomial; failed construction proposals and the cost of acquiring
a polynomial satisfying these conditions remain charged separately.

This is a constructive reduction removing an unnecessary
irreducibility gate. It does not establish a compatible-atom source,
a signature success probability, a fresh-root sampler or a new
complete factoring bound. The proof and costs here are ordinary
mathematics; no additional Lean module is asserted.
