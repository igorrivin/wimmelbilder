# Product-fiber freedom and a public-point quotient for transport

This note gives an exact interpretation and a next algebraic interface for
the $W=0$ [global transport menu](global-transported-prefix-intersection.md).
It reports no numerical outcomes and makes no useful-gain probability
claim. In particular, a nonzero dependency space among transported
features need not produce a new constraint on the original prefix.
The coefficient quotients and acquisition bounds here are ordinary proofs.
The actual finite point correction and reciprocal transport specialization
are now [Lean-checked](public-point-kernel-projection-formalization.md).
The algebra holds for a finite commutative group; the arithmetic cost
statements specialize to odd units modulo $2^n$ and the existing compact
mask membership interface.

## 1. The complete transport menu still has product-fiber freedom

Let $G$ be a finite commutative group, $V=\mathbb F_2^G$, and
$T_af(x)=f(a^{-1}x)$. Define the multiplicative convolution map on
function tensors by

$$
 \mu(f\otimes g)(z)=\sum_{xy=z}f(x)g(y).
$$

Let $\mathcal R$ be the span of **all** differences
$Q+(T_a\otimes T_{a^{-1}})Q$, with arbitrary $Q\in V\otimes V$ and
$a\in G$. Then

$$
                         \ker\mu=\mathcal R.
$$

Indeed every difference has zero convolution. Conversely, for the point
basis $\delta_x$, the difference with scale $x^{-1}$ identifies
$\delta_x\otimes\delta_y$ with $\delta_1\otimes\delta_{xy}$.
Thus a tensor is congruent modulo $\mathcal R$ to
$\sum_z\mu(Q)(z)\delta_1\otimes\delta_z$, proving the reverse inclusion.

Write $G^2=\{x^2:x\in G\}$. The symmetric tensor subspace is generated
by point diagonals and the polars of distinct points. The convolution of
a polar is zero, whereas
$\mu(\delta_x\otimes\delta_x)=\delta_{x^2}$. Consequently

$$
 \frac{V\otimes V}{\mathcal R+\mathrm{Sym}(V)}
                  \simeq \mathbb F_2^{G\setminus G^2}.
$$

This is an equality of coefficient quotients. It does not assert that
the remaining coordinates have unknown *arithmetic* values: the actual
inverse kernel is $\kappa_N(Q)=\mu(Q)(N)$. Rather, the specified linear
menu has not yet acquired those values.

Equivalently, every bilinear form compatible with all transport
differences is

$$
                   B(\delta_x,\delta_y)=b(xy)
$$

for some function $b:G\to\mathbb F_2$. Such a form is automatically
symmetric. The actual root-diagonal values require
$b(s)=[s=N]$ for $s\in G^2$, and impose no condition on the other
coordinates. These formal forms are dual witnesses for a row menu;
they need not be other arithmetic inverse kernels.

If valued rows $R_j$ have values $\gamma_j$, let
$p(Q)=\mu(Q)|_{G\setminus G^2}$ and
$c_N(Q)=[N\in G^2]\mu(Q)(N)$. The complete transport/root/valued-row
menu acquires a target precisely when

$$
                         p(Q)\in\mathrm{span}\{p(R_j)}.
$$

For a certificate $p(Q)=\sum_j\lambda_jp(R_j)$ its value is

$$
 \kappa_N(Q)=c_N(Q)+
                \sum_j\lambda_j\bigl(\gamma_j+c_N(R_j)\bigr).
$$

The full point space and all scales make this an upper envelope of the
finite selected-scale compiler. Failure in this larger coefficient menu
implies failure in the smaller one. Success in the larger menu does not
supply a compact acquisition certificate for the smaller one. Computing
the histograms literally is exponential in the modular width; this is
an interpretation and, in a separately declared small domain, a possible
independent diagnostic, not a new wide evaluator.

Transport can add constraints in general. For four distinct points
$1,a,b,ab$, the two tensors
$\delta_1\otimes\delta_{ab}$ and $\delta_a\otimes\delta_b$ have
the same product histogram and are related by scale $a$. Their sum is
not symmetric when the two unordered point pairs differ, so symmetry
alone does not give that relation. This example demonstrates strict
algebraic enrichment, not a factor-prefix acquisition family or an
advantage over direct point evaluation.

## 2. Certify useful base rows from paired copy overlaps

Let $U_0$ be the actual original atom-function space. For a unit $\beta$
acquire the partial transport domain and its exact coordinate map

$$
 D_\beta=\{f\in U_0:T_\beta f\in U_0\},
 \qquad A_\beta:D_\beta\longrightarrow D_{\beta^{-1}},
 \qquad A_\beta f=T_\beta f.
$$

The existing pair-copy intersection graph acquires these domains and
both representations exactly. Its
[sparse component compiler](sparse-copy-component-acquisition.md) avoids
enumerating the domain or all unions of atoms. For every
$f\in D_\beta$ and $g\in D_{\beta^{-1}}$, it supplies a zero-valued
row entirely in the original tensor space:

$$
 f\otimes g+A_\beta f\otimes A_{\beta^{-1}}g,
                    \qquad\kappa_N(\cdot)=0.
$$

Bases of the two domains generate all rows of this form by bilinearity.
They use at most $\dim D_\beta\dim D_{\beta^{-1}}$ pairs; all coordinate
formation, dependent rows and reductions remain charged. Their values
require no gate Gram entry.

Equivalently, an acquired equality
$T_af=T_bf'$ paired with
$T_{a^{-1}}g=T_{b^{-1}}g'$ proves
$\kappa_N(f,g)=\kappa_N(f',g')$. The relevant ratio is
$\beta=b^{-1}a$. A dependency on only one leg does not give this
base-to-base equality. Nor does a large dimension of the two domains
prove a new local relation: their rows can already be in the old span.

Every displayed row is valid for the actual inverse kernel. Generating
all of them for arbitrary $U_0$ pairs is nevertheless a declared menu
choice. The source/target-only pilot does not automatically contain
transport differences of two source legs or two target legs. A claim
that a paired certificate follows from that narrower menu must retain
its expansion in the actually declared source/target rows; otherwise
the additional base-pair transport is a new enrichment.

This gives a concrete sufficient event. After adjoining a genuinely
readable square and the cheap rows below, a transported base tensor (or
an acquired combination of them) lands in the old valued span through
these paired overlaps. Its complete difference certificate then gives
the original value. More generally, reduce these explicit zero rows in
the old local output quotient and require an actual nonzero local gain.
This is a coefficient test before Gram acquisition; any Gram constants
used by the successful certificate are paid before its value is returned.
It is a sound partial policy, not a claim that pairwise overlaps generate
every joint feature dependency.

## 3. Remove publicly chosen point stars before testing transport gain

Choose a finite point set $P\subseteq G$ by a public rule fixed before
the acquisition outcome, for example all current source atoms containing
one odd point. Optional endpoint points require an equally explicit
fixed rule and budget. No unknown divisor is used to select $P$.

For every $a\in P$ and supplied compact function $g$,

$$
             \kappa_N(\delta_a,g)=g(Na^{-1}).
$$

Thus the entire point-star space
$E_P\otimes U+U\otimes E_P$, where
$E_P=\mathrm{span}\{\delta_a:a\in P\}$, is readable. This includes
the mixed entries, not merely $E_P\otimes E_P$. Enlarge $U$ by $E_P$
when necessary. The point inverses and every feature/term evaluation
are acquired and charged.

There is a direct implementation without constructing the star's dense
matrix. Define $\pi_Pf=f\,\mathbf1_{G\setminus P}$ and
$Q^\circ=(\pi_P\otimes\pi_P)Q$. Its exact scalar correction is

$$
 \kappa_N(Q)+\kappa_N(Q^\circ)
   =\sum_{a\in P}Q(a,Na^{-1})
    +\sum_{b\in P}[Nb^{-1}\notin P]Q(Nb^{-1},b).
$$

The two sums partition the removed inverse-graph points; the second
avoids double counting points having both coordinates in $P$.
For a supplied list of $T$ separable tensor terms, a conservative bound
is $O(|P|\,\mathrm{poly}(n)+T|P|\,\mathrm{poly}(n))$, including the
compact membership arithmetic, point-set lookup and coefficient work.
This is polynomial in the explicitly acquired point and term counts,
not in an unmaterialized tensor expansion.

Apply this projection to **every whole target and known row**, retaining
its correction. In particular a transport difference that had value
zero generally has a nonzero corrected value after projection. Neither
term may be cropped and left with the old zero constant. A readable
space $W$ projects to a readable $\pi_PW$: each of its Gram entries is
the old Gram value plus this point correction. All cross pairs originally
unknown remain unknown.

Algebraically, $\ker\pi_P=E_P$, and the tensor kernel is exactly the
point-star space. The remaining coordinate problem therefore uses
$\pi_PU\otimes\pi_PU$ with corrected valued rows. This is distinct
from the common-singleton augmentation peel: it eliminates all acquired
coordinate lines and their mixed entries from the target test.

In the full function space, the star $\delta_a\otimes V$ at even one
point would already fix every product-fiber value $b(z)$: its point
generators have products $ay$ for all $y\in G$. The finite interface
above evaluates only supplied compact legs and their retained term
representations. It does not acquire an arbitrary convolution histogram
as a new compact leg, or expand all point generators.

For the nonwrapping cofactor-tightened rectangles of the prefix schedule,
a singleton source atom can also be read as the direct integer test
$a\mid N$ with the actual cofactor membership. The fixed-width
nonwrap proof equates this with the modular point-star formula. This
must be part of the declared baseline on every input, rather than added
only after seeing which particular queries were unresolved.

## 4. The next gain test and the remaining averaging law

A meaningful next finite interface has a fixed public point baseline,
an explicitly supplied fully readable $W$ when used, and paired-overlap
transport rows. Preserve three separate measurements: what the point
baseline reads, what $W$ adds, and what the transport rows add after
those baselines. A target already acquired by a singleton row is not a
transport success. A new global row rank that leaves the local target
relations unchanged is not a prefix gain.

On a fixed $N$, the relevant random event is a certified decrease of
the reached local output defect by these actual rows, with every failed
proposal, overlap test, coordinate acquisition, Gram entry and reduction
paid. The prior
[joint-progress theorem](prefix-amalgamation-joint-progress.md) applies
if the actual policy proves a conditional whole-cost-to-gain bound.
Neither positive feature dependency rank, the existence of some
product-histogram relation, nor success on cheap singleton targets proves
that bound. No probability or expected polynomiality is supplied here.

The shortest unresolved arithmetic task is now specific: acquire a
paired overlap or joint dependency whose effective base row survives the
point/readable baseline and meets the current diagonal target quotient.
If a separately declared small full-convolution diagnostic rejects that
target even in the upper envelope of Section 1, with **all declared
point-star and readable-baseline rows included among the valued $R_j$**,
increasing only the
selected transport scales cannot fix that case. One must add a genuinely
new valued family, such as an acquired readable square or additional
scaled-root rows, rather than infer useful progress from more copies.
