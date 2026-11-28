# Separate generated-cone interface for three bands

This is an unexecuted v2 interface. The new draft
[`latte_three_band.py`](../code/latte_three_band.py) and proposed
[`latte-certified-box-input.patch`](../code/native/latte-certified-box-input.patch)
have not acquired a native instance, parsed a native result or evaluated a
field expression. Following independent source review, the native patch
was applied and built in a separate worktree/prefix; the
[build record](latte-certified-box-build.md) binds the inspected artifacts.
The wrapper now carries that build seal. The published single-carry runner, builds,
declarations and all complete or failed outcomes remain unchanged.

## Why a bare emptiness-check bypass is insufficient

Inspection of the pinned LattE source shows two external text-reader
calls on the existing route. `ReadPolyhedron.cpp` invokes `CheckEmpty`
for LattE-style H input; `CheckEmpty.cpp` writes an LP and invokes
`scdd_gmp`. Later the default `vertices/cdd.cpp::computeVertexCones`
writes another CDD file and invokes the same program. The `--cdd`
option skips the first call but reads through `dd_PolyFile2Matrix` and
does not remove the later external vertex acquisition. Therefore merely
skipping `CheckEmpty` would not establish an input path independent of
that reader. It also would not establish that a subsequent wide instance
completes.

The existing `--input-vertex-cones` route already avoids both calls, and
its rational parser uses a dynamic stringstream and NTL integers rather
than the CDD fixed-token input path. Its generic `look_for` parser,
however, stops a cone list at a null result and does not enforce a fixed
complete grammar. The proposed separate build adds a strict fixed-eight
cone entry point. It does not change `CheckEmpty`, any existing input
option, cone decomposition, or the successful output grammar.

## Exact family and guard

The proposed API is
`acquire_three_band(request, case_directory, expected_bindings, caps=None, parser_caps=None)`.
The request has integer fields
`d,p,c,alpha,beta,gamma,A,B,L,U,lo,hi,prefactor_exponent` and an exact
three-integer `linear_form`. Require $d$ to be a positive power of two,
$p>0$ and $p\mid d$, $c$ odd, and
$$
 0\le A\le B\le d,\qquad0\le L\le U\le p,
 \qquad0\le l\le r\le d.
$$
Here `lo=l`, `hi=r`. The integers $c,\alpha,\beta,\gamma$ can be
signed, and $c$ need not be a canonical scale. The intended lattice set is
$$
 A\le u<B,\qquad L\le\alpha u+\beta-pt<U,
 \qquad l\le cu+\gamma-dq<r.
$$
Both auxiliary quotients are unique for each accepted source. Any empty
band returns the zero expression without a native call. Otherwise
half-unit padding on the three integer forms is exact and has positive
real widths, even for singleton integer bands.

Let $y=(y_1,y_2,y_3)$ be the three form values. The explicit inverse is
$$
      u=y_1,\qquad t=(\alpha y_1+\beta-y_2)/p,
      \qquad q=(cy_1+\gamma-y_3)/d.
$$
Mapping the strict midpoint of the padded box through this inverse gives
an exact rational interior point. The invertible map has determinant
$pd$, so the real set is full dimensional and bounded. This is a
certificate of **real** nonemptiness, not integer nonemptiness. A native
GF can still sum to zero; no integer solution is assumed.

The eight rational vertices are obtained by selecting the lower or upper
half-expanded endpoint in each coordinate and applying the inverse.
If $\sigma_i=1$ at a lower endpoint and $-1$ at an upper endpoint, their
primitive inward tangent rays are
$$
 \sigma_1(d,\alpha d/p,c),\qquad
 \sigma_2(0,-1,0),\qquad
 \sigma_3(0,0,-1).
$$
The first ray is primitive because $d$ is a power of two and $c$ is odd;
the others are primitive coordinate rays. Each determinant has absolute
value $d$. The draft derives these objects, checks all affine values,
the padded inequalities, ray images, primitive gcds and determinants,
and retains the complete geometry certificate. Each of the eight tangent
cones has Brion coefficient one. No signed unimodular decomposition is
silently supplied by the caller.

This uses the exact geometry of `SingleCarryBoxGeometry` and the
[two-block derivation](two-block-carry-amalgamation.md). The old
single-carry family is recovered with $d=K$,
$\gamma=(c-1-K)/2$, $[l,r)=[0,K/2)$ and output
$cu-Kq+\gamma$. For two blocks, take $d=H$,
$c=s3^m$, $\gamma=s\delta_m+(s-1)/2$, the clipped intermediate band
from that derivation, and output form
$(3^n c,0,-3^n d)$ with prefactor $3^n\gamma+\delta_n$.
Reflection negates the form and replaces the prefactor by its complement.
Thus output-prefix clipping changes endpoints without adding a variable.

The generic runner returns the supplied output substitution as metadata;
it does not claim that an arbitrary supplied linear form is an odd-index
map. That semantic assertion belongs to the separately bound two-block
compiler or old-family specialization. It computes no parity, field value
or factor.

## Proposed isolated native change

Use a new detached source tree and installation prefix, with the existing
checked-writer patch and the new input-only patch reviewed and bound
separately. No existing tree or installation is modified. The sole new
command option is `--input-certified-box-cones=carry.in`, alongside
`--dual --maxdet=1 --multivariate-generating-function`.

The new input is a strict token grammar:

```text
LATTICE_AFFINE_BOX_CONES_V1 8 3
CONE
1
<numerator denominator>  (three rows)
<ray-coordinate ray-coordinate ray-coordinate>  (three rows)
... exactly eight CONE records ...
END
```

The native reader accepts canonical signed decimal integers only, with at
most 20,000 characters each. It uses dynamic string-to-NTL conversion,
requires positive reduced rational denominators, coefficient one, three
primitive independent rays, exactly eight cones and whitespace-only EOF.
It rejects incompatible input/transform options. Only then does it emit
the new complete-input marker and construct the ordinary three-dimensional
`listCone` collection. The global affine-box relationship is checked by
the wrapper geometry certificate, not inferred from eight arbitrary
native cones passing these local guards.

With the supplied three independent rays and no supplied facets, the
existing exact simplicial dualization computes facets internally. The
three-ray full-dimensional triangulation fast path likewise needs no
external vertex reader. The ordinary decomposition and checked writer
then run unchanged. This is a source-path argument, not an observed wide
completion or a claim that no remaining native limit can fail.

The new runner requires both the complete-input marker and the existing
complete-writer marker before accepting output. It checks original input
bytes before/after and feeds only a completed bounded `.rat` file to the
unchanged frozen unimodular parser. A successful result has the same
external signed-decomposition assurance as before; it does not replay
every split or manufacture a global GF proof certificate.

## Accounting and retained prefixes

The draft imports the frozen v1 module only for its bounded serialization,
hashing, inventory, process-exit and retention support. It never calls its
native acquisition function or modifies its globals. This helper's source
is explicitly hash-bound. The new process launcher uses the separate
build and new option; input generation, binding and acceptance are new.

Caps remain distinct for input integers, period bit width, intermediate
integer widths, the fixed geometry arena, H-representation bytes, cone
bytes, native time/files/logs, parser input and output, and retention.
The fixed geometry arena is reserved before arithmetic; constant-size
rational/gcd/determinant work and integer conversion are precharged.
`geometry_selected_bit_work` is an identified subset of the wrapper's
selected work, never an extra sum to charge twice. The native and parser
ledgers retain their prior separate meanings. Neither the logical arena
nor OS statistics are presented as a native RAM or bit-operation bound.

All eight corners, ray/sign choices and derived output metadata are
retained, including the completed geometry prefix if a later guard
rejects the request. The process, manifest and final serialization failure
policy follows the bounded v1 support, including an independent bounded
retention diagnostic and no silent retry. The returned status alone
controls whether the full expression is accepted. A later checker must
retain a returned paid result even if its own packaging or audit caps.

Before any instance execution, a separate independent checker must be
written, and exact sources, controls, caps, call order and fresh paths
declared. No numerical controls are fixed or authorized by this draft.

One useful future analytic family takes the intervening scale $s=3$.
The first block's actual output index $v_0$ is canonical, so
$q=\lfloor(sv_0+(s-1)/2)/H\rfloor$ has only $s$ possible values,
regardless of either carry-block depth. For a full raw predicate, each
fixed quotient gives an explicitly clipped source interval and geometric
output progression. This can supply an independent wide oracle without
enumerating $3^m$ bands. It is not an $O(1)$ claim for arbitrary
binary-encoded $s$, and no such case has been run here.
