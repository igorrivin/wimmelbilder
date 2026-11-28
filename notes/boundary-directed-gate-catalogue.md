# A public boundary-directed gate catalogue

This is a source-only recipe for the first support/intersection test on
actual prefix geometry. It makes no numerical calls and is not an
execution declaration. Exact input artifacts, source hashes, checker,
caps and seeds must be bound before a future run. Frozen descriptor
identity controls are not rerun or relabeled as prefix gain.

The acquired pool of carries **already agrees with the requested source
cut on its parent interval**. Its unshifted initial catalogue is now a
proved negative baseline: no nonzero function in that span is supported
on the initial source interval. A fixed extra-$T_3$ tier has the same
obstruction at wide inputs. The first proposed gain test therefore adds
a public translation on the scale of $S$ before acquiring fingerprints.
It tests support first; a later full coefficient-intersection stage is
still needed to read the actual tensor target. No gain probability is
asserted for the enriched catalogue.

## 1. Public query and two slope pools

Fix an odd $N$, $K=2^h>N$ with $h$ its bit length, and
$S=\lfloor\sqrt N\rfloor$. A current certified parent is
$[\ell,r]\subseteq[2,S]$. The first test uses exactly $[2,S]$, without
looking at a factor or selecting a favorable later branch. Set
$m=\lfloor(\ell+r)/2\rfloor$. The requested upper child is
$[m+1,r]$, with cofactor window
$[\lceil N/r\rceil,\lfloor N/(m+1)\rfloor]$ as in the
[fixed-width schedule](fixed-width-factor-prefix-rows.md).

Let $a$ be the first odd integer at least $m+1$. If $a>r$, the queried
source mask is empty; retain that direct zero case instead of drawing
features. Otherwise $a\ge3$, $r^2<K$ and $r\le2a-2$. Define

$$
 \mathcal C(a,r)=\{c\text{ odd}:L\le c\le U\},\quad
 L=\lceil K/a\rceil,\quad
 U=\min\left(K-1,\left\lfloor\frac{K-1}{a-2}\right\rfloor,
                    \left\lfloor\frac{2K-1}{r}\right\rfloor\right).
$$

For every $c$ in this pool and every odd $x\in[\ell,r]$,

$$
             \epsilon_c(x)=\lfloor cx/K\rfloor\bmod2=[x\ge a].
$$

Indeed $c(a-2)<K\le ca$ and $cr<2K$; below the cut the quotient is
zero, and above it the quotient is one. This is an identity of functions
on the whole parent, not a sampled boundary-point match.

The pool is nonempty. Its least odd candidate is
$c_0=2\lfloor(K+a-1)/(2a)\rfloor+1$, so
$K\le c_0a<K+2a$. Since $a^2\le r^2<K$, one has $c_0>a$ and hence
$c_0(a-2)<K$. The inequalities $r+2\le2a$ and $ar<K$ give
$c_0r<2K$. Also $c_0<K$ for $a\ge3,K\ge8$.

Acquire the optional cofactor pool by the same explicit endpoint test,
without assuming it is nonempty. Let $J=[\lceil N/r\rceil,
\lfloor N/\ell\rfloor]$ be the parent cofactor envelope, let $r_B$
be its last odd point, and let $b$ be the first odd point strictly above
$\lfloor N/(m+1)\rfloor$. In the nontrivial case where this cut has
odd points on both sides inside $J$, use $\mathcal C(b,r_B)$ with the
same formula. Every accepted slope makes $1+\epsilon_c$ equal the
requested lower cofactor-window mask on $J$. Empty or trivial cases
are retained explicitly; no nearby replacement pool is searched. In
particular this cofactor pool has no nonemptiness guarantee. The envelope
$[\ell,r]\times J$ is not assigned value one when it is broad or wraps.

## 2. Finite acquisition, endpoint choices and draws

Round $L$ upward and $U$ downward to odd endpoints $c_{\min},c_{\max}$.
The exact pool size is zero if they cross, and otherwise

$$
 C=1+(c_{\max}-c_{\min})/2,
 \qquad c(j)=c_{\min}+2j\quad(0\le j<C).
$$

Count, rank and unrank require endpoint arithmetic only. No unit-domain
or scale scan is involved.

Use the following fixed policy separately for the source and cofactor
pools, in that order:

* For $C=0$, retain an empty-pool record.
* For $1\le C\le13$, acquire **every** pool scale in increasing order.
* For $C>13$, acquire ranks $0,C-1,\lfloor C/2\rfloor$, then four
  independent uniform-rank proposals using bit rejection. Keep duplicates
  in the proposal ledger; semantic or syntactic redundancy does not erase
  their acquisition cost. Each draw has a fixed 128-proposal cap. A cap
  ends that attempt and is not replaced by a deterministic candidate.

The last clause specifies an ideal sampling law. The reproducible
controls use a bound `random.Random` implementation and a fixed public
integer seed for each input/pool, with distinct probe-seed and
catalogue-seed domains. The exact integers belong in the future manifest.
They must be fixed before any feature evaluation or gain observation.
No candidate or field point is selected by its measured performance.

For the first parent $[2,S]$ with $S\ge25$, the source pool has at most
thirteen elements, so this policy exhausts it. The exact rounding gives
$3\le2a-S\le6$, and hence

$$
 U-L\le\frac{K(2a-S)}{aS}\le\frac{12K}{S^2},\qquad
 C\le\frac{6K}{S^2}+1<14.
$$

The last inequality uses $K<2(S+1)^2$. Thus the early source recipe is
a finite deterministic catalogue, not a large seed space with an
assumed rare successful draw. Later reached parents can have larger
pools; their declared sampling policy and all failed costs remain real
obligations.

The optional cofactor pool is empty at this same first parent when
$S\ge25$. Its last odd point satisfies $r_B\ge N/2-2$, whereas
$b\le2N/S+2$. The inequalities $N\ge S^2$ and $S\ge25$ imply
$r_B\ge2b$. But $cb\ge K$ and $cr_B<2K$ would require
$r_B<2b$. Retain this deterministic empty-pool outcome instead of
using a replacement cofactor slope.

## 3. Convert every scale to ordinary base-three descriptors

Write $G=\langle3\rangle$ modulo $K$, $M=K/4$ and $P=K/2$. Start
with four baseline descriptors

$$
                 F_1,\quad T_{-1}F_1,\quad F_M,\quad T_{-1}F_M.
$$

They provide the two reflected seed masks and the two coset guards.
For a pool scale $0<c<K$, choose the unique sign $\sigma\in\{1,-1\}$
such that $b=\sigma c\bmod2K$ has residue one or three modulo eight.
Then $b\in\langle3\rangle$ modulo $2K$. Acquire
$\lambda\in[0,P)$ satisfying $3^\lambda=b\bmod2K$ and put
$r_c=(1-\lambda)\bmod P$. Emit the **two separate descriptors**

$$
                         F_{r_c},\qquad T_{-1}F_{r_c}.
$$

The dyadic logarithm is an explicit digit lift. Its first parity bit is
determined by $b\bmod8$. After removing that power of three, use
successive powers $9^{2^j}$, whose first nonzero difference from one is
at binary position $j+3$, to fix the remaining exponent bits. Charge
the powers, comparisons, inversions and the final direct modular-power
check. A conservative schoolbook bound is $O(h^3)$ per proposal; this
is not a search over $P$ exponents.

The exact coefficient conversion follows from

$$
 F_{r_c}=\mathbf1_G(\epsilon_3+\epsilon_b),\quad
 F_1=\mathbf1_G\epsilon_3,\quad F_M=\mathbf1_G.
$$

If $\sigma=1$, the guarded carry is $F_{r_c}+F_1$. If $\sigma=-1$,
then $\epsilon_b=\epsilon_c+1$ on canonical odd points, and the guarded
carry is $F_{r_c}+F_1+F_M$. Reflection gives the other coset, since
$\epsilon_c(K-x)=\epsilon_c(x)$. For cofactor candidates representing
$1+\epsilon_c$, add the corresponding coset guard once more. Retain
these exact derived-vector maps and their source/cut provenance.

Do not replace the catalogue by only the unguarded full carries. Those
functions are invariant under reflection; simultaneous reflection pairs
the inverse graph and makes their mutual kernel values zero. The
individual coset components preserve information that this sum loses.

There are at most 26 descriptors per pool and four baselines, hence at
most **56 raw descriptors**, independently of $h$. Deduplicate exact
normalized triples in stable first-occurrence order, while retaining
every raw proposal and its map. Do not assume different triples denote
independent functions. The first source-only complete pool uses at most
30 raw descriptors. These are fixed test bounds, not a theorem that
56 descriptors suffice to resolve a prefix.

For the **first proposed support test**, use only the complete source
pool and its four baselines, giving a catalogue $W_0$ with at most thirty
raw descriptors. Set $t_S=S$ when $S$ is odd and $t_S=S-1$ otherwise.
Add the $T_{t_S}$ translate of every raw descriptor:

$$
                    (h,u,r)\longmapsto(h,t_Su\bmod2K,r).
$$

This produces at most sixty raw descriptors before stable exact-triple
deduplication, within the proposed sixty-four-feature limit. The reflected
original entries already supply the corresponding negative translates.
All translations and endpoints are fixed before the field point or any
observed rank. This first tier does not simultaneously double the optional
two-pool catalogue. Additional tiers require a new fixed recipe and
budget; no favorable adaptive replacement is part of this proposal.

The reason for the extra tier is exact, not empirical. For $S\ge36$,
every source-pool carry has quotient two on
$Z_0=[2a,\lfloor3S/2\rfloor]$ and quotient three on $Z_1=[3a,2S]$.
Both outside bands contain every residue modulo eight and lie below
$K/5$. Seed carries vanish there and on $[2,S]$. Every inside row of
the unshifted pool/seed/guard evaluation matrix is therefore reproduced
outside, giving

$$
                      W_0\cap\mathrm{Fun}([2,S])=\{0\}.
$$

The [boundary-pool proof](boundary-directed-carry-pool.md) covers the
whole pool, so random subsets or repeated draws cannot remove this
obstruction. Moreover the
[translation-period proof](boundary-pool-translation-period.md) rules
out $W_0+T_3W_0$ for $S\ge96$: quotient-six/seven outside bands
reproduce every row after matching residues modulo twenty-four.
The general argument excludes translations with odd common multiple
$D$ whenever $S\ge32D+8$. These are analytic negative baselines;
there is no need to pay wide fingerprints merely to rediscover them.
The proposed $t_S$ tier violates this sufficient obstruction's period
hypothesis. That proves no useful localization or gain; its outcome
remains an actual acquisition question.

## 4. One shared coordinate acquisition and honest observables

Build the entire proposed catalogue before drawing the field point.
Use the [clipped evaluator/support-filter design](local-gate-support-filter-plan.md)
to acquire the original functions and their restrictions outside the
fixed original supports
$A=[2,S]$ and $B=[\lceil N/S\rceil,\lfloor N/2\rfloor]$.
Use one field and one point for all three function families. A power-of-two
degree $D\ge h+3R+\lambda$ gives the stated joint binary-function
faithfulness bound for an ideal uniform point; all three exact evaluator
families and repeated field constructions are charged. A small field used
for literal controls is not silently treated as a faithful wide probe.

Let $F,O_A,O_B$ be the sampled binary maps and use the stacked map
$Q=(F,O_A,O_B)$ for full-feature coordinates. The implemented localized
rank is

$$
 \rho_X=\mathrm{rank}(Q|_{\ker O_X})
       =\dim\ker O_X-\dim\ker Q,\qquad X=A,B.
$$

Here $\ker Q\subseteq\ker O_X$ holds algebraically for every probe.
On simultaneous faithfulness this is the true supported-function rank.
The quotient removes all zero-function coefficient dependencies; a
nonzero coefficient vector alone is never counted as a supported feature.
For separate nonstacked maps the always-valid formula instead subtracts
$\dim(\ker O_X\cap\ker F)$, not blindly $\dim\ker F$.

Retain nested comparisons for baselines, deterministic source endpoints,
the complete source pool and the added $T_{t_S}$ tier. Reuse
the same acquired columns, with separately charged reductions for each
comparison. No new point is drawn after observing a rank. Record full
functional rank, both outside-kernel and localized ranks, exact
coefficient witnesses, false-probe diagnostics, paid work, resource exits
and every omitted/unattempted stage.

For the first parent, the unshifted derived source candidates agree with the same
child mask on each coset. This also permits a targeted cancellation test:
on the kernel of their outside map, test whether coefficient sum one is
attained. It is a deterministic linear functional on an acquired kernel
basis; there is no reason to search randomly through kernel vectors.
Apply it separately to the guarded components, retaining their exact
maps into the full catalogue. A supported-function witness is still
conditional on the coordinate faithfulness event. This can identify the
desired localized child function, which is stronger than merely finding
some supported function. The [aligned-prefix criterion](aligned-prefix-kernel.md)
also computes each outside column as its full fingerprint plus the one
shared interval-coset fingerprint. This typed shortcut does not apply
automatically to the extra translated tier; the generic clipped evaluator
handles that tier. The current source construction does not silently
claim the shortcut's lower cost.

For wide inputs satisfying the obstruction hypotheses, the unshifted
baseline's true localized rank is already known to be zero. Any positive
sampled rank there is retained as an unfaithful-probe or implementation
diagnostic, never as a successful gain or a reason to replace the point.

## 5. What a first gain test can and cannot conclude

Use the fixed public saved inputs through their bound input artifacts;
derive their **first** query from $N$ alone. Their earlier wider-modulus
decompositions and factor-dependent answers are not reused as this
new schedule. Small generic controls independently enumerate masks and
inverse graphs. A semiprime-promise row is installed only in separately
named cases with its actual promise provenance; generic controls omit it.
No known factor is used to choose a slope, feature, seed or cutoff.

The first source under construction stops after support filtering. Its
positive ranks are potential useful directions, not a local tensor gain.
If either rank is zero on the faithful event, the untransported local
menu gains nothing from this readable square and skips Gram acquisition.
If both are positive, a separately implemented and capped stage computes
the **full coefficient intersection** with the diagonal obligations,
certified product-zero rows and valued annular promise. It preserves all
outside-support coefficients, then acquires only the Gram entries and
constants actually used by a target certificate. Report the exact local
defect change and all newly valued output combinations. No target value
is returned merely because a localization rank increased.

Transported/global rows are a parallel full-intersection stage. A failed
local support filter does not license skipping them or declaring their
menu unhelpful: their outside components can cancel in different ways.
All those extra feature coordinates, reductions and constants are paid.

These finite comparisons test a public acquisition policy on actual
prefix geometry. They do not estimate a fixed-$N$ expected-work law.
The missing result remains a bound on the actual joint cost and useful
gain along reached histories, allowing rare growth but paying it. Neither
changing the field seed nor sampling more vectors from an already
acquired kernel changes the ideal available relation space.
