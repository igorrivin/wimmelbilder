# Full tensor relations versus a selected common component

Putting acquired field models in a full direct product or tensor
algebra does not by itself create new rational seed-relation
directions. A selected common field component is different: it can
identify actual multiplicative elements of the two fields. This note
separates those operations and their seed-incidence maps.

All units and maps below are actual supplied data. In particular,
a tensor product of rational fields is not assumed to have a map
from all its rational scalars to $\mathbb Z/N\mathbb Z$. Modular
maps are retained on the supplied integral orders and their explicitly
allowed localizations, as in the
[acquired two-model component compiler](two-model-common-component.md).

## 1. Literal full-tensor separation

Let $K_1,\ldots,K_m$ be number fields and let $a_j\in K_j^\times$.
In the full tensor algebra over $\mathbb Q$,

$$
             a_1\otimes\cdots\otimes a_m=1\otimes\cdots\otimes1
$$

implies

$$
                    a_j\in\mathbb Q^\times,\qquad\prod_j a_j=1.
$$

To prove this, choose a rational basis of each field whose first
element is one. The all-first coefficient of the displayed tensor
identity says that the product of the constant coordinates is one.
Every such coordinate is therefore nonzero. Comparing the
coefficient with one index off the first coordinate and all others
first shows that every off-constant coordinate is zero. The remaining
constant coordinates have product one.

If the $a_j$ are algebraic units, each rational $a_j$ and its inverse
are algebraic integers. Hence $a_j\in\{1,-1\}$. In particular
$a_j^2=1$ in its own field. This conclusion uses actual global units;
it is false for arbitrary nonzero atoms, whose rational scalar
products can carry nonzero prime valuations.

The [finite coordinate companion](full-tensor-relation-coordinates-formalization.md)
checks the literal outer-product separation, actual reconstructed
scalar factors and unit inverses, and the common-image kernel
equivalence below. The number-field basis interpretation and
rational-integral-unit conclusion remain ordinary mathematics.

## 2. Separate model columns give only already pooled rational directions

For model $j$, let $u_{j,1},\ldots,u_{j,n_j}$ be its supplied
global units and let

$$
 \mathcal L_j=\{e\in\mathbb Z^{n_j}:\prod_\ell u_{j,\ell}^{e_\ell}=1\}.
$$

Let $B_j:\mathbb Z^{n_j}\to\mathbb Z^s$ be the actual integer
incidence map to the original shared seed images. Helper columns
with image one have zero incidence. Define

$$
          P_j=B_j\mathcal L_j,\qquad
          V_j=\mathrm{span}_{\mathbb Q}(P_j).
$$

Embed every model's columns separately in the full tensor algebra
$A=\bigotimes_j K_j$. A relation among these columns has the form

$$
                \prod_j\iota_j\left(\prod_\ell
                           u_{j,\ell}^{e_{j,\ell}}\right)=1.
$$

Section 1 shows that each inner product is a rational sign.
Therefore $2e_j\in\mathcal L_j$ for every $j$. If $P_A$ is
the projected integer relation lattice of this full tensor list,
then

$$
                    \sum_j P_j\ \subseteq\ P_A,\qquad
                    2P_A\ \subseteq\ \sum_j P_j.
$$

The first inclusion comes from the actual within-model relations.
Consequently

$$
              \mathrm{span}_{\mathbb Q}(P_A)=\sum_j V_j.
$$

Possible integral sign effects do not add a rational direction.
Projection-first saturation of the already pooled lattice has
already accounted for this rational span.

For a full direct product, place each model's unit in its own
coordinate and put one in the others. A relation is then an
individual relation in every coordinate, so its projected integer
lattice is exactly $\sum_jP_j$. The product of the specified
component unit-group maps gives the assigned modular images;
no nonexistent product-to-finite-ring additive map is assumed.

In particular, if each individual model has zero projected
rational rank, these full tensor and product constructions also
have zero projected rational rank. Merely adding quotient rows
of the acquired columns changes neither conclusion.

## 3. Diagonal copies and the actual seed incidence

A different construction starts with the same $s$ labeled seed
units $u_{j,i}$ in every model, each with modular image $R_i$,
and retains separate helper lists with image one.

In a direct product use the diagonal seed columns
$(u_{1,i},\ldots,u_{m,i})$. Let $M_j\subseteq\mathbb Z^s$ be
the exact set of seed exponents extendible to a relation using
model $j$'s helpers. The extendible exponent lattice for this
direct-product list is exactly $\bigcap_jM_j$.

In the full tensor algebra use instead

$$
                              U_i=\prod_j\iota_j(u_{j,i}).
$$

The same pure-tensor argument shows that an extendible exponent
$e$ has $2e\in M_j$ for every model. Conversely, a rational vector
in every $\mathrm{span}_{\mathbb Q}M_j$ has an integer multiple
in every $M_j$ and therefore in the tensor relation lattice.
Thus its rational extendible space is exactly

$$
                          \bigcap_j\mathrm{span}_{\mathbb Q}M_j.
$$

It is an intersection, not a gain over the individual spaces.

The canonical tensor specialization sends $U_i$ to $R_i^m$,
not to $R_i$. Its original-seed incidence column is $m e_i$.
The direct product has the same image if the component unit maps
are multiplied; choosing one component's specialization instead
sends a diagonal column to $R_i$, without changing the intersection
kernel just proved.

This factor $m$ cannot be silently removed. The directly formed
root $x_i^m$ loses its sign information when $m$ is even.
If a genuine relation has been acquired, the existing
projection-first saturation procedure may instead use the actual
incidence $m e_i$, retain its integer witnesses, and return to the
original saved roots $x_i$. That procedure is valid, but it does
not create a rational relation direction when the intersection
space is zero.

## 4. A selected common component can identify actual units

Suppose two fields have been embedded into an acquired common field
$L$, with compatible modular maps. Let $G_1,G_2\subset L^\times$
be the finitely generated groups generated by their transported
global units. Multiplication gives the exact kernel

$$
 \ker(G_1\times G_2\longrightarrow L^\times)
             =\{(g,g^{-1}):g\in G_1\cap G_2\}.
$$

Thus new cross-model relations, after quotienting out the original
within-model relations, are controlled by the actual intersection
of the two embedded groups. It is not enough that the groups have
the same abstract rank or lie in isomorphic fields.

Let $E=K_1\cap K_2$ inside this selected $L$. An element of
$G_1\cap G_2$ and its inverse are integral over $\mathbb Z$, and
both lie in $E$. Therefore

$$
             G_1\cap G_2\subseteq\mathcal O_E^\times.
$$

Writing $d_i=[K_i:\mathbb Q]$, the rational rank of all new
cross-relations, and hence of their additional projected seed
directions, is at most

$$
 \mathrm{rank}(G_1\cap G_2)
       \le [E:\mathbb Q]-1
       \le \gcd(d_1,d_2)-1.
$$

The last inequality uses the tower degrees in the actual
embeddings. If $E=\mathbb Q$, the common unit group is contained
in $\{1,-1\}$ and there is no rational-rank gain. Coprime model
degrees give an immediate sufficient condition for this case.

For coprime degrees there is also no component-mismatch event:
every rational tensor component contains embedded copies of both
fields, so its degree is divisible by both $d_1$ and $d_2$.
It is therefore at least $d_1d_2$, the dimension of the whole
tensor algebra. There is exactly one component. The compiler's
earlier discriminant and determinant gcd exits remain separate,
but distinct prime degrees do not supply either of its two
later gains by themselves.

Even positive intersection rank need not yield a new seed
direction: the corresponding representations can have the same
seed incidence modulo the old pooled relations. The
[common-component compiler](two-model-common-component.md#4-the-direct-factor-event-and-the-remaining-relation-computation)
gives the exact representation-to-seed quotient test. Its direct
proper-factor event, when the two residue specializations select
different rational tensor components, is separate from this
unit-rank discussion.

## 5. Acquired operations and the remaining arithmetic estimate

The individual relation lattices, their incidence images,
rational spans, intersections and saturations are acquired by the
existing exact relation and integer-linear-algebra algorithms.
These costs are polynomial in the actual supplied algebra
descriptions and exponent bit lengths. A full tensor of many
models can have dimension $\prod_jd_j$; that dimension is charged,
not treated as polynomial in the number of models.

For two inputs, the linked compiler acquires a compatible common
component in polynomial work, subject to its explicit discriminant
guard and with all proper gcd exits retained. It does not require
a supplied compositum or an unspecified specialization of a
rational field.

Every operation described here is public. It preserves the original
shared private-root fibers before readout, but produces no new
independent roots. After private observations, the existing
spent-span conditioning rule remains in force.

The concrete constructive target is now an acquired component
with a nontrivial intersection representation whose seed-incidence
class survives the old pooled lattice, or a provable frequency of
the compiler's direct factor event. Neither an abstract tensor
product, a collection of free unit lists, nor prime labels for the
model degrees establishes either event.
