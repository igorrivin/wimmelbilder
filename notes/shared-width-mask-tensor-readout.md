# One inverse kernel and a compact shared tensor basis

All supplied dyadic widths can be represented inside one top-width inverse
kernel without expanding periodic masks into ordinary intervals. Exact
compact-mask evaluations then acquire a candidate shared binary basis.
With explicitly bounded probability, that basis preserves every functional
dependency, so ordinary binary matrix elimination acquires the complete
span of a specified finite family of root identities across all widths.

This is an ordinary construction and cost proof, not an implementation or
numerical result. The mask evaluator is proved in
[modular-mask-generating-functions.md](modular-mask-generating-functions.md),
with explicit field acquisition in
[explicit-binary-field-polynomials.md](explicit-binary-field-polynomials.md).
Readability by the acquired identity family remains a separate condition.

## 1. Lift a lower-width query without repeating its source

Put $M=2^k$, $P=M/2$, and fix any odd top numerator $N$. Write $U_M$
for the odd residues represented in $[0,M)$. For binary functions $F,G$
on $U_M$, define

$$
 K_M(N;F,G)=\sum_{a\in U_M} F(a)G(Na^{-1}\bmod M)\pmod2.
$$

Consider a supplied lower width $m=2^\ell$, $1\le\ell\le k$, an odd
numerator $N_\ell$, and masks $A,B\subseteq U_m$. Set

$$
 \gamma=N_\ell N^{-1}\pmod m.
$$

Embed $A$ **literally** in $U_M$: only its original representatives below
$m$ belong to $\widehat A$. This is not a periodic lift of $A$. Set

$$
 \widehat B(b)=[\gamma b\bmod m\in B].
$$

Then

$$
 \boxed{K_m(N_\ell;A,B)=K_M(N;\widehat A,\widehat B).}
$$

Indeed each $a\in A$ is still a unit modulo $M$ and has exactly one top
partner $b=Na^{-1}\bmod M$. Reducing that partner modulo $m$ gives
$\gamma b=N_\ell a^{-1}\pmod m$. Thus the target membership agrees,
and no additional source representative is counted. This is a bijection
of counted points, so the equality holds for integer counts as well as
parity. The dyadic assumption matters: a unit modulo an arbitrary divisor
of a general modulus need not be a unit of the larger modulus.

Use odd indices $u$ for physical residues $2u+1$. If the original masks
are intervals in $[0,m/2)$, the two lifted features are

$$
 [u\in A],\qquad
 \left[\gamma u+\frac{\gamma-1}{2}\pmod {m/2}\in B\right].
$$

The first is an ordinary interval in the top domain $[0,P)$; it can be
written as a predicate modulo $P$. The second is one modular-affine
interval predicate with modulus dividing $P$. Neither requires expansion
into its possibly exponential number of bands. Supplied interval unions
can be handled through their explicitly supplied pieces, with the
resulting product terms and coefficient vectors charged.

Consequently every supplied single-interval query family becomes

$$
 Q_o(a,b)=\sum_{i,j} A_{o,ij} f_i(a)f_j(b),\qquad A_{o,ij}\in\mathbb F_2,
$$

for a finite acquired family of $R$ compact features $f_i$. Original
output constants remain separate and are added only to completed readouts.
Any external root obligations likewise retain their own acquisition costs.

## 2. Compact closure under a supplied unit scale

In odd indices, a feature has the form

$$
 f_i(2u+1)= [L_i\le a_i u+b_i\pmod {p_i}<U_i],\qquad p_i\mid P.
$$

Let $c$ be any supplied odd unit modulo $M$, and let $d=c^{-1}\pmod M$.
Define $g_{c,i}(b)=f_i(c^{-1}b)$. Its index coefficients are

$$
 a_i'=a_i d\pmod {p_i},\qquad
 b_i'=a_i\frac{d-1}{2}+b_i\pmod {p_i}.
$$

The wrap modulo $P$ may be removed before reduction modulo $p_i$ because
$p_i\mid P$. Thus $g_{c,i}$ is another single compact predicate. The case
$p_i=1$ is the constant-mask case. These formulas need no mask intersection
or band expansion. They do not assert closure under intersections of
arbitrarily many separate modular predicates.

The top width is fixed during this construction. If an already transformed
compact source mask is later lifted literally to a larger domain, its
new cutoff is an additional condition; scaling that cutoff can leave the
one-predicate class. A bounded attempt can fix its top-width ceiling and
lift every original interval query directly there. Otherwise rebuilding
from original interval provenance must be charged separately. The precise
closure and progress distinction is developed in
[shared-mask-progress-criterion.md](shared-mask-progress-criterion.md).

For $C$ supplied scales, retain the catalogue

$$
 \mathcal H=(f_i)_i\ \cup\ (g_{c,i})_{c,i},
 \qquad K=|\mathcal H|\le(C+1)R.
$$

Duplicates may remain and be charged. Acquiring useful scales is not solved
by assuming this catalogue is supplied.

## 3. All root rows from the original feature span

Let $\mathcal F$ be the binary span of the original $f_i$. For every
$f\in\mathcal F$ and supplied scale $c$,

$$
 \sum_{ab=N} f(a)f(c^{-1}b)
 =\sum_{a^2=c^{-1}N}f(a)\pmod2.
$$

The involution $(a,b)\mapsto(c^{-1}b,ca)$ preserves the inverse graph and
the summand. Nonfixed pairs cancel. Its fixed points have $b=ca$ and
$a^2=c^{-1}N$; there the product is $f(a)^2=f(a)$.

Although there are up to $2^R$ masks in $\mathcal F$, all their coefficient
rows are generated by

$$
 D_{c,i}(a,b)=f_i(a)g_{c,i}(b)
$$

and, for $i<j$,

$$
 B_{c,i,j}(a,b)=f_i(a)g_{c,j}(b)+f_j(a)g_{c,i}(b).
$$

The diagonal constants are
$\rho_{c,i}=\sum_{a^2=c^{-1}N}f_i(a)$; every polar constant is zero.
To see completeness, expand $f=\sum_i z_i f_i$:

$$
 f(a)f(c^{-1}b)
 =\sum_i z_iD_{c,i}(a,b)+\sum_{i<j}z_i z_j B_{c,i,j}(a,b).
$$

Conversely each polar is the XOR of the rows for $f_i+f_j$, $f_i$ and
$f_j$. Hence these are exactly the span of all such root rows, with

$$
 J\le C\,R(R+1)/2.
$$

At most four square roots are needed per scale, with widths one and two
handled separately. Root acquisition and membership in each compact
feature are polynomial operations and are charged. No factor of $N$ is
provided or required.

This completeness statement concerns $f\in\mathcal F$ and the supplied
scales. It does not automatically include root rows for every mask in the
larger catalogue span: scaling those additional masks might require new
features. Nor does it include every possible unit scale.

## 4. A shared one-dimensional binary basis

For $h\in\mathcal H$, form its generating polynomial conceptually,

$$
 F_h(T)=\sum_{u<P}h(2u+1)T^u\in\mathbb F_2[T].
$$

The polynomial is not expanded. Its value at any field point is acquired
by the exact compact evaluator. Construct $\mathbb F_{2^D}$ explicitly,
draw one uniform field point $t$, and expand the $K$ values $F_h(t)$ into
$D$ binary coordinates. Elimination is over **$\mathbb F_2$**, not over
the extension field.

Every true binary function dependency remains a sampled dependency. Each
nonzero binary combination is a nonzero polynomial of degree at most
$P-1$, so

$$
 \Pr(\text{any false catalogue dependency})
 \le \frac{(2^K-1)(P-1)}{2^D}
 <2^{K+k-D}.
$$

Choose the least power of two
$D\ge\max(2,K+k+\eta)$. The failure probability is below $2^{-\eta}$.
All field points, including zero and singular points of the evaluator's
rational expressions, are evaluated exactly. No denominator rejection
changes this sampling law.

Let $B_1,\ldots,B_d$ be the selected catalogue features, where $d\le K$,
and let $u_h\in\mathbb F_2^d$ be the sampled coordinates of each feature.
On the event of no false dependency,

$$
                  h=\sum_{r=1}^d (u_h)_r B_r
$$

pointwise, and the $B_r$ are independent functions. The family and scales
must be fixed before drawing $t$. An adaptively acquired later catalogue
requires fresh independent samples or a separate validity argument.

## 5. Tensor coordinates replace atomic cells

Independent one-dimensional functions have independent tensor products.
For proof, let $E$ be their evaluation matrix on the finite odd domain.
Its columns are independent, so it has a binary left inverse $L$. If the
function represented by a matrix $Z\in\mathbb F_2^{d\times d}$ vanishes,
then $EZE^\mathsf T=0$, and multiplication by $L,L^\mathsf T$ gives
$Z=0$. These exponentially tall matrices are used only in the proof;
the algorithm does not construct them.

Thus, on the good sampling event, the coefficient matrices

$$
 u_{f_i}u_{g_{c,i}}^\mathsf T,
 \qquad
 u_{f_i}u_{g_{c,j}}^\mathsf T+
 u_{f_j}u_{g_{c,i}}^\mathsf T
$$

represent the root rows faithfully. A target's matrix is

$$
 Z_o=\sum_{i,j}A_{o,ij}u_{f_i}u_{f_j}^\mathsf T.
$$

Ordinary binary elimination on these $d^2$ coordinates acquires all target
span relations jointly. A target in the source span gets the corresponding
combination of exact root constants, plus its separately retained input
constant. A target outside the span remains unresolved. Different output
coordinates must not be merged merely because their sampled values agree.

On the good event this is exactly the functional span from Section 3.
Without that event, an accepted relation remains Monte Carlo evidence;
the coordinates are not an exact pointwise-identity certificate. A zero
source row with nonzero right-hand side is an inconclusive sampling result,
never an answer.

There is also a useful one-sided fact. Even at a bad sample the coordinate
assignment is a binary linear projection of the actual feature-function
space: it is evaluation followed by coordinate extraction in the sampled
basis. Its tensor square preserves every true two-variable relation.
Therefore a target declared outside the compressed source span cannot
have a true relation to those source functions. False sampling can create
extra readability, not erase a genuine source-span relation. This statement
does not turn a sampled positive relation into a deterministic certificate.

## 6. Total acquisition cost

Let $T$ be the number of supplied target product terms after explicit
coefficient accounting; a dense specification has $T\le qR^2$. Let

$$
 A(k,D)=O(k^4D^2+D^3)
$$

be the proved conservative cost of one exact compact-feature evaluation.
Original input widths, including unreduced numerators and scales, belong
in the input-acquisition cost. For canonical $O(k)$-bit descriptors, a
coarse total bound consists of:

* $O(D^2)$ field acquisition and $D$ random bits;
* $O(Kk^2+Ck^3+CRk^2)$ for descriptor transport, a conservative dyadic
  inverse/root algorithm, and root memberships;
* $K A(k,D)+O(DK^2)$ for exact evaluations and binary shared-basis
  acquisition;
* $O((J+T)d^2)$ for all source and target coefficient matrices;
* binary elimination on $J$ source rows and $q$ targets of length $d^2$,
  with coarse coefficient work $O((J+q)d^4)$.

Provenance is not free: a shared XOR proof DAG has at most
$O((J+q)d^2)$ nodes in this straightforward eliminator, with its integer
indices, materialization and scans additionally charged. Alternatively
one can retain dense source combinations and pay their additional $J$-bit
operations explicitly. Both choices are polynomial; the displayed
coefficient-work bound does not silently include expanded provenance.
Input loading, output materialization, caps and serialization remain
separate charged implementation work.

All matrices, sampled coordinates, proof DAGs and the evaluator's
polynomial-size temporary series have polynomial storage in the supplied
$R,C,k,q,T,\eta$. There is no dependence on the number of expanded mask
bands or on $P$ as a domain-enumeration bound. This is polynomial
acquisition for the specified identity menu, not a bound on how many
features/scales an eventual arithmetic process must acquire.

## 7. Direct two-variable sampling is another valid option

One can instead evaluate the $J$ source functions and $q$ targets directly
at $s$ independent uniform field-point pairs. Every nonzero binary
combination has a bivariate generating polynomial of total degree at most
$2(P-1)$. Therefore

$$
 \Pr(\text{any false source/target dependency})
 \le (2^{J+q}-1)
       \left(\frac{2(P-1)}{2^D}\right)^s.
$$

For $D>k$, it suffices to choose
$s(D-k)\ge J+q+\eta$. Concatenating the $sD$ binary coordinates and
performing binary elimination then gives the same type of Monte Carlo
span/readout guarantee. Exact evaluation and all $s$ probes are charged;
the feature family and targets remain fixed during those probes.

The shared one-dimensional method needs a field dimension controlled by
$K\le(C+1)R$ rather than $J+q$. Its tensor coordinates are therefore the
sharper default when they are affordable. The direct method can trade
field dimension against the number of probes; it is not a free oracle or
an exact positive identity test.

## 8. Fixed-input success and verified outer readout

For an adaptive algorithm, each newly acquired family is fixed conditional
on the preceding history before drawing its fresh field sample. Allocate
conditional error bounds whose sum is at most $\varepsilon$ over the
capped visited path. This yields the same union bound even though the
families themselves are history-dependent.

More precisely, fix a seed for an ideal algorithm using exact functional
span decisions. If that seed follows a successful bounded path, coupling
the sampled algorithm to it gives probability at least $1-\varepsilon$
of following the same decisions throughout. A proved ideal success mass
$\rho$ therefore yields success at least $\rho(1-\varepsilon)$ when the
extra field randomness is independent and the allocation is uniform on
those successful paths. All failed samples and outer attempts still cost
work. A final proper divisor can be verified directly before returning it.

This does not supply the missing lower bound on $\rho$, a bound on the
visited descriptor sizes, or a theorem that the required factor-prefix
rows enter this root-identity span. It does supply a polynomially acquired
cross-width equation representation whose acquisition does not expand the
compact modular masks into atomic intervals.
