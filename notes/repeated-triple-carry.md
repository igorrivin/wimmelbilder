# Repeated scale-three carries and a finite correction algebra

At one fixed dyadic width, repeated scale-three carry extraction is an
actual compact family. Its source gate is one shrinking interval; its
output map is affine. For the canonical four-square-class correction
alphabet, reflection is the only additional operation. This does not
require enumerating carry histories or acquiring a three-dimensional
lattice decomposition. No numerical experiments are used here.

## 1. Operator orientation and the unique carry branch

Use the conventions of [two-sheet carry composition](two-sheet-carry-composition.md):
for odd canonical $0<x<K$, where $K=2^h$,
$$
 R_cx=cx\bmod K,\qquad
 \epsilon_c(x)=\lfloor cx/K\rfloor\bmod2,\qquad
 E_cf=T_c(\epsilon_cf),\quad T_cf(y)=f(R_c^{-1}y).
$$
Thus the repeated operator satisfies
$$
 (E_3^mf)(R_{3^m}x)
       =f(x)\prod_{j=0}^{m-1}\epsilon_3(R_{3^j}x).
$$
This product is an intersection of gates, not the carry cocycle's XOR.
Because $0<3x<3K$, the single scale-three gate is precisely
$$
                  K\le3x<2K.
$$
On that gate, the actual modular step is $F(x)=3x-K$.

Put $H=K/2$ and $a=3^m$. Iterating this affine branch gives
$$
                  F_m(x)=H+a(x-H).
$$
Every intermediate step stays in its carry branch exactly when the final
affine value lies in the canonical range. For general integer inputs the
closed-left version is $-K\le a(2x-K)<K$; the intermediate inequalities
follow by dividing out successive positive powers of three, each at
least one. On odd inputs and $h\ge2$, $H$ is even and $a(x-H)$ is odd,
so equality at either endpoint is impossible. The exact source support is
therefore
$$
 S_m=\{x\text{ odd}:H-H/a<x<H+H/a\}.
$$
Consequently
$$
             \boxed{E_3^m=T_{3^m}M_{S_m}.}
$$
On $S_m$, the modular output agrees with the displayed integer affine
map. Equivalently, for canonical odd output $y$,
$$
 (E_3^mf)(y)=
 \begin{cases}
 f\bigl(H+(y-H)/a\bigr),&a\mid(y-H),\\
 0,&\text{otherwise}.
 \end{cases}
$$
The nonzero output mask is an arithmetic progression, not generally an
ordinary interval. The interval belongs to the source side.

## 2. Exact integer endpoints and binary-encoded depth

Let
$$
                       J=\left\lfloor\frac{H-1}{a}\right\rfloor.
$$
The source is exactly the odd integers in $[H-J,H+J]$. In odd indices
$x=2u+1$, it is the single half-open interval
$$
 \boxed{\quad
 \left[\left\lfloor\frac{H-J}{2}\right\rfloor,
       \left\lfloor\frac{H+J+1}{2}\right\rfloor\right).
 \quad}
$$
Its cardinality is $2\lfloor(J+1)/2\rfloor$. In particular,
$$
 S_m\ne\varnothing\quad\Longleftrightarrow\quad3^m<H.
$$
Necessity uses that an odd input differs from the even center by at least
one. Sufficiency uses the two inputs $H-1,H+1$. The exact nilpotence
index is the least $\nu\ge0$ with $3^\nu\ge H$; for $h\ge2$ this
index is positive. The exceptional modulus $K=2$ has one odd residue,
$x=1$, and $E_3$ is the identity there. At $K=1$ the odd canonical
domain is empty.

For $h\ge2$, because the surviving map is a partial permutation, this cardinality is
also the rank of $E_3^m$ on the full binary function space. An equivalent
closed expression is
$$
              \mathrm{rank}(E_3^m)
                 =2\left\lfloor\frac{K+2\cdot3^m-1}{4\cdot3^m}\right\rfloor.
$$
Use the zero cutoff before evaluating this expression for a huge depth.

There is no need to construct an enormous $3^m$ when $m$ is binary
encoded. If $m\ge h$, return the zero operator immediately. Otherwise
$m<h$, so $a$, the interval endpoints and the affine offset all have
$O(h)$ bits. Reading the supplied depth costs its encoded length; binary
powering and integer division then cost $O(h^2\log(h+1))$ with
schoolbook arithmetic. This is an acquisition bound, not an instruction
to enumerate the interval. The sharper nilpotence threshold can also be
acquired once by bounded multiplication until reaching $H$.

## 3. Four canonical correction scales

For $K\ge8$ consider
$$
                         C=\{1,3,K-3,K-1\}.
$$
These represent the four square classes of odd units. The actual lifts
matter: on canonical odd inputs,
$$
 \epsilon_1=\epsilon_{K-1}=0,\qquad
 \epsilon_{K-3}=\epsilon_3.
$$
For the last identity, $3x/K$ is nonintegral, so
$\lfloor(K-3)x/K\rfloor=x-\lfloor3x/K\rfloor-1$; the two extra terms
sum to an even integer. Also
$\lfloor3(K-x)/K\rfloor=2-\lfloor3x/K\rfloor$, hence the gate is
reflection invariant.

Writing $S=T_{-1}$, reflection sends $x$ to $K-x$. It commutes with
$T_3$ and with the gate, and thus with $E_3$. Therefore
$$
 E_1=E_{K-1}=0,\qquad E_{K-3}=S E_3,\qquad
 S^2=I,\quad S E_3=E_3S.
$$
Every correction-only word in $C$ either contains a zero letter or has
the form $S^eE_3^m$, where $e$ is the parity of the $K-3$ letters and
$m$ is its length. Once $m\ge\nu$ it vanishes. Reflection also commutes
with the surviving affine path:
$F_m(K-x)=K-F_m(x)$.

This gives a compact algebra for explicitly supplied sums and products
of these operators. Represent an element by
$$
                 A(E_3)+S B(E_3),\qquad \deg A,\deg B<\nu,
$$
with binary coefficients. Addition is coefficientwise XOR, while
$$
 (A+SB)(C+SD)=(AC+BD)+S(AD+BC)\pmod{E_3^\nu}.
$$
The representation need not be unique as an actual operator, but every
represented expression is exact. A supplied expression DAG with $L$
nodes can be compiled with $O(L\nu^2)$ binary coefficient work by
schoolbook polynomial multiplication; requested-output coefficient
vectors and provenance incur their own corresponding costs. There is
no expansion into all words. Applied to one seed, the represented
family lies among at most $2\nu$ actual transformed masks. Distinct seed
identities and their acquisition costs are still retained.

For $R$ supplied seeds, the entire correction-only closure is therefore
contained in the span of at most $2hR$ descriptors
$S^eE_3^mf_i$, $0\le m<h$, $e\in\{0,1\}$. When the seeds are raw compact
predicates, Section 4 gives an actual polynomial acquisition procedure
for this containing family. A rank or output-span calculation must still
be paid; the descriptor bound is not a claim of independence or target
readability.

The literal lift $-1\bmod2K$ has carry identically one, so
$E_{-1}=S$ and its powers have period two. Its canonical reduction
$K-1$ has carry zero, as above. Substituting one lift for the other
without its phase would reverse this conclusion.

## 4. Raw-mask fingerprints use the existing Euclidean evaluator

Let the source seed be a raw compact modular-interval predicate in odd
index $u$, optionally restricted to a supplied source interval. Put
$$
 B=H(a-1),\qquad \delta=(a-1-B)/2.
$$
The integer numerator is even. Since $y=ax-B$ and $x=2u+1$, the
output odd index is $w=au+\delta$. Intersect the source interval with
the acquired support interval $U_m$ from Section 2. For nonzero field
point $z$ the exact generating value is
$$
 \boxed{\quad G_{E_3^mf}(z)
       =z^\delta\sum_{u\in U_m}f(u)(z^a)^u.\quad}
$$
Thus the existing [compact-mask evaluator](compact-mask-evaluator-plan.md)
evaluates one clipped original predicate, with a changed point and a
scalar prefactor. Negative $\delta$ is harmless at nonzero $z$. For
$S E_3^m$, reflection sends $w$ to $H-1-w$, giving instead
$z^{H-1-\delta}\sum_{u\in U_m}f(u)(z^{-a})^u$.

At $z=0$, evaluate the output coefficient at index zero directly. For
the unreflected operator this means $y=1$ and the exact divisibility
test $a\mid(1-H)$; for reflection use $y=K-1$. Check the corresponding
source predicate only when its integer preimage exists. The zero-depth
and identically-zero cases are included. No division by the field point
is used at zero.

All non-field parameters have $O(h)$ bits after the depth cutoff, apart
from any separately charged wider source parameters. The existing exact
worst-case jet bound gives $O(h^4D^2+D^3)$ bit work for one evaluation
in a supplied or acquired degree-$D$ field, with field acquisition,
the additional powering and all descriptor/provenance costs charged as
specified by that evaluator. A whole operator polynomial can require up
to $2\nu$ such mask evaluations; it is not one unpriced oracle call.
No new third lattice coordinate is required for this subfamily.

## 5. Expected evaluation survives the affine point map

Suppose the binary field degree is itself a power of two, $D=2^s\ge2$.
The residues of $2^D$ modulo nine alternate between four and seven, so
$$
                         \nu_3(2^D-1)=1.
$$
For $m\ge1$, raising a nonzero field element to $\pm3^m$ consequently
has exactly three preimages on its image, independently of $m$. At
$m=0$ the map is a bijection. For a uniform nonzero original point $z$
and any fixed exceptional set $\mathcal B$,
$$
       \Pr[z^{\pm3^m}\in\mathcal B]
           \le\frac{3|\mathcal B|}{2^D-1}.
$$
If $z$ is uniform on the whole field, handle zero directly and obtain
the analogous bound $3|\mathcal B|/2^D$ for nonzero exceptions. The
[compact-mask expected-evaluation bound](compact-mask-expected-evaluation.md)
therefore survives with a constant-factor exceptional probability, not
a factor $3^m$. Exact jet fallback is still used, without rejecting the
point or changing the supplied feature family.

As before, the descriptor family must be fixed before the fresh point,
or covered by the proved [shared-probe coupling](shared-probe-prefix-coupling.md).
Shared transformed points need no independence for linearity of expected
total work. This does not claim that sampled ranks certify functional
ranks or that a desired target tensor becomes readable.

## 6. Exact boundary of the improvement

For a general positive odd $c=2s+1$, the carry-one gate has $s$ branches,
one for each odd quotient $1,3,\ldots,2s-1$. A fixed branch history is
affine, but their union can grow with the number of histories; the
scale-three argument works because there is exactly one branch.
Restricting to a particular central branch is not a proof about the
whole carry operator.

The four-scale theorem concerns correction operators at one fixed
modulus. Interspersed translations such as $T_3$, changing moduli,
unrelated scales, or newly introduced seeds are not silently absorbed
into the displayed algebra. The two-sheet extraction formula contains
$T_3+E_3$ in general, so it is not automatically a correction-only word.
An actual recursive compiler must establish that its operation trace
has the stated form, or supply further normalization rules.

There is a concrete cross-width lift issue even for canonical root
menus. The carry-friendly lift of the lower scale $K-3$ to modulus
$2K$ is the integer $K-3$, whereas the canonical upper menu contains
$2K-3$. These lifts differ by $K$, and their carries over the lower
modulus are complementary. The same issue occurs for $K-1$ versus
$2K-1$. Therefore the same-width $2hR$ correction algebra cannot be
combined with canonical root menus at every width without retaining
the actual lift or its explicit phase correction.

The result does acquire a previously unresolved extracted-product
subfamily, including finite sums/compositions and exact fingerprints
for raw seeds. It does not assert polynomial completion of arbitrary
root certificates or expected polynomial factorization.

The actual modular gate/path, affine endpoint, sharp odd-support and
reflection statements are checked in `RepeatedTripleCarry`; see
[its formal scope](repeated-triple-carry-formalization.md). The operator
interpretation, finite correction algebra, evaluator composition and
probability calculation above remain ordinary proofs.
