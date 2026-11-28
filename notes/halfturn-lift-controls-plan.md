# Bounded checks for half-turn and complete-coset root lifts

This is a source-only plan, not an executed experiment or a numerical
declaration. New source, an independent checker, exact fixture lists and
budgets must be reviewed and hash-bound before any arithmetic call. Earlier
producers and records stay frozen. The checks concern coefficient identities
and root values; they do not evaluate a general inverse rectangle or find a
factor.

## 1. Identities and separate oracles

For the one-step case write $M=2^k$, $H=M/2$, $j=1+H$ and
$T_cf(x)=f(c^{-1}x)$. The map $s$ extends a lower function by zero
outside the canonical physical half; $\iota$ repeats it on both halves.
With $D_c(f)=f\otimes T_cf$ and
$P_c(f,g)=f\otimes T_cg+g\otimes T_cf$, check the actual function
identities
$$
 D_c(sa)+D_{jc}(sa)=sa\otimes\iota(T_{c\bmod H}a),
$$
$$
 P_c(sa,sb)+P_{jc}(sa,sb)
   =sa\otimes\iota(T_{c\bmod H}b)
      +sb\otimes\iota(T_{c\bmod H}a),
$$
and, for invariant top functions $A=\iota a$, $B=\iota b$,
$$
                 P_1(sa,B)+P_j(sa,B)=B\otimes A.
$$
Keep the orientation in the last formula: its right side is $B\otimes A$.
Every polar constant is zero. The paired diagonal constants satisfy
$$
 r_{M,c,N}(sa)+r_{M,jc,N}(sa)=r_{H,c\bmod H,N\bmod H}(a).
$$
The two top constants must be computed or certified individually before
they are combined. Width two is included; width one is a separate
one-unit base and does not invoke a nonexistent two-sheet odd-unit cover.

Also test a complete lift packet. For $H=2^h\mid M=2^k$, $1\le h<k$,
and odd $c$ modulo $H$,
$$
 \sum_{c'\equiv c\bmod H}D_{c'}(sa)
       =sa\otimes\iota(T_ca),\qquad
 \sum_{c'\equiv c\bmod H}r_{M,c',N}(sa)=r_{H,c,N\bmod H}(a).
$$
Here $\iota$ repeats over all $M/H$ sheets. A compiled packet retains the
coset descriptor, not its $M/H$ scale leaves. The checker must distinguish
direct scale enumeration on a small domain from the separately proved
compact packet identity used at large widths.

The proposed new files are `code/root_lift_packets.py` and
`code/check_root_lift_packets.py`, with versioned declaration and result
paths under `code/results/halfturn-root-lift-*`. The first is a small exact
diagonal-packet adapter, not a feature-space search. Its API is
`compile_root_packet(N, top_bits, lower_bits, scale, feature, *, scale_window=None, caps=None)`.
The feature uses the existing five-field lower odd-index predicate
`modulus,slope,offset,lo,hi`; its modulus divides $2^{h-1}$.
The checker builds
small tensors independently from physical units and modular multiplication;
it must not use the adapter's term assembly to generate expected tensors.
Three output coordinates with fixed coefficient vectors $1,3,6$ exercise
shared terms, cancellations and distinct constants.

An optional canonical top interval restricts the scale coset. For
$C=\{c':c'\equiv c\pmod H,\ \ell\le c'<u\}$ the exact value is
$$
 \sum_{x^2\equiv c^{-1}N\bmod H}a(x)
       [N x^{-2}\bmod M\in[\ell,u)].
$$
Each $x$ is its canonical lower representative, also the unique point in
the zero-extended seed above that residue. At most four lower roots are
tested. A clipped packet's coefficient tensor is not replaced by the
full packet's separable tensor. Clipping requires no scale enumeration
for this scalar root value.

## 2. Reusable arithmetic, without old experiment reruns

The frozen `inverse_involution_parity.py` supplies odd inverses and
`odd_square_roots_mod_power_two`, including an incremental-square lift and
logical work counters. Its source hash in the prior declaration is
`16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23`.
Reuse these arithmetic helpers only after the new declaration is frozen.
Do not invoke `check_inverse_involution_parity.py` or rerun its controls.

The new adapter must bound input widths and reserve a proved whole-helper
work/storage envelope **before** entering an uncapped frozen helper. Record
both the reserved envelope and returned actual helper counters; these are
different quantities. A cap before the call records zero helper calls.
A later cap retains every completed root certificate but exposes no final
packet value. A complete-coset packet needs one lower-width root call.
Clipped packets add at most four charged top-width inverses and window
tests. For one-step controls, the checker also acquires both top-width
root sets using the frozen helper, separately from the new producer call.
These helper invocations enter the new declared ledger. The checker
obtains its independent expected roots by literal enumeration on small domains
or by the independent closed forms below, not by another call to the same
root helper. No finite-field arithmetic or generating-function replay is
needed.

## 3. Fixed small coverage

Use all binary functions on the lower odd-unit domain for $k=2,3,4$,
all odd top scales and all odd top numerators. The diagonal/root comparisons
then have $8+64+1024=1096$ fixed mathematical cases. Arbitrary binary
functions are checker-only controls, not unsupported inputs to the raw
predicate API. Their own invocation and work ledgers are retained.
Tensor identities are independent
of the numerator: check each distinct function/scale tensor once, then
check its kernel values for every numerator. For the two polar identities,
use every ordered pair of lower functions and every odd scale where
applicable. Enumerate every physical tensor entry. Include functions with
nonzero values on both sheets, zero/full functions, and $A\otimes B$
whose entries are nonzero although their inverse-kernel contraction is zero.

At widths five and six, fix 64 raw-predicate/scale/numerator/window tuples
per width using seed `13920261128`. These are producer packet controls,
not arbitrary-function-pair tests or a distributional estimate. Eight
identity-packet controls use $h=k=1,2,3,4$ with empty/full masks; width one
therefore checks both functions on its one-unit domain directly.

For complete-coset packets use $h=1,2,3$ and $k=h+1,h+2,h+3$.
Enumerate all lower binary functions, odd lower scales and odd top
numerators. This is 3836 mathematical root-packet cases. Independently enumerate the
actual lifted scale set and its top roots, as well as the entire small
coefficient tensor, and compare with the lower root sum. All scale leaves
and all literal entries are counted. Empty masks and the smallest lower
unit group are included.

Actual producer calls on these nine width pairs instead use every
nonwrapping odd-index interval $[L,U)$, $0\le L\le U\le2^{h-1}$,
unit slope, every lower scale and every top numerator. This gives
$42+336+3360=3738$ producer cases, including distinct descriptions of the
empty function. Additional fixed predicates exercise proper periods and
nontrivial slopes. A short fixed subset receives clipped windows; the
literal oracle enumerates those clipped scales independently. Include
$h=k$ as the single-scale packet and $h=1$ as a valid lower base. The
regular small producer total is 3738+128+8=3874.

Nine producer cap controls are source-derived: zero for each of its four
caps; a cap in the lower helper's membership callback; a full-packet final
output cap; and clipped-packet stops before an upper inverse, before its
membership test, and before the next inverse after one candidate. Their
exact budgets and expected stages are frozen before execution. Zero caps
on unused operations need not fail. Checker literal/archive guards remain
separate bounded failure paths; this stage does not claim numerical tests
of every such path or every malformed producer argument. The declaration
records all 3883 small producer invocations.

## 4. Actual 2048- and 4096-bit public numerators

Bind the two public $N$ fields in
`code/results/large-carry-incidence-declaration.json`, which already uses
the saved 2048- and 4096-bit inputs. The new declaration binds that file
and its input locator; it does not copy or consult factors. At top width
$k=N.\mathrm{bit\_length}()$, use the same actual $N$, not a small
substitute or a manufactured semiprime.

For one-step packets choose, before running,
$$
 a_0=3\quad\hbox{or}\quad a_0=2^{\lfloor k/2\rfloor-1}+3,
 \qquad c=N(a_0^2)^{-1}\pmod M.
$$
The four roots for $c$ are generated by $a_0$:
$\{\pm a_0,\pm a_0+H\}$ modulo $M$. For $jc$ they are generated by
$a_0+H/2$, since for $k\ge4$
$$
             (a_0+H/2)^2\equiv a_0^2+H\pmod M.
$$
Both top targets are squares at these large widths. Their roots reduced to
the canonical half partition the four lower roots. Both contributions
and the equality after swapping their order are checked within one
packet; equal lower-scale inputs are not called twice. A separate scale
$N/3$ has target $3$
and supplies a genuinely empty-root case, at both top phases and below.

Use eight lower masks, expressed in odd indices with $P=H/2$:
empty; full; $[0,P/4)$; $[P/4,P/2)$; $[0,P/2)$; the physical
factor-length interval $[2^{\lfloor k/2\rfloor-1},2^{\lfloor k/2\rfloor})$;
the predicate $[(P/2+1)u\bmod P<P/4]$; and
$[(3u+1)\bmod P<P/4+1]$.
The last two use the existing frozen half-turn-progression and three-band
raw-mask recipes at the lower domain size. Point evaluation uses their
defining inequalities; it does not expand the bands or call the GF engine.
The first and second quarters force opposite nonzero top contributions,
and the half interval forces cancellation of two odd contributions.
The declaration must assert these branches before observing outcomes.
There are $2\times(2+1)\times8=48$ one-step packets.

For complete-coset packets additionally fix $h\in\{8,32,64\}$ at each
actual top width, the public anchors $3$ and $2^{\lfloor h/2\rfloor-1}+3$,
and the nonsquare target $3$. Use the corresponding eight mask recipes
at lower width $h$, with its factor-length window defined using $h$.
This gives $2\times3\times3\times8=144$ packets. Their complete lower
root sets have the explicit forms above modulo $2^h$. Record the implicit
scale count $2^{k-h}$, its bit length $k-h+1$, and
`enumerated_scale_leaves = 0`. The count is a compact descriptor size,
not a reported number of executed operations.

For each of these six $(k,h)$ pairs, select the $a_0=3$ first-quarter
mask case and add five clipped windows: the canonical and complementary
upper halves; the empty interval; the one-point interval containing
$N/3^2\bmod M$; and the one-point interval containing
$N/(H-3)^2\bmod M$. The first one-point window has value one, the
second zero because its lower root is outside the mask. The half-window
values XOR to the already recorded full-packet value. These are 30 extra
packets; the full result is reused as a bound record, not called again.
Here $H^2<M$, so distinct positive canonical lower roots have distinct
squares modulo $M$ and hence distinct upper scales. The excluded root's
one-point window therefore cannot capture another supported root's scale.
Thus the proposed large producer total is 222 calls, plus 96 separately
counted checker-side top-root helper calls for the 48 one-step cases.

For high-width coefficient controls, retain a fixed list of point pairs
including both sheets, mask boundaries and pairs $y=cx$ or $y=jcx$.
Check all prescribed expressions directly at those points and retain
nonzero witnesses. These finite pointwise controls are not exhaustive
large-domain verification; the universal identity is a proof obligation.
The complete-coset coefficient check also records the unique possible
scale $c'=y/v$ for the canonical lower representative
$v=c^{-1}y\bmod H$, verifying its coset membership without enumerating it.

## 5. Proposed finite budgets and records

Before the numerical declaration, implement and statically review cumulative
guards with the following proposed ceilings: 8192 input bits, 4096 top
modulus bits, 10,000 packets, 20,000 helper calls, 20 million small literal
entries, 2 million high-width pointwise entries, $10^{14}$ producer logical
bit work and a separate $10^{14}$ checker budget. Maximum logical live
payload is 256 million bits per side. Source loading, independent expected
root construction, modular products/inverses, predicate evaluations and
certificate checks all have their own counters. These numbers are a
pre-execution proposal; the immutable declaration must contain the final
source-derived helper envelopes and every cap control, not only this note.

Use fresh output paths, bounded JSON conversion and 32 MiB raw archive
chunks if needed, with a 256 MiB total archive ceiling. Charge byte loading,
hashing, serialization and compression separately from arithmetic.
Record producer time, checker time, logical peaks and serialized bytes
without calling logical budgets a measured physical-memory bound. Small
success records may be compact recipe/hash/counter summaries; every cap,
failure and all large packet certificates remain reproducible and retained.

Before numerical declaration, one separately recorded metadata-only smoke
performs two JSON round trips (including a 16,384-bit integer and finite
timing floats), three nonfinite-float rejections, and byte/container/integer
guard rejections. It calls neither producer nor arithmetic reference. The
temporary digit-limit change is restored on every exit. Every numerical
destination must be fresh, and the large phase requires the matching
successful small summary and its archive bindings. Failure emission has a
separate bounded ledger; it retains partial top-root helper outputs and any
archive close error rather than retrying the arithmetic.

The policy is one declared pass, with no outcome-selected cases or cap
raises. Ordinary resource exits preserve their exact completed prefixes;
a checker or packaging failure stops the remaining list and records the
unattempted suffix. Declaration/source verification and execution are
separate commands. No producer or arithmetic-reference call has been made
for this plan.
