# Verified class refutations and shared conditional filters

A diagnostic status by itself is insufficient to certify an empty class.
A replayed affine contradiction has a stronger mathematical interpretation
when the class count-one row is its sole unverified premise. This is a
prospective certificate interpretation; it changes no producer or experiment.

## 1. Recover an actual value from a false assumed value

Work over $\mathbb F_2$. Let $X$ be the actual inverse-kernel coefficient
vector for the public $N$. The queried class has coefficient row $P$ and
unknown actual parity $P\cdot X$. Every other acquired row satisfies
$v_j\cdot X=r_j$, with its value independently justified.

Suppose a proof under the single extra hypothesis $P\cdot X=1$ supplies
coefficients $\alpha_0,\alpha_j$ with

$$
 \alpha_0P+\sum_j\alpha_jv_j=0,\qquad
 \alpha_0+\sum_j\alpha_jr_j=1.
$$

Pair the first equality with $X$. Subtract the second equality to obtain

$$
                      \alpha_0(P\cdot X+1)=1.
$$

In $\mathbb F_2$ this forces $\alpha_0=1$ and $P\cdot X=0$.
Thus the contradiction is a certificate of the original parity zero,
not merely a failed attempt. No actual factor is required to check the
linear combination or its coefficient on the assumed row.

If the proof uses projected coordinates, restore the exact point
corrections, or carry the actual residual kernel and corrected constants
through the same derivation. Dropping the corrections invalidates the claim.
A proof with additional unverified premises cannot automatically isolate
this one hypothesis. In particular, supplied exclusion masks need their own
proofs. The simplest application has a zero exclusion mask.

For a safe class under the distinct odd-semiprime promise, its actual
factor count is either zero or one. Its parity zero therefore proves
the smaller prime is outside the class. Without that count bound the
conclusion is parity zero, which allows a positive even count.

The existing selected-row proof DAG can retain such a contradiction.
A separate interpreter must replay the actual coefficients, constants and
primitive certificates, verify the sole-premise condition, and expose the
new original-valued zero certificate. A constructor error, resource exit,
unexplained contradiction, or post-readout inconsistency is not this proof.
The current core API does not implement an empty-class conclusion.

## 2. Pool conditional filters without pretending every class is true

Let the public disjoint length classes $A_h$ cover the smaller prime.
A class-local computation may retain $C_h\subseteq A_h$ with the
conditional certificate

$$
                         p\in A_h\ \Longrightarrow\ p\in C_h.
$$

Exactly one class premise is true, so

$$
                         p\in\bigcup_h C_h.
$$

This is a sound global candidate union. It does not assert that the
count-one premise holds simultaneously in all classes. A verified
refutation permits $C_h=\varnothing$; an inconclusive attempt keeps
the previous conditional filter. A completed small $C_h$ can be
exhaustively tested for proper divisibility. Either it supplies a
verified factor or those tests, together with its conditional certificate,
exclude that class.

Because classes are disjoint, the total mass is $M=\sum_h M_h$ and
the endpoint representation is additive. If an update selects class $h$
with probability $\pi_h$, define its conditional expected fractional
removal $\delta_h$ when $M_h>0$. The exact total mean gain is

$$
 \mathbb E\!\left[1-\frac{M'}M\mid\mathcal H\right]
       =\sum_{h:M_h>0}\pi_h\frac{M_h}{M}\,\delta_h.
$$

All quantities refer to the actual joint history and public selection rule.
This identity exposes which weighted average must be bounded; it supplies
no positive drift law. Random selection, filter acquisition and verification
costs remain charged.

One can also seek a factor without first making the whole union small:
process the separate classes under bounded schedules and return as soon as
any verified proper divisor is found. Only the true class then needs a
completion/progress theorem, while the work of every other class must still
have the stated envelope. The finite class/seed identities in
[DyadicClassVerifiedReadout](dyadic-class-verified-readout-formalization.md)
make that accounting explicit. A fast partial proof in an empty class is
useful only through its certified exclusion or its contribution to paid cost.

[HypothesisRefutationReadout](hypothesis-refutation-readout-formalization.md)
now checks the actual finite certificate deduction and a separate
unique-event bridge. It leaves the producer proof-DAG interpreter,
projected-source verification and the conditional-filter probability
argument as ordinary application work.
