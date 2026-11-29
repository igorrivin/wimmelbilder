# Checked independent component digits

[ExponentComponentDigits.lean](../formalization/Wimmelbilder/ExponentComponentDigits.lean)
checks the finite digit bijection used by the exact period-family sampler
in [adaptive exponent compatibility](adaptive-exponent-compatibility.md).
It defines expansion and restriction on actual arrays, proves they are
inverse, and derives the exact cardinality. No counting formula or
uniform-distribution conclusion is supplied as a premise.

## Literal objects and seven checked claims

Let $L$ be a type of digit levels, $I$ a type of vertex labels, and
$D_k$ the digit alphabet at level $k$. A supplied map
$r_k:I\to I$ satisfies the actual idempotence identity
$r_k(r_k(i))=r_k(i)$. Its representative type is

$$
                      R_k=\{i\in I:r_k(i)=i\}.
$$

Independent choices are arrays $c_k:R_k\to D_k$. A full digit array
$f_k:I\to D_k$ is compatible when
$f_k(r_k(i))=f_k(i)$ at every level and vertex. These are literal
type definitions, not abstract interfaces with an assumed cardinality.

1. `exponent_digits_compatible_iff` proves that compatibility is
   equivalent to constancy on each actual representative fiber:
   $r_k(i)=r_k(j)$ implies $f_k(i)=f_k(j)$. Idempotence supplies
   the converse.
2. `exponent_digits_restrict_expand` proves that expanding a choice
   and restricting it to the representatives recovers that choice.
   Expansion is explicitly

   $$
                    f_k(i)=c_k\bigl(r_k(i)\bigr),
   $$

   with idempotence proving that $r_k(i)$ belongs to $R_k$.
3. `exponent_digits_expand_restrict` proves the other inverse law
   for every compatible full array. Restriction reads the array at
   the actual representative itself.
4. `exponentComponentDigitsEquiv` assembles these concrete maps
   into an equivalence between the independent choices and all
   compatible full arrays. No desired equivalence is assumed.
5. `exponent_component_digits_card` derives, for finite $L,I$,

   $$
       \left|\{f:\forall k,i,\ f_k(r_k(i))=f_k(i)\}\right|
                         =\prod_{k\in L}|D_k|^{|R_k|}.
   $$

   Its proof first uses the actual equivalence, then the cardinality
   of a dependent function type and the cardinality of each function
   space. The source uses `Nat.card`; the algorithm specializes this
   identity to finite alphabets.
6. `exponent_component_fin_digits_card` specializes the literal
   alphabet to `Fin (p k)`, yielding $\prod_k p_k^{|R_k|}$.
7. `exponent_component_constant_base_card` proves the one-base
   specialization

   $$
                           p^{\sum_{k\in L}|R_k|}.
   $$

   Primality is unnecessary for this exact array count. It is used
   later by the ordinary prime-power and CRT application.

The statements allow level-dependent representative maps and digit
alphabets. The finite core does not need nested partitions. Empty
level or vertex types, empty alphabets, and the resulting zero and
empty-product cases are covered by the actual function types and
`Nat.card` conventions; no positivity premise is silently added.

## Application and scope boundary

For the ordinary sampler, a level is a pair $(p,k)$ for
$p^a\Vert M$ and $1\le k\le a$. A connected-component algorithm
selects one representative for each component of the graph whose
edges satisfy $p^k\mid d_{ij}$. Its representative map is
idempotent, and $|R_{p,k}|$ is the actual component count.
The finite theorem then gives the independent digit-array count

$$
                         \prod_{p^a\Vert M}
                              p^{\sum_{k=1}^a|R_{p,k}|}.
$$

The source does not construct these graphs, prove their nested
component property, or derive the scalar Lucas pair tests and their
orders. Those are ordinary proofs establishing this application.
Base-$p$ assembly, CRT, the equivalence with bounded exponent tuples,
the exact uniform sampling interpretation, diagonal rejection,
common-shift interpolation, and all expected bit costs also remain
ordinary. In particular, the finite source neither assumes nor
proves favorable admission to the later modular, degree, leading-
coefficient, signature, or field-component tests.

## Validation

Source SHA-256:
`4cafbfa4bc0d3eaae957ff78281e6a7a537c1ecfd337a05944b5fc1d3a626937`.
Cached check session **86125** exited **0**, checking the target and
then the unchanged registered **265-module umbrella**. The seven
`#print axioms` reports use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`. The compatibility equivalence
uses no axioms; the two inverse laws and the explicit equivalence
report only `Quot.sound`.

This was the first target check. It has no warnings or admissions.
No dependency was fetched or rebuilt, no anonymous local instance
was introduced, and no numerical observation was executed.

Durable log:
`/private/tmp/wimmelbilder-exponent-component-digits-check.log`, SHA-256
`350dcc6dbee1f03117a471775806aa1fc73724c7edc53a41eb2c7bb7e57e9a05`.
This check precedes registration in the shared umbrella.

After registration, the updated **266-module umbrella** was checked
against the already compiled sources. Session **74821** exited **0**.
The log is
/private/tmp/wimmelbilder-exponent-sampler-registered-umbrella-check.log,
SHA-256
cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef.
The source was unchanged; this check elaborated only the updated
umbrella and did not repeat the completed target check.
