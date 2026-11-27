# Retaining quadratic consequences until the worklist stops

The [implementation](../code/quadratic_saturation.py) retains newly derived
quadratic relations instead of discarding everything except affine rows.
It uses one persistent degree-three echelon basis and queues each new
low-degree basis row exactly once. On the two predeclared final charts of
the direct \(N=10403\) experiments, the retained affine rows reduce the
first-factor image to a line. The unchanged 16-candidate readout checks
\((101,103)\) and \((103,101)\) in both cases.

The saturation statuses must be distinguished. The canonical presentation
exhausts its queue and reaches the specified fixed point. Tree seed 0 hits
the predeclared 20-million-XOR limit; its already derived affine rows still
suffice for the separate checked readout. The capped run is not relabeled
as a completed saturation.

## 1. The operator and the finite worklist

Work in the Boolean algebra
\[
 \mathcal B_v=\mathbb F_2[z_1,\ldots,z_v]/(z_i^2-z_i),
\]
with its degree filtration \(F_0\subseteq F_1\subseteq F_2\subseteq F_3\).
For a subspace \(R\subseteq F_2\), define
\[
             L(R)=\left(R+\sum_{i=1}^v z_iR\right)\cap F_2.       \tag{1}
\]
The operator is monotone and inflationary. Its least fixed point containing
an initial subspace exists and is reached by repeated applications, with at
most \(\dim F_2\) strict rank increases. No completeness claim about the
original Boolean solution set follows from this finite dimension bound.

The input space in the generic API is the span of the normalized supplied
degree-at-most-two generators. The two actual inputs contain only
quadratic generators, so this initial space is exactly their \(M_2\).

The worklist avoids rebuilding a full matrix at every application of (1):

1. Use the entire monomial universe \(F_3\), ordered by degree and then
   numeric monomial mask. Insert the supplied generators by descending-pivot
   Gaussian elimination.
2. Never modify an old basis row. Whenever an inserted row has leading
   degree at most two, enqueue its immutable basis ID.
3. For each queued row \(q\), insert all \(v\) products \(z_iq\), with
   Boolean reduction. A product whose reduction has a new low pivot is
   also enqueued. Mark a queue item processed only after all its variable
   multiples have been processed.
4. Report completed saturation only after the queue is empty.

Let \(S\subseteq F_3\) be the space currently spanned by all stored rows.
Degree-ordered distinct pivots imply that its low-pivot rows are a basis of
\(S\cap F_2\). In particular, a cubic source that reduces to a quadratic or
affine row is retained and queued. No degree-four source polynomial is
generated.

At termination, let \(R=S\cap F_2\). Every variable multiple of every basis
row of \(R\) has been inserted, hence
\[
                         L(R)\subseteq S\cap F_2=R.
\]
Inflationarity gives equality. For minimality, take any \(L\)-stable
\(U\subseteq F_2\) containing the input generators. Inductively,
\[
                         S\subseteq U+\sum_i z_iU.
\]
Every newly inserted low row therefore belongs to
\(L(U)=U\), so processing its variable multiples preserves the invariant.
The final \(R\) is contained in every such \(U\). Thus the completed
worklist computes exactly the least fixed point of (1).

## 2. What this strengthens, and what it does not

For an affine selector \(\ell\), the common quadratic branch space is
\[
 Q_\ell=(R+\ell F_1)\cap(R+(\ell+1)F_1).
\]
Writing a common row as
\(q=r_0+\ell h_0=r_1+(\ell+1)h_1\) gives
\[
                         q=r_0+\ell(r_0+r_1),
\]
so \(Q_\ell\subseteq L(R)\) for every affine selector. The
[one-pass cubic note](cubic-affine-quotient.md) gives the fuller filtered
divisibility statement and explains why no converse is assumed.

The earlier procedure kept only common affine rows. This procedure keeps
all common quadratic information available through (1), including collective
cubic cancellations, and then uses the new quadratic space in later
products. Retaining those rows changes the inference space; it is not merely
a cache for an unchanged selector catalogue.

The precise scope remains the operator (1). Cubic rows are stored for
elimination but are not themselves multiplied, even in special cases where
such a product would remain cubic. The result is not claimed to be the
strongest conceivable inference system using degree-at-most-three rows.
Nor is a completed \(L\)-fixed point asserted to determine all solutions.

## 3. Work, storage and the new declared caps

Write
\[
 C_2=1+v+\binom v2,\qquad
 C_3=1+v+\binom v2+\binom v3.
\]
At most \(C_2\) low rows can ever enter the queue, and at most \(C_3\)
independent rows can enter the persistent basis. For \(g\) supplied
nonzero generators there are at most
\[
                             g+vC_2                              \tag{2}
\]
source insertions. This bound includes every variable multiple, not just
successful pivots. A simple dense implementation consequently has
polynomial cost; for example, the elimination and bitset-certificate work
is bounded by \(O((g+vC_2)C_3^2)\) bit operations, with polynomial source
construction and index work in addition. This is a potentially large
polynomial, not an assertion of an efficient factor algorithm for arbitrary
bit lengths.

The full cubic universe is essential. The active columns of the initial
one-pass calculation are not a closed universe once newly derived rows
are multiplied. No such initial-support restriction is used here.

Before either actual run, the following per-system caps were fixed:

| Quantity | Cap |
|---|---:|
| Variables | 43 |
| Full degree-three columns | 13,288 |
| Source insertions | 50,000 |
| Input and product term visits combined | 10,000,000 |
| Coefficient and proof-bitset XORs combined | 20,000,000 |
| Charged coefficient/proof/construction bit work | \(10^{12}\) |
| Logical matrix, proof, source, queue and trace payload | 500,000,000 bits |

These are explicit new bounds. The earlier degree-two and one-pass
experiments remain unchanged, including their capped outcomes. The
500-million-bit bound was declared before execution; it replaces the
initial planning suggestion of 250 million bits so that coefficient rows
and prior-ID proof bitsets both fit in the full \(v=43\) universe. There is
no sparse-proof-edge cap that could be raised after an unfavorable outcome.

The source preflights the full basis and certificate payload, column/index
labels, normalized inputs, queue and attempt metadata, pending rows, and
low-degree output. It also checks dynamic growth. Coefficient and proof
XORs have separate counters but share the same XOR and bit-work limits.
Every attempt, including a source that reduces to zero, contributes work.
An interrupted attempt remains explicitly recorded.

The storage figures are logical payload bounds, not measured Python RSS.
Interpreter objects, encoding details and output formatting have their
own overhead. The proof JSON is streamed through gzip rather than first
materialized as a second large uncompressed string. Previous public
acquisition records and completed diagnostic outputs remain separately
retained; a per-system working bound is not a claim that all historical
artifacts occupy that space together.

## 4. Factor-independent proof certificates

Each successful insertion receives an increasing basis ID. Its record
contains:

- an initial-generator index, or a variable and a strictly earlier low-row
  ID whose product was the source;
- a bitset of strictly earlier basis IDs XORed during reduction;
- the resulting pivot, leading degree, and row hash.

The hash is SHA-256 of the row encoded as exactly
\(\lceil C_3/8\rceil\) little-endian bytes. A verifier reconstructs the
source polynomial, applies the indicated earlier rows, and checks its
pivot and hash. These acyclic local rules prove that every retained row
vanishes on every original residual solution. The proof does not rely on
evaluating the rows at already known factors.

This is a compact derivation DAG. Expanding it into a flat certificate in
the initial generators could increase degree and size. No uniform
degree-three certificate in the original multiplication variables is
claimed. All retained low rows are serialized explicitly. High cubic rows
can be reconstructed from the proof records and are not serialized a
second time.

The separate [proof sidecar](../code/results/quadratic-saturation-proofs.json.gz)
contains successful derivations, all completed attempt outcomes and the
interrupted attempt, if any. Its digest is bound by the
[result file](../code/results/quadratic-saturation-checks.json). Soundness
of the row derivations and completeness of a fixed point are different
checks: a full fixed-point verifier additionally reduces every variable
multiple of every final low basis row against the final cubic basis. The
capped tree-0 record does not claim that this final stability check passes.

## 5. Declared arithmetic outcomes

Only the two frozen final charts from the batched direct \(N=10403\)
experiment are used. Their variable counts are 35 and 43, and both have
projected first-factor rank five. The driver binds the frozen source and
artifact hashes, rebuilds the residual equations from the immutable public
original circuit and retained chart, and records the full prior public
acquisition work. No factor is passed to saturation or readout.

| Quantity | Canonical LIFO | Tree seed 0 |
|---|---:|---:|
| Initial variables | 35 | 43 |
| Full cubic columns | 7,176 | 13,288 |
| Final stored cubic rank | 7,174 | 13,207 |
| Retained quadratic rank | 629 | 945 |
| Retained affine rank | 34 | 42 |
| Fully processed low rows | 629 of 629 | 783 of 945 |
| Source insertions | 22,061 | 33,753 |
| Product term visits | 899,155 | 717,534 |
| Combined coefficient/proof XORs | 18,203,743 | 20,000,000 |
| Charged bit work | 92,718,635,788 | 183,572,479,065 |
| Saturation status | queue exhausted | XOR cap |

The conservative logical preflights are 143,012,466 and 396,414,809 bits.
The corresponding peak ledger values are 142,983,762 and 394,262,153.
The proof sidecar is 2,920,842 compressed bytes. An accounting correction
after the first run increased the metadata reservation from eight counter
widths to the actual saved counter count plus allowance. Repeating the
same declared suite changed only these conservative storage figures:
all arithmetic, operation counters and the tree-0 XOR-cap outcome were
checked identical. No input, cap or inference rule was changed.

For each run, a separate affine-only elimination uses its already retained
sound affine rows. It does not run another cubic or quadratic inference
pass. The original-variable chart is composed through the existing
anchors, while all retained quadratic rows remain saved in their source
coordinates. The resulting full affine chart and first-factor image both
have dimension one.

The unchanged 16-candidate projected readout therefore examines two first
factors, performs two divisions and verifies the original circuit. It
returns exactly
\[
                             (101,103),\quad(103,101).
\]
The final affine-elimination ledgers are 489 and 638 XORs, 253 and 491
polynomial term operations, and 3,871 and 6,804 selected operand bits. Each
readout separately records two candidate divisions, 266 circuit-gate
evaluations and 882 original-equation term checks. These costs are
additional to saturation and prior acquisition.

On tree 0, this successful checked readout does not erase the saturation
cap: the stored status is still `resource_limit`, with reason `xors` and
an unfinished queue. Sound partial consequences can suffice for a verified
factor even when the stronger requested fixed-point computation has not
completed.

The prior acquisition costs remain separately present: 15 and 10 phase
calls, 4,474 and 3,237 generated rows, and 35,727,280 and 29,996,457 selected
bits, together with the other original counters and circuit-building work.
The residual rebuild is charged again at this stage. Literal factor
assignments appear only in after-result diagnostics of retained rows and
charts; they are not an acquisition oracle.

## 6. Bounded checks and scope

Four fixed small systems compare the persistent worklist with an independent
implementation that rebuilds \(R+\sum_i z_iR\), intersects with \(F_2\),
and repeats until the rank stops increasing. They also check every retained
quadratic against all literal solutions. Seven resource controls exercise
the explicit caps without reporting a completed fixed point.

Run the declared suite with:

    python3 code/quadratic_saturation.py \
      --output code/results/quadratic-saturation-checks.json \
      --proof-output code/results/quadratic-saturation-proofs.json.gz

The generic interface is `saturate_quadratics(variables, equations, caps)`.
Its result separates retained rows, queue progress, saturation status and
proof trace. The arithmetic wrapper adds public-chart provenance and a
separately bounded affine readout.

This stage supplies a finite polynomial-size inference process, explicit
certificates, and two successful bounded arithmetic continuations. It does
not prove that the least fixed point of (1) always isolates the genuine
factor assignments, that its degree suffices uniformly, or that the chosen
caps admit arbitrary inputs. Those acquisition and completeness questions
remain distinct from the worklist's finite rank and cost bounds.
