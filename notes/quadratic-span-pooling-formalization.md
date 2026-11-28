# Checked quadratic-row pooling on a generated module

[`QuadraticSpanPooling.lean`](../formalization/Wimmelbilder/QuadraticSpanPooling.lean)
checks the abstract bilinear algebra behind the
[bounded-radius shared root pool](bounded-radius-shared-root-pool.md).
Let $B:V\to_K V\to_K X$ be bilinear over a commutative ring $K$, and
let $S\subseteq V$. There is no symmetry or characteristic-two assumption.

The main checked equality is

$$
\mathrm{span}_K\{B(v,v):v\in\mathrm{span}_K S\}
=\mathrm{span}_K\bigl(
 \{B(g,g):g\in S\}\cup
 \{B(g,h)+B(h,g):g,h\in S\}\bigr).
$$

`quadratic_polar_mem_span` first extends membership of all generator
polar rows in a supplied submodule to polar rows on the full generated
module. It uses span induction in both arguments.
`quadratic_diag_mem_span` then extends generator-diagonal membership by
span induction: addition contributes the already controlled polar row,
and scalar multiplication contributes the square of the scalar.

The converse uses the checked identity

$$
B(g,h)+B(h,g)=B(g+h,g+h)-B(g,g)-B(h,h),
$$

stated with the two subtracted diagonals grouped together.
`quadratic_span_eq_generator_rows` combines both containments. In
characteristic two, subtraction specializes to addition without any
extra formal assumption in this module.

The application assigns source labels to a generating family of masks.
Each displayed diagonal or polar row uses at most two labels, so pooling
all menus with at most two original pivots produces the same root-row
span as the full generated space. That label assignment and the inverse
kernel/root interpretation are ordinary instantiations, rather than
additional assertions in this module. The checked equality does not
assert that a bounded radius already resolves a requested output.

The four declarations use only `propext` and `Quot.sound` in their printed
axiom reports. The target and the registered 132-module umbrella are
checked with the pinned Lean executable and existing dependency cache.
No numerical observation, producer call or fresh dependency build is
part of this check. Finite catalogue acquisition, descriptor membership,
provenance size, fingerprint error, expected useful radius and bit-work
bounds remain outside this formal core.
