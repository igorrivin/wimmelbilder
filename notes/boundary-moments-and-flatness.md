# Boundary moments and a sufficient flatness certificate

These are ordinary linear-algebra proofs about the completed consequence
space, not new implementations or uniform completeness theorems for
multiplication. The weakest useful target remains a first-factor affine
image of rank \(O(\log n)\), polynomial expected candidate count, or a
polynomial complete-trial cost/success ratio on a factor-containing public
class. Exact rank zero or one is a stronger target that admits a precise
dual formulation.

## 1. Setup and soundness hypotheses

Let
\[
 \mathcal B=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i),
 \qquad F_d=\{\text{squarefree polynomials of degree at most }d\}.
\]
Let \(G\subseteq F_2\) be the immutable original equations, with Boolean
solution set \(Z\subseteq\mathbb F_2^V\). Suppose
\(R\subseteq F_2\) is a supplied subspace satisfying
\[
 G\subseteq R,
 \qquad r(a)=0\quad(r\in R,\ a\in Z),
 \qquad L(R)=R,                                           \tag{1}
\]
where \(L(R)=(R+\sum_i x_iR)\cap F_2\).
The second condition is essential: an arbitrary larger stable space can
discard genuine solutions. The worklist establishes that condition by
its local derivation invariant; it does not assume known solutions.

Let \(f_1,\ldots,f_\alpha\in F_1\) be the observed first-factor bits in
the current chart, and put
\[
                    B=\operatorname{span}\{1,f_1,\ldots,f_\alpha\}.
\]
For a proper-factor circuit on a promised distinct semiprime, a
factor-containing ordered length class has one or two distinct genuine
first-factor vectors. The usual circuit also has a unique internal
extension for each factor pair. Boundary statements below need only the
projected vectors; the full flatness theorem counts full assignments.

## 2. Exact boundary information as a dual extension statement

Write \(R^\perp\subseteq F_2^*\) for the linear functionals that vanish
on \(R\). Restriction to \(B\) gives exactly
\[
 \{\lambda|_B:\lambda\in R^\perp\}
       =(R\cap B)^\perp\subseteq B^*.                     \tag{2}
\]
One inclusion is immediate. For the reverse, a functional on \(B\)
vanishing on \(R\cap B\) defines one on the image of \(B\) in \(F_2/R\).
Extend a basis of that image to a basis of \(F_2/R\), assigning arbitrary
values on the added basis vectors. Pullback gives the required extension.
This is finite-dimensional linear extension, not a probabilistic moment
representation theorem.

For each distinct genuine boundary point \(a\), let \(e_a\in B^*\) be
its evaluation functional. Soundness gives
\[
          \operatorname{span}\{e_a\}
              \subseteq\{\lambda|_B:\lambda\in R^\perp\}. \tag{3}
\]
With one point, its functional is nonzero because \(e_a(1)=1\).
With two distinct boundary points, the constant and a differing observed
coordinate show that their functionals are independent.

The exact boundary-completeness target is equality in (3). By (2), this
is equivalent to
\[
        \dim B/(B\cap R)=\#\{\text{genuine boundary points}\}. \tag{4}
\]
For a nonempty genuine class, \(1\notin R\). Normalized functionals with
\(\lambda(1)=1\) form an affine space of dimension
\[
                  r=\dim B/(B\cap R)-1.                  \tag{5}
\]
Their values on the observed coordinates identify them uniquely, since
those coordinates and the constant span \(B\). This is exactly the
acquired first-factor affine image. Therefore (4) gives rank zero for a
singleton boundary and rank one for two distinct boundaries. In the latter
case the normalized elements of \(\operatorname{span}\{e_a,e_b\}\) are
precisely \(e_a,e_b\).

A general proof of (4) would be stronger than necessary for polynomial
readout. It is enough, for example, to bound \(r\le c\log n\), or to
bound \(\mathbb E[2^r]\) with polynomial preparation and per-candidate
checking costs. A randomized capped direct search needs an actual
factor-containing class and a useful rank at a sufficient conditional
rate, not exact boundary recovery on every class or every seed.

## 3. A public witness when exact boundary completeness fails

If the acquired boundary image has rank at least two, generate any three
distinct vectors from its affine basis. For a promised distinct semiprime,
at most two encode proper divisors in the ordered class. Test each by the
public range/length and division checks. At least one is a spurious
boundary assignment \(d\); this argument does not require finding either
true factor first.

The vector \(d\) obeys the acquired affine boundary relations. It thus
defines a normalized functional on \(B/(B\cap R)\), which extends by
(2) to \(\lambda\in R^\perp\). This extension can be acquired by Gaussian
elimination with one unknown moment per degree-at-most-two monomial,
constraints \(\lambda(r)=0\) for a basis of \(R\),
\(\lambda(1)=1\), and \(\lambda(f_i)=d_i\). Every resulting row evaluation
and every failed divisor check is directly verifiable.

The witness refutes exact boundary completeness of that particular space
and presentation. It does not refute useful rank \(O(\log n)\), another
presentation, stronger inference or a polynomial expected-time factoring
algorithm. Such functionals need not be multiplicative or nonnegative;
calling them moments imports no positivity or independence premise.

## 4. Flatness defines multiplication on the affine quotient

Suppose, in addition to (1), that
\[
       \dim(F_2/R)=\dim(F_1/(R\cap F_1)).                  \tag{6}
\]
Let \(U=F_1/(R\cap F_1)\). Its natural map into \(F_2/R\) is injective,
so (6) makes it an isomorphism. Let \(\nu:F_2\to U\) be the quotient map
followed by its inverse. On \(F_1\), \(\nu\) is the original affine
quotient map.

Define an operator on \(U\) for each coordinate by
\[
                       T_i\nu(f)=\nu(x_if),\quad f\in F_1. \tag{7}
\]
This is well-defined. If two affine representatives differ by
\(a\in R\cap F_1\), then \(x_ia\) is quadratic and belongs to
\(L(R)=R\), so it has zero image under \(\nu\).

Choose affine representatives \(a_i,a_j\) of \(T_i\nu(f),T_j\nu(f)\),
and set \(r_i=x_if-a_i\in R\), \(r_j=x_jf-a_j\in R\).
Boolean idempotence gives
\[
 x_ia_i-a_i=r_i-x_ir_i.
\]
The right side lies in \(R+\sum_kx_kR\), while the left side is quadratic;
saturation therefore puts it in \(R\). Hence \(T_i^2=T_i\).
Similarly,
\[
 x_ia_j-x_ja_i=x_jr_i-x_ir_j\in R+\sum_kx_kR.
\]
Its degree is at most two, so it lies in \(R\) and
\[
                         T_iT_j=T_jT_i.                  \tag{8}
\]
Thus flatness and saturation yield commuting idempotents, not merely
unrelated choices of quadratic normal forms.

## 5. Cyclicity identifies exactly the original solutions

Let \(e=\nu(1)\). Then \(T_ie=\nu(x_i)\), and the vectors
\(e,T_1e,\ldots,T_Ve\) span \(U\). In particular \(e\) is cyclic for
the algebra generated by the commuting operators.

For a squarefree quadratic \(g\), equations (7)–(8) give
\[
                            g(T)e=\nu(g).
\]
If \(g\in G\subseteq R\), this is zero. Commutation and cyclicity imply
\(g(T)=0\) on all of \(U\), not just on the cyclic vector.

For each Boolean assignment \(a\), form the operator
\[
 E_a=\prod_i
       \begin{cases}T_i,&a_i=1,\\ I-T_i,&a_i=0.\end{cases} \tag{9}
\]
The commuting idempotents give pairwise orthogonal projectors with sum
\(I\). Their images are the joint eigenspaces with eigenvalues \(a_i\).
For every \(u=f(T)e\),
\(E_au=f(a)E_ae\); thus each nonzero image has dimension exactly one.
On it, \(g(T)=0\) implies \(g(a)=0\). Every nonzero component therefore
corresponds to a genuine original solution.

Conversely, let \(a\in Z\). By soundness, evaluation of affine
representatives descends to a functional \(\epsilon_a:U\to\mathbb F_2\).
It is nonzero since \(\epsilon_a(e)=1\). For an affine representative
\(f\), if \(h\) represents \(T_i\nu(f)\), then \(x_if-h\in R\), so
\[
                     \epsilon_a(T_i\nu(f))=a_i\epsilon_a(\nu(f)).
\]
Therefore \(\epsilon_a(E_ae)=1\), and \(E_a\) has nonzero image.
No genuine solution is omitted. We conclude
\[
                             \boxed{\dim U=|Z|}.          \tag{10}
\]
If \(U=0\), then \(1\in R\) and soundness forces \(Z=\varnothing\).
The same equality covers that case. For a nonempty parsimonious proper-factor
class on a distinct semiprime, \(|Z|\) is one or two, so flatness forces
an affine chart of dimension zero or one and permits checked readout.

The projectors (9) are a proof, not a proposal to enumerate \(2^V\)
assignments. Given the matrices, successive splitting into the kernels of
\(T_i\) and \(T_i-I\) yields the nonzero joint components by polynomial
linear algebra: their dimensions sum to \(\dim U\le V+1\), and there are
at most that many components. Constructing normal forms, matrices, ranks
and verifying reconstructed assignments all remain charged. No such new
flatness solver is implemented in this note.

## 6. What is still missing

Flatness is stronger than exact first-factor boundary recovery, which is
itself stronger than the useful logarithmic-rank target. It is a public
sufficient rank test, not a theorem supplied by circuit acyclicity, local
functional gates or a two-point solution promise. The present worklist has
no proof that it reaches (6), (4), or even useful logarithmic boundary rank
uniformly on multiplication inputs.

A future structural proof must use arithmetic information to exclude
spurious boundary functionals or establish a weaker useful-rank law.
A broader declared family can test these predicates and supply explicit
negative witnesses where appropriate. Its success/cost interpretation
must still hold for each fixed input and actual presentation distribution;
finite successes do not establish the missing uniform probability theorem.
These arguments are ordinary proofs. The current
[early-readout Lean module](../formalization/Wimmelbilder/EarlyQuadraticReadout.lean)
formalizes active-coordinate transport and a monitored-event implication,
not (6)–(10) or an arithmetic completeness theorem.
