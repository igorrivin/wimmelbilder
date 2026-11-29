# Several public kernel units and the signature allowance

The later [power-of-two relation readout](two-primary-relation-readout.md)
improves the processing bound in this note: it uses at most $n+2$
admitted relations in expectation and polynomial work in their
explicit size, even for a polynomial number of helpers. The
rank criterion below still supplies the required seed-bearing
relation. The lattice-index and bounded-key estimates remain valid
for the earlier procedure, but are no longer needed for this
stronger readout. Model acquisition and its useful rate remain
separate.

The [one-unit readout](kernel-unit-rank-readout.md) extends to $h$
independent global units whose public images are one. For $s$ genuine
seed units it permits generated free rank at most $s+h-1$. An acquired
relation is divided by the gcd of its seed coordinates only. The
resulting public product has order at most

$$
                    T=2D^2(4hD^2B+1)^h,
$$

when the field degree is at most $D$ and every helper has house at
most $2^B$. The helpers supply no private seeds. The proof bounds a
saturated-lattice index without computing that lattice or extending
the evaluation map to its generators.

With polynomial explicit data and uniformly polynomial admission
cost, the complete readout costs $n^{O(h)}$ in expectation, where
$n=\mathrm{bitlength}(N)$. In particular, $h=O(\log\log n)$ targets
$n^{O(\log\log n)}$, while fixed $h$ gives polynomial work. The note
also gives literal polynomial conditions that supply candidate
helpers in the current interpolation source. Their independence and
the source's joint admission remain separate, acquired tests and
unproved probability conditions respectively.

## 1. Actual inputs and selection of independent supplied helpers

Fix $N=pq$ with distinct odd primes and $s\ge1$. A model supplies a
number field $K$ of degree $d\le D$, global units $U_1,\ldots,U_s$,
and additional global units $W_1,\ldots,W_m$. There is an actual
multiplicative specialization on their generated subgroup with

$$
                  U_i\longmapsto R_i=x_i^2\pmod N,
                  \qquad W_j\longmapsto1\pmod N.
$$

It preserves algebraic equalities and inverses. An integral ring
evaluation suffices, with any denominator conditions explicitly
verified. Only the $x_i$ are private random roots. Conditional on
the complete past and the current public data, they are independent
uniform choices from their four-element fibers. All helper and
model selection uses the public images and independent public
coins. The public $R_i$ may be correlated.

The field and all elements have full explicit rational-coordinate
descriptions. Their bit lengths, number and degree are charged.
Global-unit membership must be established; it can, for example, be
checked from the minimal polynomial of each supplied element. That
polynomial is acquired by rational linear dependence among its first
$d+1$ powers. The element is a global unit precisely when its monic
minimal polynomial has integer coefficients and constant term
$1$ or $-1$. These are polynomial exact computations on the
supplied input. Concrete unit-resultant certificates below avoid
even this extra test.

There is also a polynomial procedure to select an independent subset
of the supplied helpers. Compute their exact relation lattice

$$
 \mathcal L_W=\{z\in\mathbb Z^m:\prod_jW_j^{z_j}=1\}
$$

using [Lenstra--Silverberg, Theorem 1.11(i)](https://arxiv.org/pdf/1509.08843).
Its rational span is exactly the kernel of the map from
$\mathbb Q^m$ to the free unit group tensored with $\mathbb Q$.
Indeed, a relation modulo torsion becomes an exact relation after
clearing denominators and killing its finite torsion value. Thus

$$
                 h=m-\mathrm{rank}_{\mathbb Q}(\mathcal L_W)
$$

is the actual free rank of the helpers. Rational Gaussian elimination
selects $h$ original coordinate vectors whose classes form a basis of
$\mathbb Q^m/\mathrm{span}_{\mathbb Q}\mathcal L_W$. Retain the
corresponding original helpers $V_1,\ldots,V_h$. Their classes modulo
roots of unity are independent, and their rational span is the full
helper span. No large products or hidden fundamental units are
introduced. In particular, their original house bound is preserved.

Deleting the other helpers preserves the free rank of the subgroup
generated together with the seed units. However, arbitrarily keeping
fewer than these $h$ helpers need not preserve the desired seed
relation. If a smaller helper budget is required, its rank condition
must be checked for the actual retained subset. The theorem does not
solve a minimum-subset problem by assuming that truncation works.

For the main case assume $h\ge1$ and

$$
          \mathrm{rank}\langle U_1,\ldots,U_s,V_1,\ldots,V_h\rangle
                              \le s+h-1.
$$

This rank can itself be acquired from the exact relation lattice of
the full supplied system. An ambient field unit-rank bound is a
sufficient alternative. If $h=0$, use the original seed-only readout
only when the seed free rank is less than $s$; otherwise reject.
Torsion helpers alone do not raise the allowed rank.

Suppose all retained helpers satisfy
$\mathrm{house}(V_j)\le2^B$, with a public integer $B\ge1$.
Such a cap is acquired from their multiplication matrices: if their
entries have absolute value at most $2^L$, their eigenvalues have
modulus at most $d2^L$. A common input-length cap supplies a uniform
$B$ for all future calls. Exact house computation is unnecessary.

## 2. A finite index bound with no saturated-basis acquisition

Let $E=O_K^\times$ and let $\mu_K$ be its torsion subgroup. Use all
$d$ complex embeddings, counting conjugate embeddings separately,
in the logarithmic map

$$
 \lambda:E\longrightarrow\mathbb R^d,
 \qquad \lambda(U)=(\log|\sigma(U)|)_\sigma.
$$

Its kernel is $\mu_K$, and its image is a lattice by Dirichlet's
unit theorem. Since a global unit has absolute norm one, the sum of
these $d$ coordinates is zero. The house bound implies, for every
helper and embedding,

$$
              |\lambda(V_j)_\sigma|\le dB\log2.
$$

The positive coordinates are at most $B\log2$; a negative coordinate
has absolute value at most the sum of the other $d-1$ positive upper
bounds. The displayed slightly larger bound is convenient uniformly.

Write $b_j=\lambda(V_j)$, $L=\sum_j\mathbb Z b_j$, and

$$
       \Lambda=\lambda(E)\cap\mathrm{span}_{\mathbb R}(b_1,\ldots,b_h).
$$

The $b_j$ are linearly independent over $\mathbb R$: integer
independence in a lattice has the same rank over $\mathbb R$.
Consequently $\Lambda$ has rank $h$ and $L$ has finite index
$I=[\Lambda:L]$. Equivalently this is the saturation of the helper
span inside the free global-unit lattice. These are proof objects;
the algorithm does not acquire $\Lambda$ or a basis for it.

[Dimitrov, Theorem 1](https://arxiv.org/pdf/1912.12545) gives the
following uniform gap. Every nonzero vector in $\lambda(E)$ has a
positive coordinate at least

$$
                            \eta=\frac{\log2}{4d}.
$$

To see this, its unit is non-torsion; its noncyclotomic monic minimal
polynomial has degree at most $d$ and a conjugate of modulus at least
$2^{1/(4d)}$. A rational global unit would be torsion, so the
degree-one exception to the primary statement cannot arise.

Choose the unique representative of each coset of $L$ in $\Lambda$
inside the half-open parallelepiped

$$
       \mathcal P=\left\{\sum_{j=1}^h t_j b_j:0\le t_j<1\right\}.
$$

There are exactly $I$ such representatives. Let

$$
                         M_d=4hd^2B+1.
$$

Partition each coefficient interval $[0,1)$ into $M_d$ half-open
intervals of length $1/M_d$. If two distinct representatives lie in
the same one of the $M_d^h$ boxes, their difference is a nonzero
unit-log vector whose every coordinate has absolute value strictly
less than

$$
                   \frac{hdB\log2}{M_d}<\frac{\log2}{4d}.
$$

This contradicts the gap. It proves the explicit bound

$$
                            I\le(4hd^2B+1)^h.
$$

This count does not approximate embeddings, compute a regulator,
enumerate units, or construct the parallelepiped in an implementation.
Only its integer upper bound is used by the readout.

## 3. Seed-only division and bounded public order

The exact relation lattice on the $s+h$ retained units is nonzero
by the rank bound. Acquire any nonzero relation

$$
                      \prod_iU_i^{a_i}\prod_jV_j^{b_j}=1.
$$

Its seed vector $a$ is nonzero. Otherwise independence of the helper
classes modulo torsion would force every $b_j=0$. Define

$$
           q=\gcd_i|a_i|>0,
           \qquad e_i=a_i/q,
           \qquad U=\prod_iU_i^{e_i}.
$$

The seed vector $e$ is primitive and $q\lambda(U)$ belongs to $L$.
Thus $\lambda(U)\in\Lambda$. The finite group $\Lambda/L$ has
order $I$, so there exist integers $c_j$ with
$I\lambda(U)=\sum_jc_j\lambda(V_j)$. Hence

$$
                         U^I=\zeta\prod_jV_j^{c_j}
                         \quad\text{for some }\zeta\in\mu_K.
$$

Let $w=|\mu_K|$. The elementary inequality
$\varphi(t)^2\ge t/2$ and $\varphi(w)\le d$ give $w\le2d^2$.
Raising to $w$ yields an equality entirely in the supplied subgroup:

$$
                            U^{Iw}=\prod_jV_j^{wc_j}.
$$

The specialization therefore gives, for the publicly computed key,

$$
          \omega=\prod_iR_i^{e_i}\pmod N,
          \qquad \omega^{Iw}=1,
          \qquad Iw\le2d^2(4hd^2B+1)^h\le T.
$$

Neither $I,w,c_j$ nor the intervening torsion element is acquired.
There is no need to specialize an unknown saturated unit. The two
sides of the last algebraic equality use only the known units.
The algorithm computes only the relation, its seed gcd and the
binary modular powers for $\omega$ and
$Z=\prod_i x_i^{e_i}$. It never expands the potentially large
algebraic product $U$. Exact relation computation has polynomial
explicit-input cost even in variable field degree.

## 4. Uniform cost and the slowly growing helper budget

For a fixed public cap on $h,D,B$, every key belongs to

$$
 \Omega_T(N)=\bigcup_{1\le t\le T}
     \{z\in(\mathbb Z/N\mathbb Z)^\times:z^t=1\}.
$$

There are at most $t^2$ roots of $X^t-1$ modulo $N$, so

$$
                |\Omega_T(N)|\le M_T
                   :=\sum_{t=1}^Tt^2=\frac{T(T+1)(2T+1)}6.
$$

The algorithm stores only keys actually encountered. At a repeated
key it compares its saved root with the new $Z$ by a gcd. Since $e$
is primitive, the current private product is uniform over all four
roots of $\omega$, conditional on the full past and current public
data. Each repeat therefore succeeds with conditional probability
$1/2$. At most $M_T$ calls introduce new keys, and the expected
number of repeats through success is at most two. These are exactly
the history-conditioned steps in
[torsion-image pooling](torsion-image-pooling.md), without an
independence assumption on the public keys or call durations.

Suppose every reached call returns a verified factor or a fresh
admitted model in conditional expected charged work at most $C(n)$.
All rejected proposals and helper searches are included. Let $L(n)$
bound every explicit model input. With $P$ the polynomial processing
bound, including relation acquisition and dictionary operations,

$$
 \mathbb E[\text{total work}]
       \le(M_T+2)\bigl(C(n)+P(n,L(n),\log T)\bigr).
$$

The same bound includes calls that exit early with a factor. Call
costs are charged only on their past-measurable reach events, so no
independence between work and success is needed. A common helper
rank cap can cover models with different actual ranks: the displayed
bound increases with $h$, and rank-zero models use the original
seed-only test. Their torsion keys have order at most $2D^2\le T$.

If $D,B,L$ and the number of supplied helpers are polynomial in $n$,
then

$$
                \log T=O(h\log n),\qquad M_T=n^{O(h)}.
$$

Consequently the readout plus a polynomial conditional admission
source costs $n^{O(h)}$. More generally, an admission bound
$C(n)=n^{a(n)}$ gives a bound $n^{a(n)+O(h)+O(1)}$.
For $h=O(\log\log n)$ this is a concrete route to a slowly growing
effective exponent only if the source cost also meets that scale.
The theorem by itself does not establish such an admission bound or
a recursive bootstrap. A fixed number of helpers gives polynomial
readout; merely representing a larger helper budget in binary does
not make its $n^{O(h)}$ cost polynomial.

For one helper, the earlier line-specific bound $8D^3B$ is sharper
than the general packing estimate above and remains available.
The purpose of the general formula is to price additional independent
directions, not to improve that special-case constant.

## 5. Actual component freedom and polynomial helper certificates

Let a supplied monic integer polynomial $F$ have $F(1)=0\pmod N$,
and supply seed polynomials $f_i$ and helper polynomials $b_j$ with

$$
       \mathrm{Res}(F,f_i)=\pm1,
       \qquad \mathrm{Res}(F,b_j)=\pm1,
       \qquad b_j(1)=1\pmod N.
$$

Rational factorization and component-evaluation gcds give the
[factor-or-field extraction](factor-or-field-extraction.md).
Every atom and helper is a global unit in every component: its
integer component resultants multiply to $\pm1$. In a selected
component $F_j(1)=0\pmod N$, evaluation at one preserves the
original seed images and sends every helper to one. It need not
exist in components whose value at one is a unit modulo $N$.

Compute the actual helper rank $h_j$ in each candidate component,
retaining an independent subset there. Independence in a product of
fields does not imply independence in each component. With component
degree $d_j$ and real-root count $r_j$, the sufficient signature test
is now

$$
                              d_j+r_j\le2s+2h_j.
$$

For $h_j=0$ this is exactly the old seed-only criterion. For $h_j>0$
it bounds the field's free unit rank by $s+h_j-1$. The actual
generated-rank test may succeed even when this sufficient ambient
test fails. If every root-bearing component passes an applicable
test, extraction returns a factor or a usable model; otherwise the
algorithm may reject. All these are polynomial public tests, not a
probability claim.

For a component of degree $2s$, the new allowance is $r_j\le2h_j$.
More generally, degree $2s+\delta$ permits $\delta+r_j\le2h_j$.
This states the actual tradeoff: extra completion degree consumes
the same helper budget that permits real embeddings. For example,
degree $2s+2h_j-1$ with one real embedding meets the bound.
At $h=O(\log\log n)$ the construction may tolerate that many real
root pairs instead of requiring the earlier zero- or two-real-root
profile. It still needs independent helpers in the selected field;
powers of the coordinate unit alone have helper rank at most one.

The caps are explicit. If $F$ has coefficients bounded by $2^{H_F}$
and a helper polynomial has degree at most $m$ and coefficients
bounded by $2^{L_b}$, Cauchy's bound gives

$$
 \mathrm{house}(b_j(\alpha))
       \le(m+1)2^{L_b}(1+2^{H_F})^m
       \le2^{L_b+\lceil\log_2(m+1)\rceil+m(H_F+1)}.
$$

This yields a polynomial logarithmic cap from expanded polynomial
data. Reduction into the selected power basis, exact relation
computation and helper selection are charged as above.

## 6. A literal helper block for the current interpolation source

There is a concrete way to supply candidate helper units without
calling a norm-equation solver. Choose distinct integers
$a_1,\ldots,a_m$ with $a_j=0\pmod N$, such as $a_j=(j-1)N$, and
put

$$
       B_m(Y)=\prod_{j=1}^m(Y-a_j),
       \qquad F(Y)=1+B_m(Y)G(Y)
$$

for a supplied monic integer $G$ of positive degree. This is an
actual monic integer polynomial and satisfies $F(a_j)=1$.
In every field component its helpers $V_j=\alpha-a_j$ have norm
$1$ or $-1$, hence are global units. In any component selected at
the modular root $Y=1$, their images are all one. Since
$B_m(1)=1\pmod N$, the modular-root condition is simply

$$
                              G(1)=-1\pmod N.
$$

Constructing this helper block and verifying the root condition is
polynomial in its explicit data. The converse is exact: for monic
$F$ with $F(a_j)=1$ at all these distinct integers, successive monic
division gives $F-1=B_mG$ with $G\in\mathbb Z[Y]$. Thus the block
is precisely a list of linear evaluation constraints on the
coefficients of $F$.

It can be combined with the current adaptive conditions

$$
           F\equiv Y^{2e_i}\pmod{Y^2+C_iY-1}
$$

for fixed lifts and expanded exponent choices. The sign is positive
here because these are remainders of the completed $F=H-A$; the
polynomial $H$ is the product of the displayed quadratics, and the
anchor itself has remainder $-Y^{2e_i}$. The remainder
conditions, monicity at a chosen degree, the helper evaluations
and $F(1)=0\pmod N$ form one explicit integer linear system.
Its coefficients include the powers $a_j^k$, with bit lengths
$O(k\log(2+|a_j|))$, and the already charged remainders. HNF
decides integral feasibility and constructs a solution in polynomial
work in this full system. It does not enumerate all bounded-height
solutions, choose a favorable signature, or show that supplied
lift/exponent tuples pass the system at a useful rate. In a degree
range where the remainder interpolant is already unique, helper
constraints are further exact tests, not additional free choices.

Nor does the block assert independence. For example, allowing the
degenerate choice $G=1$ gives $\prod_jV_j=-1$, so its $m$ helpers
have free rank at most $m-1$. The actual rank test and selection of
original independent helpers remain necessary even when all norms
and modular images are acquired.

### A pinned digit source pays for the new pair conditions

The helper evaluation constraints have exact scalar pair tests.
For $k_i(Y)=Y^2+C_iY-1$, the quotient by $(k_i,Y-a_j)$ is
$\mathbb Z/k_i(a_j)\mathbb Z$. Thus the two prescriptions
$F\bmod k_i=Y^{2e_i}$ and $F(a_j)=1$ are integrally compatible
as a pair exactly when

$$
                         a_j^{2e_i}=1\pmod{k_i(a_j)}.
$$

The modulus is nonzero because $C_i>0$ makes $k_i$ irreducible
over $\mathbb Q$, and $\gcd(a_j,k_i(a_j))=1$ follows from its
constant term $-1$. A modulus of absolute value one imposes no
condition. Pairwise compatibility of two helper evaluations is
automatic, since both prescribed values are one.

Choose a numerical period $M\ge2$. For each $(i,j)$ test
$a_j^{2M}=1$ modulo $k_i(a_j)$. On success, factor the small
integer $M$ and peel primes to acquire the exact order
$d_{ij}^{\rm helper}\mid M$ of $a_j^2$ in this residue ring.
On failure assign $d_{ij}^{\rm helper}=M$ and require $e_i=0$.
This is a sufficient restriction; it is not a claim about every
admissible exponent below $M$. Put

$$
                  d_{i0}=\mathop{\mathrm{lcm}}_{1\le j\le m}
                                      d_{ij}^{\rm helper},
$$

with empty lcm one. These moduli divide $M$. Combine them with
the assigned quadratic-pair moduli from
[the period-family sampler](adaptive-exponent-compatibility.md).
Add a vertex $0$ whose exponent is fixed to zero, and impose
$e_i=e_0\pmod{d_{i0}}$ in addition to the original pair
congruences. Every resulting tuple passes all quadratic-quadratic
and quadratic-helper pair tests.

For $p^a\Vert M$ and $1\le k\le a$, form the usual graph with
an edge when $p^k$ divides its assigned modulus. Let $c_{p,k}$
count its components, including the component containing vertex
zero. Give that component digit zero; choose one independent
uniform base-$p$ digit for every other component. Assemble digits
and apply CRT. The same literal expansion/restriction proof gives
a bijection onto the pinned family and the exact count

$$
                       Z_{\rm pin}
                            =\prod_{p^a\Vert M}
                                    p^{\sum_{k=1}^a(c_{p,k}-1)}.
$$

If $Z_{\rm pin}=1$, the all-zero tuple is the only member of
this family. Otherwise rejection of that one tuple costs at most
two expected draws and gives the uniform nonzero law. A nonzero
tuple exists exactly when a top-level graph is disconnected; a
component $S$ not containing zero gives the explicit witness
$e_i=(M/p)\mathbf1_{i\in S}$ for that top-level prime.

All power tests, graphs, counts, digit draws and CRT have polynomial
expected work in $s,m,M$ and the explicit lift and center bit lengths.
Moduli $k_i(a_j)$ are not factored. The numerical period and expanded
exponent costs are charged. These public selections preserve the
original private root fibers.

This is a source for an explicitly restricted **pair-compatible**
family. It does not identify pair compatibility with full integer
interpolation, and its local $M$th-power tests do not establish a
coordinate-period hypothesis for any full integral quotient. The
global completion test remains part of the source cost. Likewise,
applying $A(a_j)=1$ to the negative-remainder anchor instead would
give an affine minus-one power condition; that different prescription
is not the pinned subgroup constructed here.

When the stronger full coordinate-period tests pass, the
[integral exponent kernel](integral-exponent-period-kernel.md)
acquires the entire simultaneous integral lattice, including these
linear helper values. Those tests are distinct from the local pair
tests above; expanded completions still charge numerical $M$.
The [monic modular-root construction](integral-period-monic-completion.md)
then enforces $F(1)=0$ without a modular-value rejection, preserving
all seed and helper unit certificates. Its extra degree is included
in the actual component rank test.

This identifies a narrower source target for a slowly growing
helper budget: construct compatible completions with the evaluation
rows above, acquire $h=O(\log\log n)$ independent helpers in the
root-bearing component, and obtain the relaxed component rank at
the fully charged conditional rate. Choosing $G$ or the exponents
using only square images preserves the private-root fibers. A
field construction using the private roots would require a separate
source proof. The polynomial helper block and the new readout do
not establish the missing joint admission law or a new complete
factoring bound.

The saturated-index argument and its bit-cost consequences are
ordinary mathematics. No additional Lean claim, unit-basis oracle,
maximal-order computation or numerical experiment is used here.
