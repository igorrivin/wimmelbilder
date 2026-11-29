# Checked fixed-slab Gram encoding

[`FixedSlabGram.lean`](../formalization/Wimmelbilder/FixedSlabGram.lean)
checks the finite arithmetic bridge used by
[joint fixed-slab Gram acquisition](fixed-slab-gram-acquisition.md).
It imports the [actual Gram-volume core](collar-gram-volume-formalization.md).
No lattice counter, acquired moment vector, or supplied Gram identity is
a hypothesis.

For integer parameters $C,B,D$ and an integer source coordinate $P$,
the source defines the actual Euclidean quotient

$$
                      s(P)=\frac{CP+B}{D}\ \text{in }\mathbb Z.
$$

Thus when $D>0$, this quotient is the mathematical floor, including
for negative numerators. For arbitrary finite labels $i\in I$ with
integer coordinates $P_i,Q_i$, the source defines $\Gamma_j$ as the
Gram volume of the actual subtype $\{i:s(P_i)=j\}$, with the coordinate
maps restricted to that subtype. It does not replace the actual fiber
with an assumed list of moments.

The four public statements are:

1. `fixed_slab_slot_iff`, assuming $D>0$, proves

   $$
                  s(P)=j\quad\Longleftrightarrow\quad
                       Dj\le CP+B<D(j+1).
   $$

   There is no positivity requirement on $C,B,P$, or $j$.
2. `fixed_slab_gram_ordered_triples` derives from the imported actual
   Gram identity that

   $$
   6\Gamma_j=\sum_{a,b,c\in I}
        [s(P_a)=s(P_b)=s(P_c)=j]\,\Delta(a,b,c)^2,
   $$

   where $\Delta$ is the actual integer triangle determinant.
3. `fixed_slab_gram_aggregate` proves, for an arbitrary finite set
   $J\subset\mathbb Z$,

   $$
   6\sum_{j\in J}\Gamma_j
      =\sum_{a,b,c\in I}
        [s(P_a)\in J]\,[s(P_b)=s(P_a)]\,[s(P_c)=s(P_a)]
          \Delta(a,b,c)^2.
   $$

   Finite sum exchange and the unique quotient value derive the
   common-slot test; it is not supplied as an aggregate premise.
4. `fixed_slab_gram_linear_encoding`, assuming $D>0$, rewrites the
   same aggregate as the finite sum over $j,a,b,c$ with all three
   actual linear tests

   $$
                    Dj\le CP_i+B<D(j+1),\qquad i=a,b,c.
   $$

   This is the arithmetic part of the ordinary encoding by one shared
   slab coordinate and six point coordinates.

The fiber identities and aggregate retain arbitrary repeated labels,
including different labels with equal coordinates. Their multiplicity
is preserved; repeated-coordinate triples have zero determinant as in
the imported core. Empty index types, empty slot sets, and empty fibers
are permitted. These two finite fiber identities also hold for totalized
integer division at $D=0$; the linear-slab equivalence and its application
explicitly require $D>0$.

For a physical polygon, using its finite lattice-point subtype as $I$,
clearing rational slab parameters into $C,B,D$, enforcing the polygon
and odd-source restrictions, and bounding its coordinates remain ordinary
instantiation steps. The source does not construct the seven-dimensional
polytope, expand the degree-four weight into auxiliary counting variables,
or run a fixed-dimensional lattice-counting algorithm. Sparse slab
listing, exact weighted sampling, output-bit bounds and all acquisition
costs remain ordinary. In particular it does not encode indexed collar
inequalities containing $j^2Q$ as linear inequalities, or collectively
resolve factor pairs in zero-Gram slabs.

Validation: pinned cached target plus unchanged registered umbrella
session `77674` completed with exit 0 and no warnings. All four axiom
reports contain exactly `propext`, `Classical.choice`, and `Quot.sound`.
No numerical observation or fresh dependency build was performed.
After registration, umbrella-only session `51235` also completed with
exit 0, importing all 232 theorem-bearing modules. The target source
was unchanged between these checks.
