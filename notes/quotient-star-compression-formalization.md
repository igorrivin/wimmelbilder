# Quotient rows and explicit star compression: checked scope

[`QuotientStarCompression.lean`](../formalization/Wimmelbilder/QuotientStarCompression.lean)
checks the finite integer-incidence and group-product core of
[the shared-root quotient readout](shared-root-quotient-readout.md).
It derives the exact image and product preservation for an explicit
star in each prescribed component. It does not assume the desired
incidence-image or relation-kernel equality.

Let $V,E$ be finite types, let $s,t:E\to V$ be actual source and
destination maps, and let $e:E\to\mathbb Z$ be integer edge weights.
The source defines

$$
 B_{v,i}=[s(i)=v]-[t(i)=v],\qquad
 (Be)_v=\sum_{i\in E}B_{v,i}e_i.
$$

For a component map $\pi:V\to C$, define

$$
 S_c(u)=\sum_{v:\pi(v)=c}u_v.
$$

Supply a root map $r:C\to V$ with the local guard
$\pi(r(c))=c$. The star has one indexed edge $v\to r(\pi(v))$
per vertex. A root's self-edge is an actual zero incidence column and
its group quotient is one. Thus the star uses at most $|V|$ indexed
columns, with no list of all vertex pairs in its definition.

The eight reported statements are:

1. `quotient_boundary_pairing` derives

   $$
   \sum_v f_v(Be)_v=\sum_i(f_{s(i)}-f_{t(i)})e_i
   $$

   for arbitrary integer vertex weights $f$.
2. `quotient_boundary_component_zero` derives $S_c(Be)=0$ whenever
   each actual edge has $\pi(s(i))=\pi(t(i))$.
3. `quotient_star_boundary_formula` computes the star boundary from
   the actual incidence definition:

   $$
   (B_*u)_v=u_v-[r(\pi(v))=v]S_{\pi(v)}(u).
   $$

4. `quotient_star_lift` proves that if every $S_c(u)=0$, then the
   explicit choice of star-edge coefficients $u$ satisfies $B_*u=u$.
5. `quotient_star_image_iff` derives

   $$
   (\exists e\in\mathbb Z^V:\ B_*e=u)
       \quad\Longleftrightarrow\quad
   (\forall c:\ S_c(u)=0).
   $$

   Both directions use the actual conservation and lift proofs.
6. `quotient_product_boundary`, over any commutative group and any
   vertex values $a_v$, proves

   $$
   \prod_i(a_{s(i)}/a_{t(i)})^{e_i}
      =\prod_v a_v^{(Be)_v}.
   $$

   The proof identifies the literal quotient columns and then uses the
   checked shared-atom integer-exponent expansion.
7. `quotient_star_compression` sets $u=Be$ for any actual
   within-component edge array and derives both $B_*u=u$ and equality
   of its star product with the original edge product.
8. `quotient_star_relation_image_iff` derives the exact attainable
   integer seed-exponent set of the star relations:

   $$
   \left(\exists e:\ B_*e=u\ \text{and}\quad
      \prod_v(a_v/a_{r(\pi(v))})^{e_v}=1\right)
   \quad\Longleftrightarrow\quad
   \left(\forall c:\ S_c(u)=0\right)\ \text{and}\quad
      \prod_v a_v^{u_v}=1.
   $$

The component labels need not form a finite type. The finite vertex
and edge sums retain repeated labels, repeated edges, loops and negative
weights. Empty types are allowed whenever the stated root map exists.
The result applies to unit residues as a commutative group, but does
not need a modulus, factorization, field hypothesis or characteristic
assumption.

For the complete quotient family within prescribed components, all
these star edges are available, so the final characterization gives a
representation using the vertex-product kernel and component sums.
For an arbitrary sparse graph the star edges might not be graph edges.
The source does not assert that they are, or construct a spanning
forest from that graph; its compression theorem preserves actual seed
vectors and products in the supplied commutative group. The ordinary
note separately proves the general spanning-forest lift and prices
reading an explicit edge list.

The source also does not acquire vertex representations, atom relation
lattices, integer kernels, or useful quotient shapes. Binary visible
rank, S-unit rank, the conditional private-root distribution, independent
visible tests and their probability, bit-length/work bounds, and any
new complete factoring cost remain ordinary. In particular no theorem
here treats separately acquired edge decompositions as quotients of
the same vertex representations.

Validation: final cached target plus the unchanged registered
249-module umbrella, session `90600`, exited zero. The eight axiom
reports contain only `propext`, `Classical.choice`, and `Quot.sound`,
with no warnings. The durable log is
`/private/tmp/wimmelbilder-quotient-star-compression-check.log`.
The check used pinned Lean 4.35.0 with the existing package and
derivative-overlay artifacts, setting `check_cached.MODULES` only to
`('QuotientStarCompression',)`. No numerical observation or fresh
dependency build was performed. The source SHA-256 is
`2b38e65de1528b6c61725bc854c060f62cbf3eeb02bc319ee813d9a29a95ec91`.

After registration as the 250th theorem-bearing module, the updated
umbrella was checked separately in session `45639`, with exit zero.
That integration check used the same cached artifacts and is recorded
in `/private/tmp/wimmelbilder-quotient-star-compression-umbrella-check.log`.
The source was unchanged; no numerical observation was executed.
