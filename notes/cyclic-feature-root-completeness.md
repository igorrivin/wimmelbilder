# Complete root readout on an invariant cyclic feature space

Four square-class scales determine every tensor query inside an invariant
cyclic binary feature space. The space need not contain every mask on the
unit group. However, requiring complete invariant closure can itself be
expensive: the orbit of every odd-cardinality mask spans the whole regular
function space. These two statements give a precise sufficient condition
and a warning against acquiring unnecessary closure.

This is ordinary mathematics only. No implementation, numerical control
or expected-time claim is made here. The acquired finite-menu framework is
[shared-width-mask-tensor-readout.md](shared-width-mask-tensor-readout.md);
the full-space orbit criterion and the actual-history progress target are
in [shared-mask-progress-criterion.md](shared-mask-progress-criterion.md).

## 1. Action and exact hypotheses

Let $U=(\mathbb Z/2^k\mathbb Z)^\times$. On binary functions on $U$ use
the action

$$
                 (T_g f)(a)=f(g^{-1}a).
$$

Then $T_gT_h=T_{gh}$. Let $W$ be a finite-dimensional binary subspace
invariant under this action. Suppose it is cyclic: for some $v\in W$,

$$
                    W=\langle T_a v:a\in U\rangle_{\mathbb F_2}.
$$

Let $\mathcal C$ contain the identity, generate $U$, and represent every
class in $U/U^2$. For $k\ge3$ one may take
$\mathcal C=\{1,3,5,7\}$. The distinct reductions $\{1,3\}$ work for
$k=2$, and $\{1\}$ works for $k=1$. The dyadic group proof was given
in the progress note: $5$ generates $1+4\mathbb Z$, $3$ supplies the
other coset, and the four residues modulo eight are the square classes.

Consider the coefficient-row space

$$
 \mathcal R=\left\langle f\otimes T_c f:
                 f\in W,\ c\in\mathcal C\right\rangle
       \subseteq W\otimes W.
$$

The theorem is

$$
                            \boxed{\mathcal R=W\otimes W.}
$$

The proof below uses only an abelian group action, cyclicity and the stated
properties of $\mathcal C$. It does not require a nondegenerate invariant
bilinear form or a semisimple representation.

## 2. An annihilating bilinear form must vanish

Let $B:W\times W\to\mathbb F_2$ be a bilinear form annihilating all
the displayed tensors. Thus

$$
                         B(x,T_c x)=0
                 \quad\text{for all }x\in W, c\in\mathcal C.
$$

The identity scale implies $B(x,x)=0$. Polarization therefore gives
$B(x,y)=B(y,x)$ in characteristic two. Polarizing the equation for a
general $c$ then gives

$$
 B(x,T_c y)=B(y,T_c x)=B(T_c x,y).
$$

Every supplied $T_c$ is consequently self-adjoint for $B$. Products of
commuting self-adjoint operators are self-adjoint, and inverses of
invertible self-adjoint operators are self-adjoint as well. For the latter,
substitute $T^{-1}x,T^{-1}y$ into the defining identity; nondegeneracy is
not needed. Since the supplied scales generate $U$, every $T_g$ is
self-adjoint for $B$.

For arbitrary $g\in U$, choose $c\in\mathcal C$ and $h\in U$ with
$g=ch^2$. Invariance of $W$ permits applying the original identity to
$T_hx$. Commutativity and self-adjointness give

$$
 0=B(T_hx,T_cT_hx)
  =B(x,T_hT_cT_hx)
  =B(x,T_gx).
$$

Now use the cyclic generator. For every $a,b\in U$,

$$
 B(T_a v,T_b v)=B(v,T_{ab}v)=0.
$$

Bilinearity and cyclicity force $B=0$ on $W\times W$. Every linear
functional on $W\otimes W$ is a bilinear form of this kind. A proper
subspace of a finite-dimensional space has a nonzero annihilating linear
functional, so the vanishing annihilator proves the theorem.

The use of $T_c f(a)=f(c^{-1}a)$ fixes the inverse orientation throughout.
In particular the tensor row is exactly the kernel row
$f(a)f(c^{-1}b)$, not the row for a different unrecorded scale.

## 3. Consequence for acquired readouts

Fix an odd numerator $N$ modulo $M=2^k$. The actual inverse-kernel
functional satisfies

$$
 K_M(N;f,T_c f)
       =\sum_{a^2=c^{-1}N}f(a)\pmod2.
$$

For a supplied basis $w_1,\ldots,w_d$ of $W$, it is enough to acquire
the diagonal rows

$$
 w_i\otimes T_cw_i
$$

and their polar rows

$$
 w_i\otimes T_cw_j+w_j\otimes T_cw_i\quad(i<j).
$$

There are at most $|\mathcal C|d(d+1)/2$ such rows. Their constants are
the corresponding root-membership sums and zero, respectively. The
theorem says their rank in the $d^2$ tensor coordinates is exactly $d^2$.
Thus every supplied target in $W\otimes W$ has a readout from these
constants by ordinary binary elimination.

This is polynomial work in an already acquired small $d$, the modulus
bit length, the target description and the charged evaluation/provenance
costs. It is not an uncharged existence oracle for $W$. One must acquire
its basis, the scale-action coordinates, the generator's coordinates and
the target coordinates. Exact invariance and cyclicity are premises.
If functional coordinates are obtained by the generating-function sampling
method, their conclusions carry that method's error allocation until an
independent exact certificate is supplied.

Once the action matrices are acquired, cyclicity itself can be checked
with finite binary linear algebra: start from $v$ and repeatedly close its
span under the generator matrices $T_3,T_5$. At most $d$ strict dimension
increases occur. At stabilization the span is invariant under both; their
restrictions are invertible because the ambient maps are invertible and
the space is finite-dimensional. Hence the span is invariant under all
of $U$. This computation does not enumerate the group. It checks
cyclicity inside the supplied space; constructing that space from raw
function descriptors can still be much larger.

## 4. Odd-cardinality masks have full regular orbit closure

Identify a binary function $f$ with its element in the commutative group
algebra

$$
 \mathbf f=\sum_{g\in U}f(g)[g]\in\mathbb F_2[U].
$$

Left multiplication by $[a]$ has coefficient $f(a^{-1}g)$ at $[g]$,
so it agrees with the action $T_a$. The augmentation is

$$
                   \epsilon(\mathbf f)=\sum_{g\in U}f(g).
$$

For $k\ge3$ the exponent of $U$ is $e=2^{k-2}$. Because the algebra is
commutative and $e$ is a power of two, repeated Frobenius squaring yields

$$
 \mathbf f^e
 =\sum_{g\in U}f(g)^e[g]^e
 =\epsilon(\mathbf f)[1].
$$

If the mask has odd cardinality, its augmentation is one, so it is a unit
with explicit algebraic inverse $\mathbf f^{e-1}$. Its principal ideal
therefore equals the whole group algebra:

$$
 \left\langle [a]\mathbf f:a\in U\right\rangle
       =\mathbb F_2[U].
$$

Equivalently, its complete orbit spans every binary function on $U$ and
has dimension $|U|=2^{k-1}$. Every invariant subspace containing even one
odd-cardinality mask must consequently be the full regular space. For
$k=2$ use the group exponent $e=2$, and for $k=1$ use $e=1$; the same
conclusion holds at these smaller widths.

The inverse formula is an algebraic proof, not a claim that an expanded
group-algebra inverse is cheaply acquired from a compact mask descriptor.
Group-algebra multiplication and its coefficient representation would
need their own accounting. An even-cardinality mask instead satisfies
$\mathbf f^e=0$; this alone does not bound its orbit dimension by a small
polynomial.

This is an obstruction to a particular full-closure construction, not a
query lower bound. A singleton is an odd-cardinality compact mask with
full orbit closure, while an inverse-kernel query with that singleton
source is directly evaluable. The useful search is therefore for a small
closed cyclic space when one exists, or for partial source-span progress
on the actual requested tensor rows without first acquiring complete
orbit closure.

For the compact full-domain predicates used in the shared-width route,
this obstruction is cheaply detectable. If the index domain has size
$P=2^{k-1}$, the predicate's modulus $p$ divides $P$, and its slope is a
unit modulo $p$, then its cardinality is exactly

$$
                         (P/p)(U-L).
$$

Each residue modulo $p$ occurs equally often, and the affine map permutes
those residues. Hence an odd interval length at full modulus $p=P$
immediately rules out a small full invariant space containing that
feature. Proper-divisor moduli give even cardinality. Passing this parity
check does not establish a small closure or cyclicity; it only avoids a
specific unnecessary full-closure construction.

## 5. An exact coinvariant test once the action is acquired

There is a sharper finite criterion inside a supplied invariant space.
Put

$$
 A=T_3-I,\qquad B=T_5-I,\qquad JW=AW+BW,
 \qquad r=\dim(W/JW).
$$

The distinct reductions of the generators apply at the small widths.
The operators $A,B$ commute. If $e$ is a common power-of-two exponent
of the two group elements, characteristic two gives $A^e=B^e=0$.
Every product of $2e-1$ factors from $A,B$ therefore vanishes, so the
operator ideal $J$ is nilpotent. This is an algebraic proof; acquiring
$JW$ does not iterate through $e$ group elements.

On $W/JW$, the generators and hence every group element act as the
identity. If $W$ is cyclic, its quotient is spanned by the image of the
cyclic generator, so $r\le1$. Conversely, if $r\le1$, choose a vector
$v$ whose image spans the quotient, using $v=0$ when $r=0$, and let
$W'$ be its orbit span. Then $W=W'+JW$. The quotient $Q=W/W'$ satisfies
$Q=JQ$, and iteration of this identity through the nilpotence bound gives
$Q=0$. Thus $W=W'$ is cyclic; when $r=0$ this also proves $W=0$.

If $r\ge2$, any nonzero alternating bilinear form on $W/JW$ pulls back
to a nonzero form $\mathcal B$ on $W$. Since the quotient action is
trivial,

$$
                    \mathcal B(x,T_cx)=\mathcal B(x,x)=0
                         \quad\text{for every }c\in U.
$$

It annihilates every root row, even if all scales are supplied. The space
of alternating forms on an $r$-dimensional binary space has dimension
$r(r-1)/2$, and pullback along a surjection is injective. Consequently
the root-row codimension is at least $r(r-1)/2$. Combining this with
the cyclic sufficiency theorem gives the exact equivalence

$$
 \boxed{\text{four-scale root rows span }W\otimes W
       \ \Longleftrightarrow\ W\text{ is cyclic}
       \ \Longleftrightarrow\ \dim(W/JW)\le1.}
$$

Given actual $d\times d$ action matrices, form the concatenated columns
of $T_3-I,T_5-I$. Binary elimination acquires $JW$, $r$, and a suitable
quotient representative in polynomial work, for example $O(d^3)$ binary
operations with ordinary index costs. Invariance and the validity of the
action matrices remain prerequisites. This diagnostic does not require
expanding an orbit first, and it does not say every target is unreadable
when $r\ge2$: the actual target-span quotient can still decrease. The
coinvariant argument is ordinary, separate from the narrower Lean128 core.

## 6. Remove odd augmentation with one common singleton

The odd-cardinality obstruction can be removed from a query before
attempting closure. Let $\delta_1$ be the singleton mask at the unit one,
let $\epsilon(f)=\sum_{a\in U}f(a)$, and define

$$
                       P(f)=f+\epsilon(f)\delta_1.
$$

This is a linear projection onto the even-augmentation masks. It requires
no search for a point in the mask. For $e=\epsilon(f)$ and
$z=\epsilon(g)$, bilinear expansion gives the exact formula

$$
 K_M(N;f,g)
 =K_M(N;P(f),P(g))
       +e\,g(N)+z\,f(N)+ez\,[N\equiv1\pmod M].
$$

Here $N$ is reduced to its unit representative. The formula uses the
original $f,g$ in the two direct evaluations. Indeed
$K_M(N;\delta_1,g)=g(N)$,
$K_M(N;f,\delta_1)=f(N)$, and
$K_M(N;\delta_1,\delta_1)=[N=1]$; expanding with $P(f),P(g)$
produces the displayed correction after binary cancellation.

For a compact predicate, augmentation is acquired by its count at field
point one, or directly by the cardinality formula above. The peeled mask
is an explicit XOR of that predicate and a singleton; its generating
value and its point membership need no band expansion. Apply the formula
to every supplied target product term, preserving each output coefficient
and charging every direct membership evaluation.

This projection is not equivariant: scaling moves $\delta_1$ to
$\delta_c$. These singleton terms must remain explicit. Even augmentation
alone gives no small orbit-dimension bound. The operation removes the
particular odd-unit obstruction at polynomial acquisition cost; it does
not replace the target-specific partial-closure/progress problem by a
theorem that complete even-mask closure is small.
