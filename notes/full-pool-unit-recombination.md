# Full-pool unit recombination in a certified factor presentation

[Certified norm reduction in a retained ideal block](certified-block-ideal-reduction.md)
acquires a certified factor-refinement cone in the written monogenic
order $`\mathcal O=\mathbb Z[\alpha]`$ without computing the maximal
order or factoring $`\mathrm{disc}(f)`$. Because general norm
minimization over that cone solves an integer linear program via Kannan's
algorithm in $`q^{O(q)}\mathrm{poly}(L)`$ time, its loop restricts to
blocks of size $`q=O(\log^{\ast} n)`$ inside a polynomial-size pool of
$`P=\mathrm{poly}(n)`$ probes, costing $`n^{O(\log^{\ast} n)}`$
nonrecursive work and missing any unit-ideal recombination whose minimal
support exceeds $`q`$.

This note proves that **zero-exponent recombination in the acquired
certified factor presentation** can be decided and extracted across the
**entire** polynomial-size pool $`K_1,\ldots,K_P`$ in deterministic
polynomial bit time. Every resulting vector certifies a unit-ideal hit.
Completeness concerns $`\ker_{\mathbb Z}(E)`$; without a faithful factor
presentation it does not concern all actual ideal relations. Within
that scope there are two arithmetic regimes:

1. **Principal-state odd-sum recombination (Section 2):** Computing a
   saturated $`\mathbb Z`$-basis of $`\ker_{\mathbb Z}(E)`$ on the full
   pool via Hermite normal form (HNF) decides in deterministic
   $`\mathrm{poly}(n)`$ time whether there exists $`e\in\mathbb Z^P`$
   with $`Ee=0`$ and odd coordinate sum $`\sum_{i=1}^P e_i=2u+1`$. Every
   such vector automatically lies in the certified cone $`Ee\ge0`$,
   certifies $`\prod_{i=1}^P K_i^{e_i}=\mathcal O`$ without assuming
   basis comaximality, produces an actual written-order unit
   $`\varepsilon_e=\eta_0^{-(2u+1)}\prod_{i=1}^P\beta_i^{2e_i}\in\mathcal O^\times`$
   with polynomial-bit compact exponents, and transports the private
   root fiber bijectively via
   $`h_{\varepsilon_e}=\eta_0(g)^{-u}h_{\eta_0}^{-1}\prod_{i=1}^P\beta_i(g)^{e_i}\bmod N`$.
   No rational-anchor numerator factorizations are needed.
2. **Arbitrary $`2`$-torsion class recombination, including non-principal
   $`J`$ (Section 3):** When $`[J]\ne[\mathcal O]`$ in
   $`\mathrm{Pic}(\mathcal O)[2]`$, no odd-sum vector can exist in
   $`\ker_{\mathbb Z}(E)`$; every $`w\in\ker_{\mathbb Z}(E)`$ has even
   sum $`\sum_{i=1}^P w_i=2u'(w)`$. Nevertheless, because $`[J]^2=[\mathcal O]`$,
   elements with **odd half-sum** $`u'(w)\equiv1\pmod2`$ CAN and do
   occur! Every basis vector $`w^{(r)}`$ of the even-sum kernel lattice
   $`\mathcal K_{\rm even}`$ yields a written-order unit
   $`u_r=\eta_0^{-u'_r}\prod_{i=1}^P\beta_i^{w^{(r)}_i}\in\mathcal O^\times`$.
   At the rational anchor $`g=r_0/Q\bmod N`$ of the
   [original-seed square-anchor source](original-seed-square-anchor-source.md),
   the short integer numerators $`V_i=Q^{d_i}\beta_i(r_0/Q)\in\mathbb Z`$
   have bit length at most the probe-norm scale already charged to the
   smaller-input recursive factorer. Stacking their rational prime/sign
   exponent parities beneath the
   [compact square-kernel matrix](compact-square-kernel-readout.md)
   computes, in deterministic $`\mathrm{poly}(n)`$ time, a binary kernel
   basis characterizing the subset products
   $`\prod_r u_r^{c_r}=y^2\in K^{\times 2}`$ whose **probe part**
   $`\prod_{r,i}\beta_i(r_0/Q)^{c_rw_i^{(r)}}`$ is a rational square
   $`R_{\rm rat}^2\in\mathbb Q^{\times 2}`$. The rational matrix omits
   $`\eta_0`$; the entire unit product is not asserted to be a rational
   square at the anchor. Any solution with odd total half-sum
   $`\sum_r c_r u'_r=2v+1`$ publicly extracts


$$
h_{\rm pub}\equiv y(g) R_{\rm rat}^{-1} \eta_0(g)^{v+1}\pmod N,
   \qquad h_{\rm pub}^2\equiv\eta_0(g)\equiv h_{\eta_0}^2\pmod N,
$$


   splitting a distinct-odd-prime semiprime $`N=pq`$ with exact
   conditional probability $`1/2`$ on a conditionally uniform four-root
   fiber.

Neither theorem asserts a lower bound on the probability that a sampled
pool achieves $`\ker_{\mathbb Z}(E)\ne0`$ or an odd half-sum square
dependency; what they remove is the superpolynomial recombination and
cochain-expansion cost within the acquired presentation once such a
pool is present. They do not prove that refinement acquires a faithful
presentation of every ideal relation.

---

## 1. Full-pool factor refinement and saturated integer kernel

Let $`f\in\mathbb Z[X]`$ be monic irreducible of degree $`D`$,
$`K=\mathbb Q(\alpha)`$, and $`\mathcal O=\mathbb Z[\alpha]`$, equipped
with $`\alpha\mapsto g\pmod N`$ satisfying $`f(g)\equiv0\pmod N`$ and
$`f'(g)\in(\mathbb Z/N\mathbb Z)^\times`$. Let $`J\subseteq\mathcal O`$
be a nonzero integral invertible ideal satisfying $`J^2=(\eta_0)`$ with
$`\eta_0\in\mathcal O`$, $`\eta_0(g)\in(\mathbb Z/N\mathbb Z)^\times`$,
and a retained private root $`h_{\eta_0}\in(\mathbb Z/N\mathbb Z)^\times`$
with $`h_{\eta_0}^2\equiv\eta_0(g)\pmod N`$.

Supply a pool of $`P=\mathrm{poly}(n)`$ probes: nonzero elements
$`\beta_1,\ldots,\beta_P\in J\subseteq\mathcal O`$ represented by integer
polynomials of degree $`d_i<D`$, with verified unit gates
$`\beta_i(g)\in(\mathbb Z/N\mathbb Z)^\times`$, invertible residual
ideals $`K_i=(\beta_i)J^{-1}\subseteq\mathcal O`$ given by power-basis
HNFs, and factored integer norms $`R_i=[\mathcal O:K_i]\le2^\rho`$ where
$`\rho=\mathrm{poly}(n)`$.

Run the pairwise sum/colon refinement of
[certified block reduction, Section 1](certified-block-ideal-reduction.md#1-acquire-a-factor-matrix-in-the-original-order)
directly on the **entire** pool $`K_1,\ldots,K_P`$. Because the product
of basis norms starts at most $`2^{P\rho}`$ and halves on every
accepted split, there are at most $`P\rho`$ replacements and at most
$`s\le P\rho`$ proper invertible basis ideals $`B_1,\ldots,B_s\subseteq\mathcal O`$.
Thus the refinement terminates in deterministic $`\mathrm{poly}(P,\rho,L)=\mathrm{poly}(n)`$
bit work with verified identities


$$
K_i=\prod_{j=1}^s B_j^{E_{j,i}},\qquad 0\le E_{j,i}\le\rho,
\qquad E=(E_{j,i})\in\mathbb Z_{\ge0}^{s\times P}.
$$


These identities certify $`Ee=0\Longrightarrow\prod_iK_i^{e_i}=\mathcal O`$.
The converse is not assumed. For example, in $`\mathcal O=\mathbb Z[z]`$,
$`z^3=16`$, take $`K_1=4\mathcal O`$ and $`K_2=z\mathcal O`$.
Their sum has basis $`(4,z,z^2)`$ and index $`4`$, while its square has
basis $`(16,4z,z^2)`$ and index $`64\ne4^2`$, so that sum is not
invertible and safe refinement may stop. The acquired presentation
$`E=I_2`$ has zero kernel, although $`K_1^{-2}K_2^3=\mathcal O`$ is
an actual odd-sum relation. This example has a legal public map modulo
$`55`$ at $`z\mapsto36`$, with derivative $`38`$ and unit probe values.
It shows why full-pool coverage of the input columns does not itself
establish coverage of all ideal relations.

Next compute a **saturated** $`\mathbb Z`$-basis
$`v^{(1)},\ldots,v^{(d_{\ker})}\in\mathbb Z^P`$ of the integer kernel


$$
\ker_{\mathbb Z}(E)=\left\lbrace e\in\mathbb Z^P:Ee=0\right\rbrace
$$


by transforming $`E`$ to column Hermite normal form $`EU=[H\mid 0]`$
with unimodular $`U\in\mathrm{GL}_P(\mathbb Z)`$ (for example via
[Kannan–Bachem, Theorem 2](https://doi.org/10.1137/0208040) or
Storjohann–Labahn, already used for integer kernels in
[low-degree lattice probes](short-lattice-ideal-probes.md#1-acquire-the-coefficient-lattice)).
The trailing $`d_{\ker}=P-\mathrm{rank}(E)`$ columns of $`U`$ form an
exact $`\mathbb Z`$-basis of $`\ker_{\mathbb Z}(E)`$, computed in
deterministic $`\mathrm{poly}(s,P,\log(\rho+2))=\mathrm{poly}(n)`$ bit
work, and every entry $`v^{(r)}_i`$ has polynomial bit length.

> **Why HNF saturation is essential (and naive Cramer pivot vectors are
> insufficient):** If one instead chooses an invertible $`r_E\times r_E`$
> minor $`C`$ of $`E`$ with $`\Delta=\det(C)`$, the Cramer vectors
> $`(-\mathrm{adj}(C)c_j,\Delta)`$ generate only a sublattice of index
> dividing $`|\Delta|^{P-r_E}`$ inside $`\ker_{\mathbb Z}(E)`$. Whenever
> $`\Delta`$ is even, multiplying a genuine odd-sum vector by $`\Delta`$
> turns its coordinate sum even and hides the solution. Unimodular HNF
> preserves $`\mathbb Z^P`$ exactly and loses no parity information.

---

## 2. Principal-state odd-sum unit-ideal recombination

Write $`\sigma(e):=\sum_{i=1}^P e_i`$ for the coordinate-sum linear
functional $`\mathbb Z^P\to\mathbb Z`$.

**Theorem 2.1 (Full-pool odd-sum unit extraction and root bijection).**

1. *There exists $`e\in\ker_{\mathbb Z}(E)`$ with $`\sigma(e)`$ odd if
   and only if $`\sigma(v^{(r)})`$ is odd for at least one HNF basis
   vector $`v^{(r)}`$ ($`1\le r\le d_{\ker}`$).*
2. *Let $`e\in\ker_{\mathbb Z}(E)`$ satisfy $`\sigma(e)=2u+1`$ ($`u\in\mathbb Z`$).
   Then $`Ee=0`$ lies in the certified cone $`Ee\ge0`$, and in the group
   of invertible fractional $`\mathcal O`$-ideals:*


$$
\prod_{i=1}^P K_i^{e_i}=\prod_{j=1}^s B_j^{(Ee)_j}=\mathcal O,\qquad
     \left(\prod_{i=1}^P\beta_i^{e_i}\right)=J^{2u+1}.
$$


   *Consequently $`\gamma_e:=\eta_0^{-u}\prod_{i=1}^P\beta_i^{e_i}`$
   satisfies $`\gamma_e\mathcal O=J`$ (certifying that $`J`$ is principal
   in $`\mathcal O`$), and*


$$
\varepsilon_e:=\frac{\gamma_e^2}{\eta_0}
     =\eta_0^{-(2u+1)}\prod_{i=1}^P\beta_i^{2e_i}\in\mathcal O^\times
$$


   *is an actual unit of the written order $`\mathcal O`$.*
3. *In $`(\mathbb Z/N\mathbb Z)^\times`$, define*


$$
C_{\rm pub}(e):=\eta_0(g)^{-u}\prod_{i=1}^P\beta_i(g)^{e_i},
     \qquad
     h_{\varepsilon_e}:=C_{\rm pub}(e) h_{\eta_0}^{-1}.
$$


   *Then $`h_{\varepsilon_e}^2=\varepsilon_e(g)`$ in $`\mathbb Z/N\mathbb Z`$,
   and the map $`h\mapsto C_{\rm pub}(e)h^{-1}`$ is an exact bijection*


$$
\left\lbrace h\in(\mathbb Z/N\mathbb Z)^\times:h^2=\eta_0(g)\right\rbrace
      \xrightarrow{ \sim }
     \left\lbrace h'\in(\mathbb Z/N\mathbb Z)^\times:(h')^2=\varepsilon_e(g)\right\rbrace
$$


   *determined solely by public data.*

*Proof.*
(1) Every $`e\in\ker_{\mathbb Z}(E)`$ has the form
$`e=\sum_{r=1}^{d_{\ker}} z_r v^{(r)}`$ with $`z_r\in\mathbb Z`$, so
$`\sigma(e)=\sum_{r=1}^{d_{\ker}} z_r\sigma(v^{(r)})`$. If every
$`\sigma(v^{(r)})`$ is even, then $`\sigma(e)`$ is even for all
$`e\in\ker_{\mathbb Z}(E)`$; conversely, if $`\sigma(v^{(r_0)})`$ is odd,
$`e=v^{(r_0)}\in\ker_{\mathbb Z}(E)`$ already has odd sum.

(2) Each $`B_j`$ and $`J`$ is an invertible $`\mathcal O`$-ideal, so
fractional ideal multiplication is a group homomorphism from
$`\mathbb Z^s`$ and $`\mathbb Z^P`$:


$$
\prod_{i=1}^P K_i^{e_i}
=\prod_{i=1}^P\left(\prod_{j=1}^s B_j^{E_{j,i}}\right)^{e_i}
=\prod_{j=1}^s B_j^{\sum_{i=1}^P E_{j,i}e_i}
=\prod_{j=1}^s B_j^0=\mathcal O.
$$


Note that no comaximality among $`B_1,\ldots,B_s`$ is required because
every resulting exponent is zero. Substituting $`K_i=(\beta_i)J^{-1}`$
gives $`\mathcal O=\bigl(\prod_{i=1}^P\beta_i^{e_i}\bigr)J^{-(2u+1)}`$,
hence $`\bigl(\prod_{i=1}^P\beta_i^{e_i}\bigr)=J^{2u+1}=(\eta_0^u)J`$.
Dividing by the principal fractional ideal $`(\eta_0^u)`$ yields
$`\gamma_e\mathcal O=J`$. Squaring and dividing by $`(\eta_0)=J^2`$
yields $`\varepsilon_e\mathcal O=J^2(J^2)^{-1}=\mathcal O`$. Therefore
$`1\in\varepsilon_e\mathcal O`$ and $`\varepsilon_e\in\mathcal O`$, so
both $`\varepsilon_e`$ and $`\varepsilon_e^{-1}`$ lie in $`\mathcal O`$,
i.e., $`\varepsilon_e\in\mathcal O^\times`$.

(3) In the commutative group $`(\mathbb Z/N\mathbb Z)^\times`$,


$$
h_{\varepsilon_e}^2
=\eta_0(g)^{-2u}\bigl(h_{\eta_0}^2\bigr)^{-1}\prod_{i=1}^P\beta_i(g)^{2e_i}
=\eta_0(g)^{-(2u+1)}\prod_{i=1}^P\beta_i(g)^{2e_i}
=\varepsilon_e(g).
$$


Conversely, the inverse map $`h'\mapsto C_{\rm pub}(e)(h')^{-1}`$ sends
any root $`(h')^2=\varepsilon_e(g)=C_{\rm pub}(e)^2\eta_0(g)^{-1}`$ back
to a root $`h`$ with $`h^2=C_{\rm pub}(e)^2\varepsilon_e(g)^{-1}=\eta_0(g)`$,
and both compositions equal the identity because
$`C_{\rm pub}(e)\bigl(C_{\rm pub}(e)x^{-1}\bigr)^{-1}=x`$. Since $`E`$,
$`u`$, and $`C_{\rm pub}(e)`$ depend only on public data and public coins,
any uniform or conditionally uniform distribution on the private fiber of
$`\eta_0(g)`$ pushes forward to the identical law on the fiber of
$`\varepsilon_e(g)`$. $`\square`$

Passing $`\varepsilon_e`$ (represented by its compact exponent vector
$`(-2u-1, 2e_1,\ldots,2e_P)`$ over the integral polynomial-height base
atoms $`\eta_0,\beta_1,\ldots,\beta_P\in\mathcal O`$) together with the
square-anchor helpers $`\xi_0,\ldots,\xi_{m-1}`$ directly into the
[compact square-kernel reader](compact-square-kernel-readout.md) computes
any global square relation $`y^2=\varepsilon_e\prod_l\xi_l^{c_l}`$ and
its modular square root in deterministic $`\mathrm{poly}(n)`$ bit work.

---

## 3. Non-principal $`2`$-torsion ideals via even-sum odd-half-sum units

What happens when $`[J]\ne[\mathcal O]`$ has order $`2`$ in
$`\mathrm{Pic}(\mathcal O)`$? Then $`J^{2u+1}`$ is never principal, so
Theorem 2.1(1) rightly reports that $`\sigma(v^{(r)})`$ is **even** for
every $`1\le r\le d_{\ker}`$. Yet because $`[K_i]=[J]^{-1}`$ satisfies
$`[K_i]^2=[\mathcal O]`$, combinations with $`\sigma(w)=2u'(w)`$ and
**$`u'(w)`$ odd** (such as $`w=(1,1,1,-1)`$, $`\sigma(w)=2`$, $`u'(w)=1`$)
* have no class-group parity obstruction*!

Construct an exact $`\mathbb Z`$-basis $`w^{(1)},\ldots,w^{(d_{\ker})}`$
of the even-sum kernel sublattice


$$
\mathcal K_{\rm even}
:=\left\lbrace w\in\ker_{\mathbb Z}(E):\sigma(w)\equiv0\pmod2\right\rbrace
$$


from the HNF basis $`v^{(1)},\ldots,v^{(d_{\ker})}`$ as follows:

- If $`\sigma(v^{(r)})`$ is even for every $`r`$, set $`w^{(r)}=v^{(r)}`$.
- Otherwise reorder so that $`\sigma(v^{(1)})`$ is odd, and set
  $`w^{(1)}=2v^{(1)}`$ and, for $`r\ge2`$, $`w^{(r)}=v^{(r)}`$ if
  $`\sigma(v^{(r)})`$ is even and $`w^{(r)}=v^{(r)}-v^{(1)}`$ if
  $`\sigma(v^{(r)})`$ is odd.

Every $`w=\sum_{r=1}^{d_{\ker}} z_r v^{(r)}\in\ker_{\mathbb Z}(E)`$ has
even sum if and only if $`z_1+\sum_{r\ge2,\text{ odd}} z_r`$ is even, so
$`w^{(1)},\ldots,w^{(d_{\ker})}`$ is an exact $`\mathbb Z`$-basis of
$`\mathcal K_{\rm even}`$ with polynomial-bit integer entries.

For each $`1\le r\le d_{\ker}`$, put
$`u'_r:=\sigma(w^{(r)})/2\in\mathbb Z`$ and define


$$
u_r:=\eta_0^{-u'_r}\prod_{i=1}^P\beta_i^{w^{(r)}_i}\in K^\times.
$$


Because $`Ew^{(r)}=0`$ and $`\sum_{i=1}^P w^{(r)}_i=2u'_r`$, the same
invertible-ideal calculation gives
$`\bigl(\prod_{i=1}^P\beta_i^{w^{(r)}_i}\bigr)=J^{2u'_r}=(\eta_0^{u'_r})`$,
hence $`u_r\mathcal O=\mathcal O`$ and **$`u_r\in\mathcal O^\times`$ is a
written-order unit** represented compactly over
$`\eta_0,\beta_1,\ldots,\beta_P`$.

Now specialize to the rational anchor $`g\equiv r_0 Q^{-1}\pmod N`$ of
[the original-seed square-anchor source](original-seed-square-anchor-source.md),
where $`0<r_0<Q`$, $`\gcd(Q,N)=1`$, and $`\log_2 Q=B=\lceil\sqrt n\rceil`$.
For each probe polynomial $`\beta_i(X)=\sum_{j=0}^{d_i}\beta_{i,j}X^j\in\mathbb Z[X]`$
($`d_i=\deg\beta_i<D`$), compute the exact integer numerator


$$
V_i:=Q^{d_i}\beta_i(r_0/Q)=\sum_{j=0}^{d_i}\beta_{i,j}r_0^j Q^{d_i-j}\in\mathbb Z.
$$


**Lemma 3.1 (Short rational-anchor numerator bound and unit gate).**
*Assume the probe already satisfies $`|\mathrm{Nm}_{K/\mathbb Q}(\beta_i(\alpha))|<N`$
and $`\gcd(\beta_i(g),N)=1`$. Then $`V_i\ne0`$, $`\gcd(|V_i|,N)=1`$, and*


$$
\log_2|V_i|\le d_i\log_2 Q+\log_2\lVert \beta_i\rVert _1.
$$


*In particular, in the original-seed field ($`D\asymp\sqrt n`$,
$`\log_2 Q=\lceil\sqrt n\rceil`$):*

- *for [finite-quotient probes](finite-quotient-ideal-probes.md) with
  $`S>1`$ and $`L=\lceil\log_2 S\rceil`$, $`d_i<2L`$ and $`\lVert \beta_i\rVert _1\le 4LS^2`$
  give $`\log_2|V_i|\le 2BL+2L+\log_2(4L)=O(\sqrt n L)`$;*
- *for [truncated lattice probes](short-lattice-ideal-probes.md) at
  $`L=n^{\sigma+o(1)}`$ ($`0<\sigma<1`$), $`d_i<r\asymp n^{\sigma/2+o(1)}`$
  gives $`\log_2|V_i|\le n^{(1+\sigma)/2+o(1)}`$.*

*Proof.* Reducing $`V_i`$ modulo $`N`$ gives
$`V_i\equiv Q^{d_i}\beta_i(g)\pmod N`$, which is a product of units in
$`\mathbb Z/N\mathbb Z`$; hence $`\gcd(|V_i|,N)=1`$ and in particular
$`V_i\ne0`$. Since $`0<r_0<Q`$,
$`|V_i|\le\sum_{j=0}^{d_i}|\beta_{i,j}|Q^{d_i}=\lVert \beta_i\rVert _1 Q^{d_i}`$. $`\square`$

Check the explicit smaller-input guard $`|V_i|<N`$ and call the **same smaller-input
recursive factorer** on $`|V_i|`$, charging every call alongside the
probe's residual-norm factorization. In the first regime the guard
holds eventually when $`L=\mathrm{polylog}(n)`$, or whenever the
displayed bound $`2BL+2L+\log_2(4L)<n-1`$ is checked; arbitrary
$`L=\lceil\log_2S\rceil`$ does not ensure it. In the second regime
the bound is $`o(n)`$ for fixed $`\sigma<1`$. Let
$`\mathcal P_{\rm rat}=\lbrace -1,Q\rbrace \cup\lbrace p\text{ prime}:p\mid\prod_{i=1}^P |V_i|\rbrace `$
be the resulting polynomial-size rational signed-prime base, and let
$`\nu_{p,i}\in\mathbb Z`$ denote the exponent of $`p\in\mathcal P_{\rm rat}`$
in the nonzero rational number $`\beta_i(r_0/Q)=V_i Q^{-d_i}\in\mathbb Q^\times`$
(with $`\nu_{-1,i}\in\lbrace 0,1\rbrace `$ the sign bit of $`V_i`$). Note that every
prime in $`\mathcal P_{\rm rat}\setminus\lbrace -1\rbrace `$ is coprime to $`N`$.

**Theorem 3.2 (Full-pool joint algebraic/rational recombination for arbitrary $`2`$-torsion $`J`$).**
*For $`1\le r\le d_{\ker}`$ and $`p\in\mathcal P_{\rm rat}`$, put
$`\mu_{p,r}:=\sum_{i=1}^P w^{(r)}_i\nu_{p,i}\in\mathbb Z`$ and
$`\bar\mu_{p,r}:=\mu_{p,r}\bmod2\in\mathbb F_2`$. Stack the rational
parity matrix $`\bar M=(\bar\mu_{p,r})`$ directly beneath the compact
character matrix $`C_X\bar E_{\rm unit}^\top`$ of the units
$`u_1,\ldots,u_{d_{\ker}}`$ from
[Theorem 3.1 of the compact reader](compact-square-kernel-readout.md).
Suppose $`c\in\lbrace 0,1\rbrace ^{d_{\ker}}`$ lies in the joint binary kernel*


$$
C_X\bar E_{\rm unit}^\top c^\top = 0,
\qquad
\bar M c^\top = 0,
$$


*and satisfies the odd half-sum condition*


$$
U_{\rm tot}(c):=\sum_{r=1}^{d_{\ker}} c_r u'_r = 2v+1\qquad(v\in\mathbb Z).
$$


*Compute the modular algebraic square root
$`y_{\rm mod}\in(\mathbb Z/N\mathbb Z)^\times`$ of
$`\prod_{r=1}^{d_{\ker}} u_r(g)^{c_r}`$ by
[Theorem 4.1 of the compact reader](compact-square-kernel-readout.md),
and compute the modular rational square root*


$$
R_{\rm rat}:=\prod_{p\in\mathcal P_{\rm rat},\ p\ne-1}
  p^{\left(\sum_{r=1}^{d_{\ker}} c_r\mu_{p,r}\right)/2}
  \in(\mathbb Z/N\mathbb Z)^\times.
$$


*Then the publicly computed residue*


$$
h_{\rm pub}:=y_{\rm mod}\cdot R_{\rm rat}^{-1}\cdot\eta_0(g)^{v+1}
\in(\mathbb Z/N\mathbb Z)^\times
$$


*satisfies*


$$
h_{\rm pub}^2 = \eta_0(g) = h_{\eta_0}^2\qquad\text{in }\mathbb Z/N\mathbb Z.
$$


*Proof.* By $`C_X\bar E_{\rm unit}^\top c^\top=0`$ and
[Theorem 4.1 of the compact reader](compact-square-kernel-readout.md),
$`\prod_{r=1}^{d_{\ker}} u_r^{c_r}\in K^{\times 2}`$ and
$`y_{\rm mod}^2=\prod_{r=1}^{d_{\ker}} u_r(g)^{c_r}`$ in
$`\mathbb Z/N\mathbb Z`$. By $`\bar M c^\top=0`$, for every
$`p\in\mathcal P_{\rm rat}`$ the integer exponent
$`\sum_{r=1}^{d_{\ker}} c_r\mu_{p,r}`$ is even; at $`p=-1`$ this certifies
that the rational number
$`\prod_{r=1}^{d_{\ker}}\prod_{i=1}^P(V_i Q^{-d_i})^{c_r w^{(r)}_i}\in\mathbb Q^\times`$
is positive, so it equals the square of
$`\prod_{p\ne-1} p^{(\sum_r c_r\mu_{p,r})/2}`$ in $`\mathbb Q^\times`$.
Reducing that exact rational identity modulo $`N`$ (all primes
$`p\in\mathcal P_{\rm rat}\setminus\lbrace -1\rbrace `$ being $`N`$-units) gives


$$
\prod_{r=1}^{d_{\ker}}\prod_{i=1}^P \beta_i(g)^{c_r w^{(r)}_i}
= R_{\rm rat}^2\qquad\text{in }\mathbb Z/N\mathbb Z.
$$


Substituting the definition of $`u_r(g)`$ into $`y_{\rm mod}^2`$ yields


$$
y_{\rm mod}^2
=\prod_{r=1}^{d_{\ker}}\left(\eta_0(g)^{-u'_r}\prod_{i=1}^P\beta_i(g)^{w^{(r)}_i}\right)^{c_r}
=\eta_0(g)^{-(2v+1)} R_{\rm rat}^2.
$$


Multiplying both sides by $`R_{\rm rat}^{-2}\eta_0(g)^{2v+2}`$ in
$`(\mathbb Z/N\mathbb Z)^\times`$ gives


$$
h_{\rm pub}^2
= y_{\rm mod}^2 R_{\rm rat}^{-2} \eta_0(g)^{2v+2}
= \eta_0(g)^{-(2v+1)+2v+2}
= \eta_0(g) = h_{\eta_0}^2.\ \square
$$


Finding whether the joint binary kernel contains a vector $`c`$ with
$`\sum_r c_r(u'_r\bmod2)=1`$ in $`\mathbb F_2`$ is a single linear check
on a basis of $`\ker_{\mathbb F_2}\binom{C_X\bar E_{\rm unit}^\top}{\bar M}`$:
such a vector exists if and only if at least one basis vector of that
joint kernel has odd half-sum! When it exists and $`N=pq`$ is a product
of distinct odd primes with $`h_{\eta_0}`$ conditionally uniform on the
four square roots of $`\eta_0(g)\bmod N`$ given the public transcript,
$`\gcd(h_{\rm pub}-h_{\eta_0},N)`$ returns $`p`$ or $`q`$ with exact
conditional probability $`1/2`$.

---

## Formal scope

The companion Lean 4 module
[CompactKernelPoolProbes.lean](../formalization/Wimmelbilder/CompactKernelPoolProbes.lean)
formally proves:

- `int_span_odd_sum_iff_exists_gen`: Theorem 2.1(1) (there exists an integer linear
  combination of generators with odd coordinate sum iff at least one
  generator has odd coordinate sum);
- `odd_sum_unit_root_calibration` and `odd_sum_root_fiber_bijection`:
  Theorem 2.1(3) (exact calibration $`h_{\varepsilon_e}^2=\varepsilon_e(g)`$
  and bijectivity of $`h\mapsto C_{\rm pub}h^{-1}`$ between the root
  fibers in any commutative group);
- `even_sum_odd_half_public_root`: Theorem 3.2's modular square-root
  extraction identity $`\bigl(y R_{\rm rat}^{-1} \eta_0^{v+1}\bigr)^2=\eta_0`$
  from $`y^2=\eta_0^{-(2v+1)}R_{\rm rat}^2`$ in any commutative group.

Invertible fractional-ideal arithmetic, HNF bit complexity, and recursive
factorization accounting remain the ordinary mathematical proofs above;
end-to-end execution (including factoring $`19049=43\times443`$ from a
non-principal $`2`$-torsion ideal in $`\mathbb Q(\sqrt{-5})`$) is
verified in [check_compact_kernel_pool_probes.py](../code/check_compact_kernel_pool_probes.py).
