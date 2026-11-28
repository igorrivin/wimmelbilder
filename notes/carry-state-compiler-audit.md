# Independent audit of the witnessed carry-state compiler

`code/check_carry_state_compiler.py` checks the source against integer
multiplication, independently transports its witnesses through binary
Gaussian elimination, and replays the complete adaptive factor trials.
The sparse large-source observations have a separate, explicitly bounded
audit described below.

## Source bijection and four-piece witnesses

The exhaustive family contains all admissible odd inputs for length
classes $(2,2),(2,3),(3,2),(3,3)$ and every available interior one-bit pin
case. Its 126 sources have 40,032 full Boolean assignments. For every
assignment the checker independently decodes $a,C_j$, reconstructs
$b_j=N_j\oplus C_{j,0}$, and compares all polynomial constraints with

$$
                 2C_{j+1}+N_j=C_j+b_ja.
$$

Every accepted assignment gives the declared proper factor pair. Every
direct integer factor pair has exactly one accepted state assignment,
reconstructed independently from
$C_j=\lfloor a(b\bmod2^j)/2^j\rfloor$. The checker also verifies all
960 cubic-row witnesses coefficientwise. Running both source choices
with all three orders gives 756 counts, each agreeing with the independently
enumerated parity. These small cases solve in affine preprocessing.

For the general witness

$$
 q=(1+L)(u_0v_0+\ell_0)+L(u_1v_1+\ell_1),
$$

385 controls cover constant forms, seven independent forms and fixed-seed
dependent affine forms. Their 770 source conversions pass 12,200 literal
assignment checks. A second reference uses the image of the seven affine
forms, rather than enumerating the ambient Boolean cube; it checks
10,512 image assignments. The disjoint source preserves the integer
indicator, while the overlapping source preserves its residue modulo two.

Sixty-six additional systems exercise affine pins, collapsed selectors
and duplicate conjunction constraints. An independent dense-column RREF
and Boolean polynomial substitution reproduce the final affine
parametrization. Across 396 counts, 558 transported certificates pass
coefficient checks and 10,152 affine-image assignments. Duplicate source
equations are retained once as conjunctions; they are not canceled by XOR.

Twelve compiler controls check variable, equation, step, product, list
and raw coefficient caps. Six source controls check source caps and dense
preflights at 2,048 and 4,096 input bits. The latter reject on variable
count before any source step or dense-mask allocation. Seven malformed
source inputs and ten malformed witnessed-count inputs are rejected.

## Complete adaptive trials

The declared family has ten inputs, two source choices and three orders.
The forty ascending/descending policies match the previous symmetric
readout; twenty `states_forward` policies are separately declared.
The new order sums surviving state variables in increasing original
index before surviving first-factor variables.

All sixty adaptive paths and 139 query records replay exactly, including
source acquisition, count traces, remaining trial caps and factor
verification. Ninety-five queries complete and forty-four cap. No cap
provides a parity. Forty distinct public query inputs have independent
integer references. Their 2,480 source witnesses are checked coefficientwise;
1,623 positive and negative state assignments compare the polynomial
system with the integer recurrence, totaling 107,734 equation evaluations.

Every recorded final RREF and available transported witness is checked
independently. The actual trial records contain 4,574 such certificates;
their affine-image checks use 176,592 assignments. Those images have
dimension at most seven, even when the original source is larger.

| Source | Order | Verified returns / 10 | Queries | Counting steps | Term products |
|---|---|---:|---:|---:|---:|
| Disjoint | Ascending | 2 | 19 | 25,224,010 | 15,514 |
| Disjoint | Descending | 6 | 40 | 16,409,597 | 13,885 |
| Disjoint | States forward | 4 | 29 | 22,652,144 | 16,363 |
| Overlapping | Ascending | 1 | 15 | 29,787,017 | 37,614 |
| Overlapping | Descending | 2 | 21 | 31,941,480 | 48,844 |
| Overlapping | States forward | 1 | 15 | 28,087,723 | 48,101 |

The matched forty-policy subset has eleven verified returns, versus
three for the previous source. Across all sixty policies there are
sixteen returns on six distinct inputs:
$1517,2257,4757,8509,17947,67591$. The largest is the 17-bit input
$67591=263\cdot257$. No factorization at 2,048 or 4,096 bits is claimed.
These fixed-family outcomes do not give a randomized success law or an
asymptotic contraction bound.

Source acquisition is recorded separately from the 154,101,971 counting
steps. The 139 source builds take 7,361,517 declared source steps and emit
9,353 rows. The independent audit retains the complete source-work
dictionaries; it does not call counting steps the total machine bit cost.

## Scope and repetition accounting

The declaration discloses one prior sanity count and two prior source
builds. The audit reproduces that count at $N=1517$, lengths $(6,6)$,
pin $a_1=1$, disjoint source and states-forward order: parity zero,
52,111 counting steps and 65 term products. Its source-build work is
reconstructed separately. It is not an extra successful factor trial.

Fourteen bounded public-readout controls cover unequal lengths, squares,
prime inputs, input caps and zero query/step budgets. They generate
fourteen arithmetic calls and independently replay fourteen. The final
checker performs 1,332 well-formed compiler invocations: 756 exhaustive-source controls,
396 transport controls, twelve cap controls, 139 declared-query replays,
28 separate readout/control calls and one sanity replay. Two preceding
local development passes performed 1,164 of those bounded local/control
calls. Audit work is separate from the public ledger of 139 declared
queries plus one prior sanity count. No earlier baseline arithmetic
trial is rerun by this checker.

## Actual large sparse-source acquisition

The separate producer traverses the complete sparse sources of the
existing 2,048- and 4,096-bit public inputs. It reports 1,048,579 and
4,194,307 rows, hashing 380,386,041 and 1,625,092,104 encoded bytes
respectively. The largest encoded row is 423 bytes. The streaming path
retains one row and $O(\alpha)$ builder forms; encoded row size is not a
measurement of process peak memory. No solution or parity is evaluated.

`code/check_carry_state_large_sources.py` binds the declarations, original
public inputs, source versions and complete producer records. It checks
the exact row, variable, cap and work-counter relations; independently
reproduces both actual first rows and both last-row hash anchors; checks
fifty expected sparse boundary/interior row identities at the real
coordinate sizes; and replays both dense preflight rejections.

This bounded independent check does **not** rerun either full stream or
independently reproduce the full stream digests and timings. Those remain
bound producer observations. The fifty expected coordinate identities are
algebraic checks, not samples extracted from a saved full stream. The
complete producer traversal and the independent bounded checks therefore
have explicitly different scopes.
