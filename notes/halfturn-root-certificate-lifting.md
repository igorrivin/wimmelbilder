# Lifting a lower root certificate through the half-turn quotient

This is an ordinary, proposed algebraic extension of the shared feature
menu. It changes no frozen producer or numerical declaration. It explains
what a lower-width **coefficient certificate** can remove from an upper
tensor, and retains every resulting lower-width obligation. A lower
scalar answer alone does not provide this lift.

## 1. The quotient and the working feature space

Fix $k\ge3$, $M=2^k$, $H=M/2$, and odd $N$. Let $V_M$ be the binary
functions on the odd residues modulo $M$. Write
$$
 Jf(x)=f(x+H),\qquad q=1+J,
 \qquad \bar q f(r)=f(r)+f(r+H)\quad(0\le r<H,\ r\text{ odd}).
$$
The principal unit $1+H$ acts by this half-turn. Let $\iota$ pull a
function on the odd residues modulo $H$ back to modulus $M$. Then
$q=\iota\bar q$, and on the full function space
$$
 q^2=0,\qquad \ker q=\mathrm{im}\,q
       =L=\{f:Jf=f\}=\mathrm{im}\,\iota.
$$
The equality follows independently on each two-point half-turn orbit.

For an acquired finite working space $E\subseteq V_M$, adjoin $q$ of
every supplied generator, so that $q(E)\subseteq E$. This doubles the
number of supplied generators at most. Put
$$
             L_E=E\cap L=\ker(q|_E),\qquad W=\bar q(E).
$$
It is essential that $L_E$ means the **whole** restricted kernel.
It can be larger than $q(E)$, even when $E$ is $q$-invariant: a space
spanned by a nonzero half-turn-invariant mask has $q(E)=0$. Thus
$$
                          E/L_E\simeq W
$$
is the quotient used below; no equality of the restricted kernel and
image is assumed.

Fix the scale catalogue before comparing menus. Include every operand
of the requested tensors and every scale companion needed by the
specified root generators, together with their $q$-images, in $E$.
This is a finite supplied list. It does not require closing $E$ under
arbitrarily many products of scales. For example, for seed functions
$f_1,\ldots,f_R$ and a finite catalogue $C$, including $f_i,T_cf_i$
and their $q$-images uses at most $2R(1+|C|)$ generators. Here
$T_cf(x)=f(c^{-1}x)$, and $qT_c=T_cq$; on the lower group the scale is
reduced modulo $H$.

## 2. What norm addition cannot change

Every nontrivial principal-subgroup norm from
[the compact norm construction](principal-subgroup-mask-norms.md) lies
in $L$. For the same scale catalogue, the top root generators are
$$
 D_c(f)=f\otimes T_cf,\qquad
 P_c(f,g)=f\otimes T_cg+g\otimes T_cf.
$$
Their projections are exactly the corresponding generators on the
lower functions $\bar qf,\bar qg$. If a seed is augmented by a norm
$n\in L$, its projected image is unchanged. Mixed polar generators
with $n$ project to zero. The balance and double-norm zero rows also
project to zero.

Consequently adding norm features and those rows alone cannot enlarge
the projected coefficient span beyond the root menu on the original
$\bar q$-images, **with the same scales**. This does not prohibit useful
new rows in the kernel layers. Nor does it cover a policy which acquires
additional scales from the new descriptors; that is a separate change
to the catalogue.

Constants are consistent with this statement. The top diagonal value is
$$
 r_{M,c,N}(f)=\sum_{a^2=c^{-1}N\bmod M}f(a)\pmod2,
 \qquad K_M(N;D_c(f))=r_{M,c,N}(f),
$$
and a polar generator has value zero. Top roots occur in pairs
$a,a+H$. Hence $r_{M,c,N}(n)=0$ for $n\in L$, so adding such an $n$
to a diagonal seed does not change its top root constant either.

## 3. Lift the generators and their coefficients, then compute top constants

Suppose a target tensor $Q\in E\otimes E$ has a retained exact
coefficient certificate
$$
 (\bar q\otimes\bar q)Q
   =\sum_t\lambda_t\,\bar G_t,
 \qquad \lambda_t\in\mathbb F_2,
$$
where each $\bar G_t$ is a lower diagonal or polar root generator
whose seeds have retained preimages and whose scale companions are in
the specified working list. The equality is an equality of function
tensors, not merely an equality of their kernel contractions.

Lift each seed through its retained preimage and use the same scale to
form the top generator $G_t$. The commutation with $q$ gives
$(\bar q\otimes\bar q)G_t=\bar G_t$. Therefore
$$
 R=Q+\sum_t\lambda_tG_t
              \in\ker(\bar q\otimes\bar q),
 \qquad
 K_M(N;Q)=c_{\rm top}+K_M(N;R),
$$
where $c_{\rm top}$ is the sum of the **actual top** diagonal root
constants, with the supplied certificate coefficients. All polar
constants are zero.

The lower constants must not be copied into $c_{\rm top}$. For a
single lifted seed, the lower root sum combines two numerator phases:
$$
 r_{H,c,N}(\bar qf)
       =r_{M,c,N}(f)+r_{M,c,N+H}(f).
$$
Indeed a lower root has two top lifts, with the same top square; they
belong to exactly one of these two odd target classes. Multiplication
by an odd inverse leaves the half-turn difference $H$ unchanged.
This is why a known scalar $K_H(N;\bar qf,\bar qg)$ alone does not
determine the corresponding top query. The generator-level coefficient
witness supplies the lift; top roots supply its constants.

If the projected target is only partly reduced by the lower root menu,
retain its remaining quotient tensor as an unresolved top obligation.
Only a complete coefficient certificate licenses the kernel reduction
in the displayed formula.

## 4. Every remaining term is mixed with the full kernel

Choose an acquired basis of $E$ of the form
$$
                p_1,\ldots,p_r,\ell_1,\ldots,\ell_h,
$$
where the $\ell_j$ span $L_E$ and the $\bar qp_i$ form a basis of
$W$. Over a field,
$$
 \ker(\bar q\otimes\bar q)=L_E\otimes E+E\otimes L_E.
$$
Here is a direct certificate: express $R$ in this basis. The independent
tensors $\bar qp_i\otimes\bar qp_j$ force every $p_i\otimes p_j$
coefficient to be zero. All remaining entries have a kernel factor.
Write $\bar\ell_j$ for the unique function with
$\ell_j=\iota\bar\ell_j$. Grouping the top inverse sum by residues
modulo $H$ gives
$$
 \begin{aligned}
 K_M(N;p_i,\ell_j)&=K_H(N;\bar qp_i,\bar\ell_j),\\
 K_M(N;\ell_i,p_j)&=K_H(N;\bar\ell_i,\bar qp_j),\\
 K_M(N;\ell_i,\ell_j)&=0.
 \end{aligned}
$$
The last sum counts each lower pair twice. Thus, if the mixed
coefficients of $R$ are $A_{ij}$ and $B_{ij}$, its remaining exact task
is the lower tensor
$$
 Q_{\rm lower}=\sum_{i,j}A_{ij}\bar qp_i\otimes\bar\ell_j
                 +\sum_{i,j}B_{ij}\bar\ell_i\otimes\bar qp_j,
 \qquad
 K_M(N;Q)=c_{\rm top}+K_H(N;Q_{\rm lower}).
$$
Retain every output coefficient vector and its own constant. Equal
current answers do not identify distinct requested outputs. A shared
certificate may carry many output coordinates through the same basis
and mixed-term rewrite.

## 5. A shared lower family and a conditional dimension decrease

Let $d=\dim E$, $r=\mathrm{rank}(q|_E)$ and $h=d-r=\dim L_E$.
The restriction map from $L_E$ to the canonical physical half is
injective. Thus the single shared lower space
$$
                         E_{\rm lower}=\mathrm{res}(L_E)
$$
has dimension exactly $d-r$. Since $q(E)\subseteq L_E$, every
$\bar qp_i$ also belongs to this same lower space. There is no need
to create an independent feature family for each mixed summand.

The inverse kernel is symmetric in its two operands. Consequently the
two mixed sums combine using $A_{ij}+B_{ji}$, leaving at most
$r(d-r)$ bilinear incidences, with shared output vectors. Terms with
both operands in $L_E$ have already vanished. If $r=0$, every top
kernel contraction on $E\otimes E$ is zero. If $r>0$ and the projected
target has the required liftable certificate, its remaining work uses
a strictly smaller shared dimension $d-r$.

This is actual algebraic progress conditional on acquiring the
certificate within the specified space. It is not yet a total-cost
bound: $E_{\rm lower}$ need not be invariant under the **next** half-turn
merely because $E$ was invariant under the current one, and acquiring
those next images still costs work. The refinement below shows that
closing under those images alone cannot increase the dimension after
the next descent. Additional root seeds or scale companions can do so.

If a supplied multilevel family already has each required invariance
and certificate without enlargement, the decreases do telescope.
Writing $d_{t+1}=d_t-r_t$ for the positive-rank steps gives
$$
 \sum_t r_t=d_0-d_T,\qquad
 \sum_t r_t d_{t+1}
       \le {d_0\choose2}-{d_T\choose2}.
$$
The second inequality follows from
$r_t(d_t-r_t)\le {d_t\choose2}-{d_t-r_t\choose2}$ for integers
$r_t\ge1$. It bounds these newly formed mixed incidences, not repeated
row reductions, certificate acquisition or evaluation costs. The same
output coordinates persist throughout.

There is also a useful bound when dimensions increase. Before a completed
descent, let $d_t$ be the retained dimension and let $a_t$ count the
actual newly independent directions adjoined at that stage. After their
acquisition and the required invariance closure, the working dimension
is $D_t=d_t+a_t$. If the projected target certificate permits descent
with $q$-rank $r_t$, then
$$
 d_{t+1}=d_t+a_t-r_t,\qquad
 \text{new mixed incidences}\le r_t d_{t+1}.
$$
The exact square identity is
$$
 2r_t d_{t+1}+r_t^2+d_{t+1}^2
       =d_t^2+2d_ta_t+a_t^2.
$$
Let $S=d_0+\sum_{t<T}a_t$ be the total independent-dimension acquisition
count. Since $d_t\le d_0+\sum_{j<t}a_j$, the expansion credits satisfy
$$
 \sum_{t<T}(2d_ta_t+a_t^2)\le S^2-d_0^2.
$$
Summing the square identity therefore gives the concrete bound
$$
 \boxed{2\sum_{t<T}r_t d_{t+1}+\sum_{t<T}r_t^2+d_T^2\le S^2.}
$$
In particular, newly formed mixed incidences total at most $S^2/2$,
even with enlargements. This counts actual additions at every stage:
a direction discarded by a previous descent and later acquired again
is paid again. It is not the final rank or the number of distinct
symbolic descriptors over the whole run. Dependent proposals, failed
certificate attempts, repeated reductions and their full costs remain
in a separate ledger. A step without the projected certificate cannot
claim the rank drop merely because its $q$-map has rank $r_t$.

Thus a supplied first-moment bound on successful total acquisition can
be useful through a cap. If $\mathbb E[S\mid G]\le P$ with $P>0$,
then imposing $S\le\lceil2P\rceil$ retains at least half of the
successful mass and bounds these incidences quadratically on that
event. This does not replace $\mathbb E[S^2]$ by
$(\mathbb E[S])^2$. An executable retry bound still needs the separately
charged acquisition/certificate work and an all-outcome work guard, as
in the successful-profile cap argument. The acquisition-mass inequality
does not prove that the arithmetic construction supplies a small $P$.

There is a stronger unconditional rank comparison for the closure step
itself. Start a stage with an arbitrary space $E$ of dimension $d$,
before imposing invariance under that stage's $q$. Set
$$
 r=\dim(qE),\quad i=\dim(E\cap qE),\quad E^+=E+qE.
$$
Since $q^2=0$, this closure is already $q$-invariant and
$q(E^+)=qE$. It adds exactly $a=r-i$ independent directions, so
$$
 \dim E^+=d+r-i,\qquad
 \dim\ker(q|_{E^+})=d-i=d+a-r\le d.
$$
Restriction of this kernel to the lower half remains injective.
Thus closure may temporarily enlarge the working dimension, but it
cannot enlarge the next retained dimension after a licensed descent.
No transversality or equality of the restricted image and kernel is
needed.

If the only additions are these next-half-turn images, and the required
root certificates are available without other seeds or scale
companions, each retained dimension is at most its initial value $d_0$.
The working dimensions are at most $2d_0$. Over at most $k$ width
descents, total closure acquisition is at most $k d_0$, so
$$
 S\le(k+1)d_0,\qquad
 \sum_t r_t d_{t+1}\le k d_0^2.
$$
The latter direct bound is sharper than inserting this $S$ into the
general square-potential estimate. A step can preserve dimension, but
its modulus width decreases. A zero $q$-rank makes all its top
contractions zero and needs no further descent.

This removes closure alone as a source of growing retained rank. It
does not produce the projected root certificates, prove compact closure
under other scale actions, or bound their acquisition and verification
work. Those are separate obligations even when these dimensions stay
small.

## 6. Compact presentation and the acquisition obligations

For the supplied raw modular-interval predicates, each $\bar qf$ is
acquired by the $h=k-1$ case of the compact norm compiler. This takes
polynomial endpoint work without enumerating the odd domain. Linear
combinations retain their coefficients and parent references.

Once exact functional coordinates of the working space and its
$q$-images have been acquired, quotient/kernel bases, preimages, the
root-row coefficient certificate and the mixed-tensor rewrite use
finite binary linear algebra. Their cost is polynomial in the acquired
dimension, the explicitly supplied generator count and the number of
output coordinates. Dense tensor arrays, all root rows, reductions and
provenance are still charged; a final small rank does not pay for their
acquisition. A sampled-coordinate implementation needs its separately
justified faithful shared-probe event. It cannot assume that an
exponentially long functional truth table has already been supplied.

The lower $\bar\ell_j$ need additional representation care. Its
preimage coefficients express it as an XOR of restrictions of supplied
top masks to the canonical physical half. A top predicate with modulus
$P=M/2$ becomes, on the lower odd-index domain $[0,P/2)$, the same
predicate with its source domain restricted. Its predicate modulus
need not divide the new odd-index domain. Such a restriction is not
automatically a raw feature accepted by the current lower-width API.

One honest presentation retains a bounded-source modular predicate for
each restricted summand, plus its linear-combination witness. The
general compact mask evaluator can evaluate a supplied bounded source
interval. That alone does not prove closure of this language under
every subsequent lower scale pullback, product or source-row compiler.
Those operations need their own compact construction and charges, or
an explicit larger representation. In particular, replacing the full
$L_E$ by only individually compiled norm masks would lose valid mixed
terms.

With no additional feature acquisition, repeated kernel restriction
need not duplicate symbolic expressions exponentially. Each new basis
function retains a coefficient vector in the original supplied feature
list, together with the current canonical-half restriction. Composition
is ordinary binary matrix multiplication on those vectors; nested
canonical restrictions compose to one restriction. Its matrix work,
retained coefficient bits and bounded-source field evaluations remain
paid. This representation observation does not supply the missing
lower scale-action closure or root certificates.

## 7. Relation to complementary fusion and the remaining progress target

The mixed contraction formulas are the same fiber-parity mechanism
used by complementary numerator-lift fusion. The new organization is
to lift an acquired **space of lower root generators**, with exact
preimage coefficients, before descending the entire residual. This can
use cancellations across many tensor summands rather than only matching
one pair of phase rectangles.

It is a proposed certificate-driven extension, not an additional result
of the current numerical prototype. A lower menu certificate must first
be acquired. The number and encoding length of all mixed residual terms
and their later descendants remain in the total-work ledger. Neither a
strict modulus drop nor readability of the projected quotient proves
readability or polynomial expected cost for the whole requested family.

The finite one-leg transfer has the checked scope stated in
[ScaleSumTransfer](scale-sum-transfer-formalization.md), and existing
complementary-lift modules establish their own finite identities.
[KernelDimensionDescent](kernel-dimension-descent-formalization.md)
checks the finite natural-number mass and square telescopes,
acquisition-credit and separate-cost bounds, and the numerical
closure-only consequences under their supplied transition inequalities.
Its target and registered umbrella passed; it does not formalize the
kernel/image dimension identifications or acquire a coefficient
certificate. The quotient-space lifting and compact representation
arguments here remain ordinary proofs. No numerical call accompanies
this note.
