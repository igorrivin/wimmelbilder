# Saturated relations recover independent directions from one seed batch

For a fixed batch of saved square roots, polynomial integer linear
algebra converts an acquired rank-$r$ family of modular relations into
$r$ jointly independent square-root fibers of public 2-power-order
elements. The supplied relations themselves may all have even
coordinates. Their integer saturation supplies the primitive directions;
explicit integer witnesses retain the original modular equalities.

This strengthens the direct parity test in the
[shared-root quotient readout](shared-root-quotient-readout.md).
It uses the [2-primary relation readout](two-primary-relation-readout.md)
after acquiring the lattice. It does not acquire an additional
arithmetic relation, improve a model-admission probability, or make
repeated uses of an already observed private direction independent.
The [Lean companion](unimodular-root-fibers-formalization.md)
checks the literal inverse monomial maps on full Cartesian
square-root fibers and their coordinatewise odd-power transport.
Integer normal-form acquisition, rational-rank arguments, uniform
probabilities and expected-work bounds remain ordinary mathematics.

## 1. Supplied relations and the conditioning convention

Fix $N=pq$ for distinct odd primes. A single source batch supplies
public units $R_1,\ldots,R_s$ and saved roots $x_i$ with $x_i^2=R_i$.
Conditional on the complete preceding history and the current
pre-readout public transcript, the $x_i$ are independent uniform
points in their respective four-element root fibers. Previous
private observations from other batches are part of that history.
The $R_i$ need not be independent or uniform.

Let $A\in\mathbb Z^{m\times s}$ be a public matrix whose rows satisfy

$$
                 \prod_{i=1}^s R_i^{A_{ji}}=1\pmod N
                 \qquad(1\le j\le m).
$$

Each equality is verified by binary modular powering. The full
binary matrix and source descriptions are charged. Different rows
may have been acquired from different fields, components, helper
systems, or public models using this same seed batch. Only their
literal modular relations are used below; the fields need not be
embedded in a common algebra.

All row acquisition, model selection, stopping decisions and matrix
operations at this stage use the public images and independent
public coins. In particular, conditioning on a publicly chosen
matrix of arbitrary rank does not condition on unobserved CRT signs.
An adaptive extension after private readout needs the additional
span guard in Section 5.

Write

$$
 L=\mathrm{row}_{\mathbb Z}(A),\qquad
 S=(\mathrm{span}_{\mathbb Q}L)\cap\mathbb Z^s,
 \qquad r=\mathrm{rank}_{\mathbb Q}A.
$$

The construction is empty when $r=0$. No full relation lattice of
the finite modular group is assumed to have been acquired.

## 2. An acquired saturated basis with actual relation witnesses

Compute Smith normal form with unimodular multipliers:

$$
                    U A V=D,
 \qquad D_{jj}=d_j>0\quad(1\le j\le r),
$$

with all other entries zero. Here $U\in\mathrm{GL}_m(\mathbb Z)$
and $V\in\mathrm{GL}_s(\mathbb Z)$. Let $E=V^{-1}$, and let
$e_j$ be its $j$th row. Then

$$
          S=\bigoplus_{j=1}^r\mathbb Z e_j,
          \qquad d_j e_j=(UA)_{j,*}.
$$

Indeed, multiplication on the right by $V$ carries the rational row
space of $A$ to the first $r$ coordinate directions and carries
$\mathbb Z^s$ bijectively to itself. Its integral intersection is
therefore exactly the first $r$ coordinate lattice. Multiplication
by $V^{-1}$ gives the claimed basis. The displayed equality also
gives the explicit row-combination witness: row $j$ of $U$ expresses
$d_j e_j$ as an integer combination of the original rows.

Consequently the acquired public products

$$
                       \omega_j=\prod_iR_i^{e_{ji}}
$$

satisfy $\omega_j^{d_j}=1$. This conclusion uses only the original
verified relations and their saved integer witnesses. In general
$\omega_j$ itself need not equal one.

The first $r$ rows of $E$ extend to an integer unimodular basis.
Their reductions modulo two are therefore linearly independent.
Equivalently, $S\cap2\mathbb Z^s=2S$, since $S$ is saturated, so
the image of $S/2S$ in $\mathbb F_2^s$ has dimension $r$.

The [Kannan--Bachem integer normal-form algorithms](https://epubs.siam.org/doi/10.1137/0208040)
compute the forms and multiplier matrices in polynomial binary
time with polynomial intermediate and output bit lengths. This
includes the actual multipliers needed here, not merely invariant
factors. Computing $V^{-1}$ is also polynomial: unimodularity makes
its inverse integral, and its entries are signed minors. If entries
of $V$ have at most $B_V$ bits, the elementary determinant bound
gives inverse-entry bit lengths $O(s(B_V+\log(s+1)))$.
The entries of $d_j$, $e_j$ and their row-combination witnesses thus
have polynomial binary length in the supplied matrix description.
No factorization of a determinant or of an invariant factor is used.

## 3. Joint root fibers survive saturation and odd-part removal

For the proof, use all $s$ rows of $E$. The monomial map

$$
       (x_1,\ldots,x_s)\longmapsto
       \left(\prod_i x_i^{E_{1i}},\ldots,
                    \prod_i x_i^{E_{si}}\right)
$$

is a bijection from the original Cartesian product of square-root
fibers onto the Cartesian product of the fibers of
$\prod_iR_i^{E_{ji}}$. Its inverse is the monomial map defined by
$V$. The identities $VE=EV=I_s$ verify both compositions and the
public square identities. Negative exponents use modular inverses
of verified units. Uniformity on a finite Cartesian product is
preserved by this bijection. Hence the first $r$ coordinates

$$
                         y_j=\prod_i x_i^{e_{ji}}
$$

are jointly independent uniform roots of their respective
$\omega_j$.

Remove only powers of two from each positive $d_j$:

$$
            d_j=2^{v_j}m_j,\quad m_j\text{ odd},\qquad
            \kappa_j=\omega_j^{m_j},\quad z_j=y_j^{m_j}.
$$

Then $z_j^2=\kappa_j$ and $\kappa_j^{2^{v_j}}=1$.
On the root fiber of $\omega_j$, the odd-power map is simply

$$
          y_j^{m_j}=y_j\,\omega_j^{(m_j-1)/2}.
$$

Its inverse on the root fiber of $\kappa_j$ multiplies by
$\omega_j^{-(m_j-1)/2}$. It is therefore an actual bijection of
the two four-element fibers. Applying these bijections separately
proves that $z_1,\ldots,z_r$ are jointly independent uniform roots
of $\kappa_1,\ldots,\kappa_r$, conditional on the same complete
public transcript. The parity rows $m_j e_j\bmod2$ are unchanged.

All computations use binary exponents. In particular, a large
numerical value of $d_j$ or $m_j$ does not require that many
multiplications or expansion of an algebraic power product.

## 4. What one acquired block permits

The public $\kappa_j$ have 2-power order. Their exact orders and
balanced-component tests are acquired by the procedure in
[the 2-primary readout](two-primary-relation-readout.md): if the
last nonidentity square in an order chain is a residue $u\ne-1$,
then $\gcd(u-1,N)$ immediately gives a proper factor. At most
$n=\mathrm{bitlength}(N)$ squarings per chain suffice.

Assume no such test has factored $N$. If all $\kappa_j=1$, compare
each independent $z_j$ with the known root $1$. The probability
that all $r$ comparisons fail is exactly $2^{-r}$.

Otherwise select a largest-order $\kappa_{j_*}$ using only the
public data, and then expose $z_{j_*}$. If that public order is
$2^a$ with $a\ge1$, every square root has balanced order
$2^{a+1}$. Thus $\gamma=z_{j_*}$ is an acquired reference above
the order of every remaining $\kappa_j$. The factor-or-binary-log
procedure either factors $N$ or produces a known root of each
remaining $\kappa_j$ using $\gamma$.

Conditioning on the reference root leaves the other $r-1$ roots
jointly independent and uniform. Each resulting comparison fails
with conditional probability $1/2$; an earlier factor-or-log exit
only helps. Therefore the whole block fails with probability at
most $2^{-(r-1)}$ when $r\ge1$. For rank one this bound is merely
one: the call may acquire only a reusable reference. A rank-two
block already gives success probability at least $1/2$.

The work is polynomial in $n$ and the full relation-matrix input.
This is an acquired block readout, not a claim that a rank-two
relation block can be constructed at a useful rate.

## 5. Shared models, adaptive extension and the spent parity span

Public relations from any number of models on one source batch may
be concatenated before saturation. Their useful quantity here is
the rational rank of the resulting seed-exponent rows, not the
number of fields or relation presentations. For example, $A=2I_s$
has no nonzero direct parity row but has saturation $\mathbb Z^s$;
the explicit witnesses recover all $s$ root directions. Conversely,
copying or taking integer combinations of acquired rows does not
increase their rational rank.

If $L_0\subseteq L_1$, their saturations satisfy $S_0\subseteq S_1$,
and their binary images are nested. The smaller image has dimension
$\mathrm{rank}L_0$ and the larger one has dimension
$\mathrm{rank}L_1$. This gives an exact way to recognize new
directions when more public relations are acquired. A normal-form
basis change itself does not create new private randomness.

For adaptive use, record the binary span $T$ of every seed-exponent
form whose private monomial has already been revealed or used.
Recording its full value is sufficient even if the implementation
only revealed a gcd outcome. Conditional on fixed public images,
write each saved seed as a fixed reference root times its two CRT
signs. Conditioning on the recorded monomial values fixes affine
linear constraints on these signs. The remaining signs are uniform
on the corresponding affine solution set. Any new collection of
parity rows independent modulo $T$ still gives jointly independent
uniform four-root fibers conditional on this history.

Choices depending on the public images, independent public coins
and the previously recorded values are allowed. A private test of
an unrecorded form, or a timing/selection rule depending on such a
form, is not covered. In particular, after observing a reference
root or a failed comparison, re-running saturation and calling all
$r$ basis rows fresh would be invalid. Either use only a newly
independent quotient of the parity span or acquire a fresh seed
batch. The number of independent directions ever exposed from
this batch cannot exceed $s$.

For original seed roots shared through an exponent-incidence matrix
$B$, the same argument must be made after mapping rows to those
original seed coordinates. Saturating abstract model-row labels
and pretending that shared roots are independent is not valid; this
is the distinction tracked by the
[shared-root quotient readout](shared-root-quotient-readout.md).

## 6. Rational seed-visible surplus for shared atom rows

Use the actual shared-atom interface of
[the quotient-row note](shared-root-quotient-readout.md).
Let $\sigma_1,\ldots,\sigma_s$ be the original public seed squares,
and let $B\in\mathbb Z^{s\times m}$ be the saved seed-incidence
matrix, so abstract row $i$ has image
$R_i=\prod_v\sigma_v^{B_{vi}}$.
Let $C\in\mathbb Z^{a\times m}$ contain the actual atom exponents,
let $\mathcal A:\mathbb Z^a\to E^\times$ be their acquired
multiplicative map, and let $V$ be the exact outside-support
valuation matrix. Put

$$
 \mathcal K_S=\ker_{\mathbb Z}(VC),\qquad
 \mathcal L=\{e\in\mathbb Z^m:\mathcal A(Ce)=1\},\qquad
 H_S=\mathcal A(C\mathcal K_S).
$$

Here $\mathcal L\subseteq\mathcal K_S$: an actual identity has
zero outside-support valuations. Assume the acquired arithmetic
description supplies the free-rank bound

$$
                       \mathrm{rank}_{\mathbb Z}H_S\le t_0,
                       \qquad t_0=r_*+J.
$$

Choose an integer basis matrix $Q$ for $\mathcal K_S$, with basis
vectors as columns, and compute

$$
                        \eta_{\mathbb Q}
                              =\mathrm{rank}_{\mathbb Q}(BQ).
$$

The exact sequence

$$
          0\longrightarrow\mathcal L
          \longrightarrow\mathcal K_S
          \longrightarrow H_S\longrightarrow0
$$

remains exact after tensoring with $\mathbb Q$. Therefore

$$
 \dim_{\mathbb Q}(\mathcal K_{S,\mathbb Q}/\mathcal L_{\mathbb Q})
       =\mathrm{rank}_{\mathbb Z}H_S\le t_0.
$$

The linear map $B$ induces a surjection from this quotient onto
$B\mathcal K_{S,\mathbb Q}/B\mathcal L_{\mathbb Q}$. Taking
dimensions proves the actual rational seed-image bound

$$
             r_{\rm seed}:=\mathrm{rank}_{\mathbb Q}(B\mathcal L)
                      \ge\eta_{\mathbb Q}-(r_*+J).
$$

There is no torsion $+1$ in this inequality. Torsion contributes
to the earlier quotient $H_S/H_S^2$, but vanishes after tensoring
with $\mathbb Q$. This change does not assert that the direct
binary images of the acquired relations have the displayed rank.
Saturation and their actual annihilator witnesses are essential.

To implement the conclusion, acquire an integer generating matrix
$R_{\mathcal L}$ for the full actual relation kernel, as in the
shared-atom kernel construction. Every column of
$B R_{\mathcal L}$ is a literal relation among the original
$\sigma_v$. Apply Sections 2--4 to the row matrix

$$
                         A=(B R_{\mathcal L})^{\mathsf T}.
$$

Thus the lattice being saturated is the **actual seed image**
$B\mathcal L\subseteq\mathbb Z^s$. Saturating only the abstract
row lattice $\mathcal L\subseteq\mathbb Z^m$ would not measure
the private randomness of shared seeds. Computing $Q$, the actual
relation generators, the matrix products, rational ranks and the
Smith witnesses all has the charged polynomial cost from the
explicit shared-atom descriptions. This does not assume that
arbitrary unfinished rows are already units or that their unknown
relations are supplied for free.

In particular, $\eta_{\mathbb Q}\ge r_*+J+2$ supplies
$r_{\rm seed}\ge2$ and success probability at least $1/2$ from
this one batch. More generally Section 4 gives failure at most
$2^{-(r_{\rm seed}-1)}$ for $r_{\rm seed}\ge1$. The actual
computed seed-image rank can succeed before this sufficient bound.
Acquiring a larger rational surplus remains an arithmetic task.

For a row-oriented acquired abstract relation matrix $A_0$, the
same instruction is to apply Smith normal form to
$A_0B^{\mathsf T}$. For example, a model row equal to the square
of an original public seed can give $B=[2]$ and an acquired abstract
relation lattice $\mathbb Z$. Its actual seed relation is $[2]$;
saturation recovers the original seed direction even though the
projected direct parity is zero. This application assumes literal
monomial images in the original seeds. Additional known square
corrections in a row image require their own right-hand-side
interface and are not silently discarded.

## 7. Two supplied-group surplus directions suffice in one batch

Suppose a model supplies $s$ seed units $U_i$ and helpers
$V_1,\ldots,V_h$ in an explicitly presented number field, with
specialization $U_i\mapsto R_i$ and $V_j\mapsto1$. Assume the
helper classes modulo torsion are independent. Let

$$
                 G=\langle U_1,\ldots,U_s,V_1,\ldots,V_h\rangle,
                 \qquad g=\mathrm{rank}_{\mathbb Z}G.
$$

Acquire its full exact relation lattice

$$
 \mathcal R=\left\{(a,b)\in\mathbb Z^{s+h}:
                         \prod_iU_i^{a_i}\prod_jV_j^{b_j}=1\right\}.
$$

The projection $\mathcal R\to\mathbb Z^s$, $(a,b)\mapsto a$,
is injective: a relation with $a=0$ would be a relation among the
independent helper classes and hence have $b=0$. Also
$\mathrm{rank}\mathcal R=s+h-g$, since finite torsion does not
change the rank of the image of $\mathbb Z^{s+h}$. Consequently
the acquired seed-relation image has exact rational rank

$$
                           r=s+h-g.
$$

All its rows specialize to actual modular relations. Apply the
saturation construction to those seed rows. In particular

$$
                              g\le s+h-2
$$

gives success probability at least $1/2$ from one source batch,
with polynomial readout work. The one-surplus condition
$g\le s+h-1$ still yields only rank at least one and may need the
reusable-reference procedure across further admitted batches.

The helper independence is an acquired test, not a count of how
many helper expressions were written down. For an arbitrary list
of $m$ image-one helpers, compute their actual free rank $h$ and
retain $h$ original helpers whose classes span the same rational
space, using the exact-relation and rational elimination procedure
in [the several-helper note](several-kernel-unit-readout.md).
This keeps the full supplied-group free rank $g$ unchanged.
Equivalently, without deleting helpers, the kernel of projection
of the full relation lattice has rank $m-h$, so its seed-image
rank is still $(s+m-g)-(m-h)=s+h-g$.

The field unit rank can certify an upper bound for $g$, but an
actual generated-rank computation is also allowed. For example,
in degree $D=2s+2$ with $r_{\mathbb R}$ real embeddings, the
ambient unit rank is $s+r_{\mathbb R}/2$. The sufficient
two-surplus signature condition is then
$r_{\mathbb R}\le2h-4$, compared with $2h-2$ for one surplus.
No useful model or frequency of either condition is asserted.

## 8. A conditional mean-rank target for complete batches

Suppose $s\ge2$. A complete trial acquires a public relation matrix
on a fresh seed batch, computes its actual seed-image rank
$R\in\{0,\ldots,s\}$, and performs the preceding readout. It may
also return a verified proper factor directly. All row acquisition,
failed models, stopping decisions and readout work belong to this
complete trial. A trial that returns neither relations nor a factor
has rank zero. For this section, assign the score $R=s$ to an early
proper-factor exit. This augmented rank score is not a claim about
an uncomputed matrix rank.

At every reached history, suppose the conditional expected total
trial work is at most $\mu$ and the conditional mean score satisfies

$$
                        \mathbb E[R\mid\text{history}]
                                      \ge1+\delta>1.
$$

These bounds are uniform over surviving histories. Each fresh batch
has the full conditional private-root law above. The pointwise
inequality

$$
                  R\le1+(s-1)\mathbf1_{\{R\ge2\}}
$$

gives

$$
 \Pr(R\ge2\mid\text{history})\ge\frac{\delta}{s-1}.
$$

For an actual rank-at-least-two outcome, the readout succeeds with
conditional probability at least $1/2$. An early factor has already
succeeded. Thus a complete trial succeeds with probability at least
$\rho=\delta/[2(s-1)]$, conditional on every surviving history.
The expected number of complete trials is at most $1/\rho$.
Summing their conditional expected costs proves the fixed-input bound

$$
                   \mathbb E[\text{total work}]
                              \le\frac{2(s-1)\mu}{\delta}.
$$

No independence between trial cost and rank, between cost and success,
or among the public models inside a batch is used. The proof conditions
on the history before each complete trial and uses the tower property.
Fresh seeds are required for the repeated-batch statement; reusing a
failed batch instead invokes the spent-parity-span rule of Section 5.

There is also a weaker source premise that uses the reusable
2-power state across batches. Suppose instead only that

$$
                \mathbb E[R\mid\text{history}]\ge\eta>0.
$$

Because $R\le s\mathbf1_{\{R\ge1\}}$, a complete proposal
has positive rank or an early factor with conditional probability
at least $\eta/s$. On a positive-rank outcome, choose one
acquired saturation direction using the public transcript and the
stored state, and make one call to the
[2-primary relation readout](two-primary-relation-readout.md).
Its private product is fresh conditional on all that data. The
readout needs at most $n+2$ admitted calls in expectation, including
its order upgrades and comparisons. Early factors shorten it.

The same uniform conditional work bound $\mu$ now charges every
complete proposal, including rank-zero failures and any performed
readout. Until the next positive-rank or factor outcome, the
conditional expected proposal work is at most $s\mu/\eta$.
Applying this bound at each surviving readout state and summing
over its expected number of calls gives

$$
                  \mathbb E[\text{total work}]
                        \le(n+2)\frac{s\mu}{\eta}.
$$

Again no independence between work, rank and success is assumed.
The rank-surplus premise $\mathbb E R>1$ is a sharper one-batch
option, not necessary for this stateful route. With $s$ and $\mu$
polynomial in $n$, a uniform conditional lower bound
$\eta\ge n^{-g(n)}$ suffices for expected work
$n^{g(n)+O(1)}$. Neither such a mean-rank bound nor its prevalence
is proved by the lattice construction.

For a fixed finite public row menu, expose its rows in any public
adaptive order and let $R_j$ be the rational rank after $j$ rows.
One new row changes the rank by zero or one, so

$$
             \mathbb E[R_q]
                 =\sum_{j=1}^q\Pr(R_j>R_{j-1})
                 \qquad(R_0=0).
$$

The identity also holds for a bounded stopped menu padded with zero
increments. It turns a mean-rank target into a question about actual
acquired rank increases. It does not prove any of their probabilities;
in particular, prime or distinct model labels do not by themselves
imply independent seed-exponent directions.

## 9. Remaining arithmetic cost

All basis, witness, modular powering, order-chain and binary-log
operations above are polynomial in their explicit binary inputs.
The normal form does not supply relation rows that have not been
acquired, and it does not give a growth rate for the rational rank
of the union of models. A polynomial expected factorer from this
block operation still needs a charged source that reaches a useful
relation block or a proper factor with a uniform conditional rate.
The same applies to an $n^{O(\log^* n)}$ target: this lemma removes
readout loss from shared parity, but supplies no recursive arithmetic
reduction or admission estimate.
