# Checked coordinate separation and common-image fiber

[FullTensorRelationCoordinates.lean](../formalization/Wimmelbilder/FullTensorRelationCoordinates.lean)
checks four actual statements supporting the
[full-tensor relation comparison](full-tensor-relation-scope.md).
It imports the already cached `NormalizedRatioUnits` and
`UnimodularRootFibers` modules. It does not import a tensor-product,
number-field, algebraic-integer or probability library.

## Four checked statements

1. `full_tensor_outer_coordinates` starts with actual coefficient
   arrays $a_i,b_j$ over a commutative ring and distinguished labels
   $i_0,j_0$. Its premise is the literal outer-product equality

   $$
      a_i b_j=
      \begin{cases}
       1,&i=i_0,\ j=j_0,\\
       0,&\text{otherwise}.
      \end{cases}
   $$

   It derives $a_{i_0}b_{j_0}=1$, and that both arrays vanish
   off their distinguished coordinates. Multiplying by the
   reciprocal constant coordinate proves the zeros. No domain,
   nonzero-coordinate, support, or unit premise is supplied.
   The statement includes coefficient rings with zero divisors.

2. `full_tensor_reconstructed_constants` uses actual finite
   reconstructions $\sum_i\phi(a_i)v_i$ and
   $\sum_j\psi(b_j)w_j$, where $\phi,\psi$ are coefficient-ring
   homomorphisms and $v_{i_0}=w_{j_0}=1$. From the same
   outer-product equality it derives that the reconstructions
   equal $\phi(a_{i_0})$ and $\psi(b_{j_0})$.
   The off-coordinate vanishing is derived by claim 1, rather
   than supplied separately.

3. `full_tensor_reconstructed_units` constructs actual units
   for these two reconstructions. Their inverses are
   $\phi(b_{j_0})$ and $\psi(a_{i_0})$, respectively.
   The reciprocal identity comes from claim 1 and is transported
   by the ring maps; being a unit is a conclusion.

4. `common_component_kernel_equiv` takes two injective
   multiplicative homomorphisms $f:G\to A$, $g:H\to A$
   between actual groups. It constructs an equivalence

   $$
   \{(x,y):f(x)g(y)=1\}
      \ \simeq\
   \{a:(\exists x,\ f(x)=a)\ \land\
            (\exists y,\ g(y)=a)\}.
   $$

   The forward map is $(x,y)\mapsto f(x)$; the other witness
   is $y^{-1}$. The inverse chooses actual witnesses of the
   common image and inverts the second one. Injectivity proves
   both inverse identities. No common-image equality, relation
   rank, or kernel equivalence is assumed.

The last statement concerns the literal fiber over one and works
even for noncommutative groups. In the ordinary application the
groups are abelian unit groups, so this fiber is the kernel of
the multiplication homomorphism. The choice-based inverse is an
actual equivalence, not a claimed algorithm for finding exponent
representations.

## Ordinary scope

Choosing rational bases beginning with one, identifying their
outer-product coordinates with an actual tensor basis, extending
the argument to several fields, and proving that rational
algebraic units are signs remain ordinary arguments. The source
does not formalize a tensor-product API or assume that the
reconstructions are bases in order to obtain its finite claims.

Likewise, the integer relation lattices, projected sums and
intersections, the factor $m$ in diagonal seed incidence, rational
saturation, field-intersection degree and unit-rank bounds, and
the coprime-degree single-component theorem remain ordinary.
There is no compositum acquisition, modular specialization of
arbitrary rational elements, private-root law, source-rate
statement or bit-complexity theorem in this finite module.

## Validation record

The source SHA-256 before final trailing-blank-line normalization was
`d1f98e6d93c9660487fe36493e78ac752f9434bd9c49d9fb6a814dc7b3885d63`.

The first cached attempt, session **39990**, failed on a recursive
finite-sum rewrite and an underspecified witness elaboration.
It also reported two deprecated conditional-rewrite names.
The source was repaired by explicit single-term finite sums,
a named actual inverse-image witness and the current conditional
rewrite name. No statement, dependency or claimed scope changed.

The changed source passed session **15075**, exit zero, checking
the target and the unchanged registered **285-module umbrella**.
Its durable log is
`/private/tmp/wimmelbilder-full-tensor-relation-coordinates-final-check.log`,
SHA-256
`b80e2ffe204142e519e0a1b17917aa7b60abcca7d8148816544362a8ba39516e`.

The first theorem reports only `propext`; the two reconstruction
theorems report `propext`, `Classical.choice`, and `Quot.sound`;
the equivalence reports `propext` and `Classical.choice`.
The successful log contains no warnings or errors.

The local `MODULES` override contained only
`FullTensorRelationCoordinates`. The shared registry was not
edited. The pinned cached Lean workflow used no dependency fetch,
fresh dependency build, numerical observation or experiment.

After removing only that final blank line, the source SHA-256 is
31bf62abc7486a01c5a9b6f709ef921856e4667f0917e1013e65ad570241ae1b.
Session 89286 then checked the target against the extended
NormalizedRatioUnits dependency and the registered 287-module umbrella.
It exited zero with the same four axiom reports and no warnings.
The final log is
/private/tmp/wimmelbilder-full-tensor-registered-final-check.log,
with SHA-256
b80e2ffe204142e519e0a1b17917aa7b60abcca7d8148816544362a8ba39516e.
No statement or proof changed in that final normalization.
