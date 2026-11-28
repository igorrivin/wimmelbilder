# Random balanced carry trees: independent audit

The audit passes the exact finite rejection law, occurrence-based
planning, private ownership, and protected-boundary identities. All 160
declared public trials replay exactly against the frozen source. Seventeen
return verified factors and 143 reach an ordinary work cap. No declared
trial exhausts the finite proposal allowance. These are outcomes of four
fixed seeds, not an estimate of a general success probability.

The self-contained checker is `code/check_random_balanced_carry_tree.py`.
Running it without options performs both the local controls and the public
replay:

```sh
python3 code/check_random_balanced_carry_tree.py
```

The completed local record is
`code/results/random-balanced-carry-local-audit.json`. To reuse it without
repeating its controls, supply its absolute path:

```sh
python3 code/check_random_balanced_carry_tree.py \
  --local-record "$PWD/code/results/random-balanced-carry-local-audit.json"
```

That mode checks the saved auditor and dependency hashes before reuse.
The final record is `code/results/random-balanced-carry-audit.json`; the
separate development ledger discloses all additional audit invocations.
The preceding midpoint experiment is bound and compared, never rerun.

## The finite random law

At interval length $m$, the admitted relative cuts are the inclusive
integers from $\lceil m/3\rceil$ to $\lfloor2m/3\rfloor$. Write their
number as $K$, and put $b=\lceil\log_2K\rceil$. For ideal independent
uniform proposal bits, the rejection probability is

$$
q=\frac{2^b-K}{2^b}.
$$

With at most $J$ proposals, every admitted label has exactly probability
$(1-q^J)/K$, and the proposal-limit outcome has probability $q^J$.
The labels are therefore uniform conditional on this local sampler
succeeding. The implementation treats $K=1$ separately and consumes no
proposal or random bit.

The auditor enumerates 769 complete finite proposal streams, spanning
$K=1,\ldots,5$ and $J=1,2,3$, and checks the exact label and cap masses.
Separate rational checks cover $K\le32$ and $J\le8$. The admissible range,
rounding-sensitive count, and child-size bound are checked through
$m=256$.

The fixed allowance is

$$
J=\left\lceil\log_2(4\max(1,I-1))\right\rceil,
$$

where $I$ is the acquired residual leaf count. With ideal bits, a union
bound over at most $I-1$ cuts gives a proposal-cap probability at most
$1/4$ for one class tree. Arithmetic caps are separate. This is neither
a whole-driver bound across multiple classes nor a claim that the four
fixed Python seeds are IID samples. Conditioning on completion of the
entire tree can bias its shape.

## Occurrences, tree ownership, and literal boundaries

There are 4,344 seeded plan controls: all one-variable occurrence patterns
on up to eight leaves, both protected/private choices and four seeds,
plus 256 plans with gaps in the live coordinate labels. Independent
preorder construction follows a separate seeded proposal sequence.
It reconstructs every interval, child cut, and private owner's minimal
containing interval. Unused private variables belong to the root; absent
protected variables remain in the boundary domain.

For each reached interval, the auditor enumerates its actual occurrences
and every admissible cut. The exact crossing count is checked against
the recorded numerator and denominator, with separate private and
protected contributions. The plan suite checks 26,444 such expectations
and their realized crossing counts. Another 11,260 direct local-statistic
cases exhaust one-variable patterns and their interior intervals.
An explicit gap case has occurrences on both sides of an interval and
none inside: its local contribution is zero, while clipping the global
span would incorrectly make it cross every admissible cut.

The compiler is tested on fifty systems under both source policies, both
source orders, and all four seeds: 800 full-boundary contractions. These
include six independently built small carry systems, thirty-two generic
witnessed systems, and twelve named regressions. All complete correctly.
The independent literal reference checks 3,696 chart assignments, 2,480
words outside the chart image, and 10,688 restrictions on at most two
protected bits.

Every completed local node is also compared with the original equations
restricted to its source interval and summed over exactly its subtree
private coordinates. That gives 196,064 node assignments and 176,824 node
boundary values. Independent row algebra reconstructs 3,700 completed
nodes, 1,516 joins/interfaces, and 960 private projections. No previously
run midpoint suite is repeated.

## Acquired profiles and partial work

The row-algebra reference from the frozen midpoint audit is reused; its
implementation and prior record are bound by hashes. New planning is
checked independently. At each completed join the auditor reconstructs
the candidate pairs, consistency tests, rank/overlap histograms, compressed
list, private sums, and exact profiles

$$
\Phi=\sum_i2^{R-r_i},\qquad R=\max_i r_i.
$$

It checks both recorded ratios, $T_{\rm out}/(T_A+T_B)$ and
$\Phi_{\rm out}/(\Phi_A+\Phi_B)$, and the acquired interface bound on the
raw product profile. The actual shared coefficient scope must be contained
in the shared leaf-incidence scope at the chosen cut. Protected padding
is not silently included in this coefficient statistic. No additive
growth recurrence is assumed.

All 787 step allowances below one complete pipeline run are tested. Five
other resource limits and ten malformed calls are checked separately.
The partial-plan tests cover occurrence acquisition, interval creation,
local statistics, sampling, realized crossings, ownership, and boundary
domains. Twenty additional sampler charge-prefix controls check the
distinction between an attempted charge and an actual draw. A forced
six-leaf planner exhausts all five allowed proposals and preserves those
five rejections without constructing children.

Every capped contraction exports no boundary. An unfinished occurrence
entry may precede its charged accumulator update; an attempted proposal
may precede its actual RNG call. The audit validates these partial states,
rather than completing them silently. The ledger's actual proposal and
bit counts equal the recorded draws exactly.

The current unfinished contraction event retains acquired data separately
from completed nodes. The auditor reconstructs every published partial
product-histogram prefix, including inconsistent candidate pairs. A cap
inside a product can increment its attempted counter before that product
appears in the completed prefix. These records are paid partial work,
not completed boundary answers.

## Public replay

The declaration fixes ten public inputs, two source policies, two source
orders, and seeds $0,1,2,3$. Every class resets `random.Random(seed)`.
The source, class, and trial resource limits match the midpoint baseline.
All 160 trials acquire one class each. The independent replay reproduces
every source build, contraction, requested moment, decision, status, and
operation counter exactly.

The seventeen completed boundaries and all their moment readouts agree
at every factor word with independent integer references. Ten references
use 17,888 divisions. Their known factors are audit data, never compiler
inputs. All capped calls have no boundary and request no moment readout.

The public records contain 4,742 completed nodes, including 2,183 joins
and 563 published private projections. Independent algebra checks all
5,005 nonparallel merge certificates: 1,487 nested and 3,518 intersecting.
Source transport is verified for 11,504 acquired certificates and 505,088
witness-image assignments. The 127 unfinished contraction events are
checked too. Completed and partial product records account for 100,667
finished candidate-pair calculations; ten further attempted products cap
before entering those records.

The random ledgers contain 8,015 created cuts. Of these, 8,007 have complete
local-incidence and realized-crossing statistics. There are 3,733 accepted
random cuts, 4,274 forced cuts, 4,473 actual proposals, 740 rejected
proposals, and 9,507 actual random bits. Sixteen plans are incomplete:
eight cap during occurrence acquisition and eight during local-statistic
acquisition. No missing statistic is filled in after a cap.

| Policy | Verified returns | Contraction steps | Moment steps |
| --- | ---: | ---: | ---: |
| Disjoint, ascending | 6/40 | 109,840,061 | 1,824 |
| Disjoint, descending | 6/40 | 109,595,093 | 1,824 |
| Overlap, ascending | 3/40 | 114,544,959 | 867 |
| Overlap, descending | 2/40 | 115,979,903 | 578 |

The successful distinct inputs remain $1517$ and $2257$; the largest has
twelve bits. Relative to each seed's corresponding midpoint policy,
there are two gained returns and five lost returns. The gains are the
ascending disjoint policy for $2257$, seeds one and three. At least one
seed completes six of the forty input/source/order policies, versus five
midpoint policies. This comparison reuses the saved baseline outcomes;
it does not rerun that baseline or identify a successful seed for free.

The total is 449,960,016 contraction steps, 5,093 moment steps, and 100,677
attempted term products. The 160 source builds separately require
15,516,384 source steps. The 143 caps comprise 115 joins, sixteen planning
stages, eleven private projections, and one interface acquisition. These
are the implementation's declared arithmetic and bit-work proxies, not
physical memory measurements or worst-case dictionary guarantees.

The largest completed term ratio is $105/26$, at $N=4757$, descending
disjoint source, seed one, interval $[15,22)$. The largest profile ratio is
$1579/89$, at $N=2257$, ascending overlap source, seed zero, interval
$[8,15)$. The largest completed output has 128 terms; the largest profile
is 1,883 and the largest rank spread is eight. Neither maxima nor averages
over four fixed seeds establish the required uniform conditional growth
bound. Local incidence and the full acquired representation remain
distinct quantities.

Four separate public branch controls pass. For $N=51$, three empty
classes precede a first-moment return of $3$; for $N=15$, the second class
returns $3$. The square $49$ returns $7$ without acquisition, and
$2^{33}+1$ reaches the input-size preflight without acquisition. All six
acquired branch classes are independently replayed. They are outside
the declared 160-trial comparison.

## Additional audit work

The predeclaration clearance is preserved in
`code/results/random-balanced-carry-precheck.json`. It ran the finite
sampler controls, sixteen seeded ownership plans, and sixteen complete
literal contractions. The later local audit is a separate recorded pass;
the final public replay reuses its exact hash-bound result. Producer
development work and its declared 160 trials remain separate from these
auditor calls.

One invocation supplied a relative path to the cached-local option. The
inherited binding helper rejected that path before any replay arithmetic.
The invocation with an absolute path reused the same local record and
unchanged auditor source. This operational failure did not discard or
repeat a public trial.

Across the precheck, completed local audit, and public replay there are
1,781 ordinary contraction calls, ten malformed calls, 178 source builds,
twenty-nine moment readouts, and four public factor-driver calls. Direct
sampler, planner, and incidence-helper controls are separately counted in
the development ledger; nested calls are not misreported as additional
public trials. No producer source changed after declaration, and no
previous experiment or large-domain control was rerun.
