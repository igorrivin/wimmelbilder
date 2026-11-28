# Checked cyclic-feature bilinear core

[CyclicRootReadout.lean](../formalization/Wimmelbilder/CyclicRootReadout.lean)
checks the bilinear core of
[the invariant cyclic-feature theorem](cyclic-feature-root-completeness.md).

The first three declarations work over a commutative coefficient ring of
characteristic two. An alternating bilinear form is symmetric; polarizing
an identically zero twisted diagonal gives the cross identity; together
these imply self-adjointness of the supplied linear operator.

The next declarations check self-adjoint composition for commuting maps,
self-adjoint inverses without a nondegeneracy assumption, and transport
of a zero twisted diagonal through a self-adjoint map. Those statements
do not need the characteristic-two premise once self-adjointness is given.

For a supplied commutative-monoid action, a multiplicative action law,
self-adjointness of every action map, and coverage
$g=c h^2$ by supplied classes, `cyclic_square_class_diagonal_zero` proves
$B(x,T_gx)=0$ for every $g,x$. The final theorem combines this with the
actual cyclicity condition

$$
 \mathrm{span}\{T_a v:a\in G\}=W
$$

to prove the bilinear linear map itself is zero. This last step is not an
assumed extension from orbit generators: `cyclic_bilinear_zero_of_spanning_pairs`
uses `Submodule.span_le` and linear kernels twice, once in each argument,
to propagate pairwise zero values to the entire supplied space.

The nine printed declarations are:

* `cyclic_alternating_symmetric`;
* `cyclic_twisted_diagonal_polarization`;
* `cyclic_twisted_diagonal_self_adjoint`;
* `cyclic_self_adjoint_comp`;
* `cyclic_self_adjoint_inverse`;
* `cyclic_square_diagonal_transport`;
* `cyclic_bilinear_zero_of_spanning_pairs`;
* `cyclic_square_class_diagonal_zero`;
* `cyclic_root_annihilator_zero`.

The concrete dyadic group generators and square-class cover, extension of
self-adjointness from those generators to the whole group, the final
finite-dimensional tensor-annihilator duality, group-algebra augmentation,
mask acquisition, probabilities and bit costs remain ordinary arguments.
The supplied global self-adjointness hypothesis in the final checked
theorem is therefore explicit, rather than attributed to an unformalized
group-generation theorem.

The first target check failed at two polarization conclusions because
simplification returned the two cross terms in reverse order. Taking the
symmetry of the resulting equality repaired both proofs; no statement was
weakened. Unnecessary characteristic-two assumptions were also removed
from the later generic self-adjoint and kernel-closure statements.
The subsequent pinned target and registered umbrella check passed with
exit zero. All nine axiom reports contain only `propext` and `Quot.sound`.
There is no proof hole, custom axiom, native evaluation or numerical call.
The check reused existing pinned dependency artifacts; it did not build
fresh dependencies. This is the 128th registered proof module.
