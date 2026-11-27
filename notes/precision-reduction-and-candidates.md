# Precision reduction: candidate coverage and the plain module rule

Torsion prevents interpreting a higher-precision quotient as an exact
Boolean solution count. It does **not** by itself prevent polynomial
candidate acquisition: module flatness modulo a power of two is equivalent
to flatness after coefficient reduction modulo two. The field repair and
candidate readout can then be used, followed by the original checks.

For the compact carry presentation, however, a more specific limitation
applies. Its reduced equations permit every odd, leading-pinned operand
pair. Plain quadratic module saturation cannot add a reduced boundary
constraint that excludes any of those pairs. This rules out the proposed
modulo-two flatness or small-affine-rank readout from that rule on long
factor classes. It does not exclude additional valuation, division, range
or higher-precision inference. These are ordinary proofs, with the
nilpotent scalar-action step separately checked in
[NilpotentFlatness.lean](../formalization/Wimmelbilder/NilpotentFlatness.lean).
No new numerical experiment or inference implementation is claimed.

## 1. Module flatness is equivalent to reduced field flatness

Let \(A=\mathbb Z/2^e\mathbb Z\), \(e\ge1\), and let
\(\mathcal B_A=A[x_1,\ldots,x_V]/(x_i^2-x_i)\). Write \(F_d^A\)
for the degree-at-most-\(d\) submodule. Squarefree monomials give a free
basis, so coefficient reduction induces a surjection
\[
 \pi:F_d^A\longrightarrow F_d^{\mathbb F_2},
                  \qquad\ker\pi=2F_d^A.                          \tag{1}
\]
For \(R\subseteq F_2^A\), put \(\overline R=\pi(R)\).
Module flatness means surjectivity of the natural affine quotient map,
equivalently
\[
                         F_2^A=R+F_1^A.                          \tag{2}
\]
There is no field-dimension interpretation implicit in (2).

Reducing (2) gives field flatness
\[
               F_2^{\mathbb F_2}=\overline R+F_1^{\mathbb F_2}.
                                                                    \tag{3}
\]
Conversely, (3) and (1) give \(F_2^A=R+F_1^A+2F_2^A\). For the
module \(M=F_2^A/(R+F_1^A)\), this says \(M=2M\). Repeating it
\(e\) times yields \(M=2^eM=0\), proving (2). Thus
\[
                 \boxed{\text{module flatness}\iff
                         \text{reduced field flatness}.}          \tag{4}
\]
No freeness of \(M\), quotient section over \(A\), or assumption that
all pivots are units is needed for this implication.
The checked theorem `nilpotent_surjective_smul_eq_zero` proves the
abstract step that a surjective scalar action with zero power forces
every module element to be zero. The identification of the quotient and
the reduction map in (1)–(4) remains the ordinary argument above.

## 2. Flatness supplies candidates, with final exact rechecking

Every Boolean point solving equations modulo \(2^e\) also solves their
coefficient reductions modulo two. If \(R\) is module-flat, apply
[field flat repair](flat-quotient-completion.md) to \(\overline R\).
It yields its exact field saturation and at most \(V+1\) Boolean zeros,
acquired by polynomial joint eigenspace splitting. These are a superset
of the higher-precision solutions.

Check each candidate against the original equations modulo \(2^e\),
including any required Boolean pins, or perform the specified proper-
divisor and class checks for direct factoring. If \(R\) contains the
original equations and is sound on all their solutions, this acquires
exactly their solution set after rechecking. Thus even an exact count is
available by counting the checked list. What fails is the **unfiltered
quotient-dimension formula**, not this candidate algorithm.

The construction charges the input/basis acquisition, coefficient
reduction, field flatness test and repair, candidate output, and every
original higher-precision evaluation. With polynomial input size and
precision, those costs are polynomial. This remains conditional on
acquiring flatness; a finite module-chain bound alone does not prove it.

For example, \(R=\langle2x\rangle\) in
\(\mathbb Z/4[x]/(x^2-x)\) is flat and stable, with only the genuine
Boolean solution zero. Its module quotient is
\(\mathbb Z/4\oplus\mathbb Z/2\); the torsion component cannot be
interpreted as a second genuine solution. But \(\overline R=0\) in
one Boolean variable is field-flat. The field readout gives candidates
\(0,1\), and the original equation rejects one. No torsion-free premise
is necessary for this overapproximation-and-recheck route.

The same proof applies to a module of quadratic boundary relations on
\(\alpha\) observed bits: module boundary flatness gives at most
\(\alpha+1\) candidates containing every true factor vector. Reduction
need not commute with taking an ambient preimage; one reduces the
**actually acquired** boundary submodule and uses (4) on it.

## 3. Plain module saturation is dominated after reduction

Define
\[
 L_A(R)=\left(R+\sum_i x_iR\right)\cap F_2^A,
 \qquad
 L_2(S)=\left(S+\sum_i x_iS\right)\cap F_2^{\mathbb F_2}.
\]
Every row in the first intersection has a representation as a sum of
retained rows and coordinate multiples. Reducing that representation
preserves multiplication and sums, and a quadratic row remains quadratic.
Therefore
\[
                        \pi(L_A(R))\subseteq L_2(\pi R).           \tag{5}
\]
Equality is not asserted: reduction need not commute with intersection.
By induction, monotonicity and the field least-fixed-point property,
\[
             \pi\bigl(\operatorname{sat}_{L_A}(R_0)\bigr)
                   \subseteq \operatorname{sat}_{L_2}(\pi R_0).   \tag{6}
\]
This also covers sound partial applications of the stated linear module
rule. It does not cover division of a row by a nonunit, precision changes,
or domain/range deductions; those are additional inference operations.

## 4. The compact carry equations retain the full operand cube modulo two

For the [actual compact compiler](carry-column-system.md), let
\(\alpha,\beta\ge2\), \(L=\alpha+\beta\),
\(b=\lceil\log_2\min(\alpha,\beta)\rceil\ge1\), and
\(A=\mathbb Z/2^{b+1}\mathbb Z\). The equations are
\[
 S_k+c_k=N_k+2c_{k+1},\quad
 S_k=\sum_{i+j=k}x_i y_j,\quad
 c_k=\sum_{t=0}^{b-1}2^t z_{k,t},\quad c_0=c_L=0.                  \tag{7}
\]
The operand leading and low bits are pinned to one, and \(N\) is odd.
Take **any** operand pair satisfying those four pins, without assuming
its integer product equals \(N\). It extends to a solution of all
reduced equations:

- At \(k=0\), \(S_0=x_0y_0=1=N_0\).
- For each \(1\le k<L\), set \(z_{k,0}=N_k+S_k\) in
  \(\mathbb F_2\).
- Choose all \(z_{k,t}\), \(t\ge1\), arbitrarily. Their coefficients
  and all outgoing-carry coefficients vanish after reduction.

There is no missing top constraint. At \(k=L-1=\alpha+\beta-1\),
the partial-product sum is empty, so \(S_{L-1}=0\), and the existing
incoming bit is simply \(z_{L-1,0}=N_{L-1}\). The endpoint
\(c_L=0\) contributes only to the already vanished outgoing term.
This verifies the complete reduced system, not a truncated prefix.

Consequently its first-factor projection is the whole pinned cube
\[
 C=\{x\in\mathbb F_2^\alpha:x_0=x_{\alpha-1}=1\},
                  \qquad r=\alpha-2.                             \tag{8}
\]
By (6), every reduced consequence of plain module saturation still
vanishes on all these extended assignments.

## 5. Exact boundary defect and the scoped obstruction

Let \(R_A\) be any retained low module obtained by the stated rule from
(7) and the pins. Let \(B_A\) be its quadratic preimage on the first
factor coordinates, and put \(\overline B_A=\pi(B_A)\).
Every row in \(\overline B_A\) vanishes on \(C\), while the two
original boundary pins are retained. Thus its affine zero set has rank
exactly \(r\). No reduced affine consequence can remove one of the
\(2^r\) candidates.

Restriction to the \(r\) free coordinates maps boundary polynomials of
degree at most two onto the full Boolean space of dimension
\(1+r+\binom r2\). The kernel is the low ideal of the two pins, generated
by their affine equations and their coordinate multiples. Because
\(\overline B_A\) is contained in this kernel and its affine part is
exactly the pin space,
\[
 \dim(F_2/\overline B_A)
       -\dim(F_1/(\overline B_A\cap F_1))\ \ge\ \binom r2.         \tag{9}
\]
At the module least fixed point, every quadratic multiple of each pin is
retained. Their boundary images fill that kernel, so equality holds in
(9). Equality also holds at any earlier stage where those pin multiples
are already available. A partial stage can have a larger defect.

For \(r\ge2\), (9) rules out reduced boundary flatness and hence module
boundary flatness by (4). On balanced length classes, \(r=\Theta(n)\),
so its reduced affine rank is not logarithmic in the input bit length.
These are precise exclusions for
**plain module \(L\) plus a modulo-two flatness or affine-projection
readout of this compact carry presentation**. They do not rule out useful
nonunit congruences interpreted by additional methods, another polynomial
presentation, or factoring in general.

There is a concrete sound operation outside this restriction. Suppose a
nonzero retained row modulo \(2^e\) has every coefficient divisible by
\(2^a\), with \(0\le a<e\). Dividing its coefficients by \(2^a\)
gives a valid congruence modulo \(2^{e-a}\), independent of the chosen
integer coefficient lifts. If \(a\) is the exact coefficient valuation,
reducing that divided row modulo two gives a nonzero primitive constraint.
For example, \(2x=0\pmod4\) yields \(x=0\pmod2\). This primitive
readout is not the direct reduction used in (5), so that containment does
not bound it. Division with its reduced precision is sound; asserting
the divided equation at the original precision would require another
argument.

The next mixed-precision proposal must specify how such operations are
acquired and combined, and charge their precision, representation and
Boolean readout. Merely replacing field elimination by module elimination
and citing the \((b+1)\dim F_2\) chain bound does not supply that complete
construction or an arithmetic acquisition rate. No implementation or
uniform progress theorem for the valuation-aware extension is asserted.
