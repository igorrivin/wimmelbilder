# Reading a class value from a verified affine refutation

[HypothesisRefutationReadout.lean](../formalization/Wimmelbilder/HypothesisRefutationReadout.lean)
checks a finite binary certificate with one distinguished, unvalidated
count-one hypothesis. It uses the actual coefficient/value pairs and affine
residual map from
[SparseMomentAffineReadout](sparse-moment-affine-readout-formalization.md).
No experimental status is treated as a certificate.

## Actual certificate and its deduction

Let $x$ be an actual finite coefficient assignment, $P$ the distinguished
query row, and $(A_j,r_j)$ the independently valid rows:
$A_j\cdot x=r_j$. The source defines the finite augmented combination

$$
 R=\alpha(P,1)+\sum_{j\in J}\lambda_j(A_j,r_j)
                    \quad\text{over }\mathbb F_2.
$$

It derives both coordinates of $R$ from this definition. The certificate
hypotheses are the actual coefficient equalities

$$
 \alpha P(v)+\sum_{j\in J}\lambda_j A_j(v)=0
       \quad\text{for every coordinate }v,
 \qquad \alpha+\sum_{j\in J}\lambda_jr_j=1.
$$

Thus $R=(0,1)$. Applying the actual affine residual to the finite
combination, every independently valid row has residual zero, so

$$
             \alpha(P\cdot x-1)=-1.
$$

This scalar equality is derived, not assumed. The two binary possibilities
for $\alpha$ now force $\alpha=1$ and $P\cdot x=0$. In particular, a
purported refutation using the distinguished hypothesis with coefficient
zero cannot meet these premises.

## An actual unique event, not parity alone

The next statements instantiate a class mask as an actual zero/one indicator.
If an event has exactly one point, its indicator vector is proved equal to
the existing one-hot vector. The derived class pairing zero then excludes
that point and proves that the finite intersection of event and class is
empty.

The final statement allows the coefficient space and the event domain to be
different. Its explicit bridge identifies the original query value
$P\cdot x$ with the class/event indicator pairing on that separate domain.
Thus the actual inverse-kernel coefficient assignment need not itself be
one-hot. For a safe factor class, proving the bridge and uniqueness of the
smaller proper factor is an ordinary arithmetic obligation. Without such
uniqueness, a zero binary class count would imply only even parity, not
emptiness.

## Scope

There are seven checked finite statements. No claim that the distinguished
count-one hypothesis is true is used. Every other row must be valid on the
same actual assignment. Additional unverified premises, including unsupported
exclusions, prevent attributing a contradiction solely to the class claim.

In the intended application, the full inverse-kernel assignment exists
without being computed explicitly. Original root, margin, range-zero,
transport and point values need independently valid certificates. Projected
rows require their exact point corrections. Expanding a producer's proof DAG
into this finite combination, verifying all its source rows and extracting
the distinguished coefficient are not implemented or formalized here.
An opaque inconsistency status is insufficient. A separate semantic one-hot
inconsistency without an affine contradiction needs its own justification.

The module does not change any producer, checker, declaration or result.
It does not construct a public class classifier or prove its completion,
acquisition cost or success probability. The useful conclusion is the value
of an original query from a verified refutation; the arithmetic empty-class
interpretation retains its explicit unique-event bridge.

## Validation

The final target and then-current registered umbrella passed in session
91838, exit 0, using pinned Lean 4.35.0, the existing package cache and the
derivative overlay. All seven declarations report only `propext`,
`Classical.choice` and `Quot.sound`; there were no warnings or fresh
dependency builds. The first target passed with one style warning; that
warning was removed and the explicit separate-event-domain corollary was
then added. The checker selected `MODULES=('HypothesisRefutationReadout',)`.
No registry source or numerical experiment was changed or executed.

Root subsequently registered this as module 182 and checked the integrated
umbrella with `MODULES=()` in session 3802, exit 0. This integration check
used the already checked target artifact; it did not recompile every module.
Independent review passed the actual certificate algebra and the separate
unique-event bridge.
