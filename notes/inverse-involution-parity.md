# Scaled inverse rectangles reduce to four fixed points

There is an exact polynomial-work parity aggregation over an arbitrarily
large supplied source set. Let $M=2^m$, let $N,u$ be odd units, and let
$S$ be any set of unit residues. Define

$$
 K_N(S,T)=\#\{(a,b)\in S\times T:ab\equiv N\pmod M\}.
$$

Then

$$
 \boxed{K_N(S,uS)\bmod2
 =\#\{a\in S:a^2\equiv Nu^{-1}\pmod M\}\bmod2.}
$$

For $m\ge3$ the right side needs at most four membership queries in $S$.
An interval, finite progression, or supplied bit-mask predicate gives
polynomial-cost membership. The target is the modular scaled image of
the same source set; it need not be an ordinary interval.

[inverse_involution_parity.py](../code/inverse_involution_parity.py)
implements this parity and its fixed-point certificate. It never reports
the fixed-point count as the full inverse-rectangle count.

## 1. The involution proof

Write $f_N(a)=Na^{-1}$ and $g(a)=u^{-1}f_N(a)$ in the unit group. Then
$g(g(a))=a$. A pair counted by $K_N(S,uS)$ is equivalent to an $a\in S$
with $g(a)\in S$. The counted set is invariant under $g$. Every orbit
has one or two elements; the two-element orbits vanish in parity.

The one-element orbits satisfy $g(a)=a$, equivalently
$a^2=Nu^{-1}$. This proves the boxed identity for arbitrary $S$, including
sets presented by a predicate rather than a list. Acquiring that predicate
and evaluating it at the selected roots remain part of the cost. The
proof does not require evaluating its membership on all residues.

The same identity includes the familiar $u=1$ diagonal. Scaling adds a
family of different target images. Negation and half-turn scaling give
particularly simple interval images: for odd $a$,
$(1+M/2)a\equiv a+M/2\pmod M$ when $m\ge2$. A general odd multiplier
sends an ordinary odd progression to a modular progression, possibly
with many wraps; its description is still short, but it must not be
silently replaced by an ordinary interval.

## 2. All odd square roots modulo a power of two

For $m=1$ there is one unit root. For $m=2$ there are two roots exactly
when the target is one modulo four. For $m\ge3$, an odd target $t$ has
roots if and only if $t\equiv1\pmod8$, and then has exactly four.

Necessity follows by squaring an odd integer. For sufficiency, start
with $r=1$ at precision three. Suppose $r^2\equiv t\pmod{2^k}$,
$k\ge3$. Put

$$
 \varepsilon=\left(\frac{t-r^2}{2^k}\right)\bmod2,
 \qquad r'=r+\varepsilon2^{k-1}.
$$

Modulo $2^{k+1}$, the square changes by
$\varepsilon2^k r$, which toggles precisely the missing bit because
$r$ is odd; the remaining square term is divisible by $2^{k+1}$.
The lift preserves $r\equiv1\pmod4$ and produces
$0\le r<2^{m-1}$. The four roots are

$$
 r,\quad-r,\quad r+2^{m-1},\quad-r+2^{m-1}\pmod{2^m}.
$$

There are no others. If $x^2\equiv r^2$, then
$2^m\mid(x-r)(x+r)$. Both factors are even, and exactly one has
2-adic valuation one because their difference is $2r$ with $r$ odd.
Thus the other is divisible by $2^{m-1}$, giving precisely the four
listed residue classes.

The producer maintains the full square incrementally. When the lift bit
is one, it updates

$$
 r^2\longleftarrow r^2+(r\ll k)+2^{2k-2},
 \qquad r\longleftarrow r+2^{k-1},
$$

using the old $r$ in the square update. Each step manipulates $O(m)$
bits, so all lifts require $O(m^2)$ elementary bit work. The inverse of
the odd scale is acquired by Newton doubling
$x\leftarrow x(2-ux)$ at successively doubled binary precision. Its
quadratic elementary bit-work bound also follows by summing the costs
over the doubling precisions. Neither operation factors an integer.

The width-zero implementation uses the single residue zero explicitly.
This is a degenerate convention, not an extra branch in the four-root
claim. The proofs in this note are ordinary proofs; the code checks do
not assert a new Lean theorem beyond separately registered formal work.

## 3. What this buys for interval and prefix queries

Every nonempty odd square-root fiber has one root in each quarter of
$[0,M)$, for $m\ge3$. It also has exactly one root with high bit zero
and low two bits equal to one. Hence those source masks give a nonzero
parity precisely when the target is one modulo eight. More selective
interval/AP/mask predicates select the relevant subset of the four roots
directly.

If $S$ is invariant under $a\mapsto a+M/2$, roots are paired inside it,
so the parity is always zero. Full low-bit residue-class masks have this
invariance unless they fix enough bits to isolate the upper choice.
This is a useful exact simplification, with no missing fiber search.

The result is a complete sum over the source variable for this family.
It does not yet cover a general rectangle $S\times T$. If a public
construction supplies

$$
 1_T=\sum_{i=1}^{L}1_{u_iS}\quad\text{over }\mathbb F_2,
$$

then $K_N(S,T)\bmod2$ is the sum of the $L$ root-based parities.
This is a valid extension when the scaled-image decomposition and all
its descriptors are acquired with polynomial total work. The identity
alone gives no bound on $L$ or on finding that decomposition.

There are precise restrictions on that particular decomposition strategy.
If $|S|$ is even, every XOR of scaled copies has even cardinality, so an
odd-cardinality target cannot be represented. If $S$ is a full
multiplicative coset, its scaled copies are whole cosets of the same
subgroup. Their span contains only unions of those cosets. For example,
$S=\{a:a\equiv1\pmod4\}$ generates only unions of the two mod-four
unit classes; a half-range interval is not such a union for $m\ge3$.
These are obstructions to the stated linear representation, not to
other exact representations or algorithms.

Another exact rank statement describes the fixed-point information.
For fixed odd $N$, form the matrix

$$
 R_{u,a}=[ua^2\equiv N\pmod M]
$$

over $\mathbb F_2$, with both indices running over units. For $m\ge3$
its rank is $2^{m-3}$. The nonzero rows are the disjoint four-element
square-root fibers, one for each unit square. Thus all the scaled-square
queries for a fixed source return its parities on these fibers. This
description does not make a general inverse-rectangle boundary equally
small.

## 4. Uniform scaling and expected work

For a fixed unit $a$, exactly one scale satisfies $ua^2=N$. Therefore,
for a uniformly chosen unit scale,

$$
 \mathbb E_u[\#\{a\in S:ua^2=N\}]=\frac{|S|}{2^{m-1}}.
$$

The probability of odd parity is at most this expectation. Equality
holds when $S$ meets each square-root fiber in at most one point, for
example when it is contained in one quarter interval. Uniformly reseeding
the scale to find a nonempty root intersection can therefore still take
exponentially many attempts for a short source interval. This calculation
concerns that sampling strategy; every individual parity query is already
computed exactly in polynomial work, including when its answer is zero.

For an adaptive algorithm using certified per-query restarts, the useful
quantity is the conditional sum
$\mathbb E[\sum_i\mu_i/s_i]$, with query acquisition and readout charged.
Fresh attempts at one reached query have expected cost $\mu_i/s_i$ even
if their cost correlates with success. This avoids demanding that one
seed finish every query. A bound on the conditional sum is still needed;
separately averaging costs and success probabilities across queries does
not supply it.

## 5. Literal and actual-width controls

The [checker](../code/check_inverse_involution_parity.py) independently
compares the producer with 1,024 complete odd-root enumerations containing
349,526 candidate residues, and 12,288 signed representatives of modular
inverse inputs. All 16,660 source-set/scaling cases at widths zero through
four are tested against literal pair counts, including every subset of
the unit set. The comparison visits 296,218 candidate pairs.

There are also 4,096 interval, 4,096 progression, and 4,096 bit-mask wrapper
checks. The root-feature rank is checked through width seven. Explicit
linear-span controls certify the even-cardinality obstruction and five
coset/interval nonrepresentation cases. Ten malformed calls are rejected.

Two large cases use the previously declared actual 2048- and 4096-bit
public $N$ values. A deterministic supplied odd root fixes a scale
$u=N/r^2\pmod M$ before any producer query. This provides an independent
known-root oracle for six predetermined masks at each width. Each case
also includes a scale with nonsquare target three. The six successful
root constructions use 12,270 and 24,558 lift steps in total and return
the correct four roots and selected parities. Each case uses only
twenty-four membership evaluations. Recorded times are about 0.019 and
0.050 seconds for the entire seven-query case.

The source and scale descriptions are acquired explicitly. These are
large congruence-parity controls, with no factor readout and no state
enumeration. All results and source bindings are in
`code/results/inverse-involution-controls.json`, with the preceding
declaration in `code/results/inverse-involution-declaration.json`.

Reproduce without overwriting the saved record:

```sh
python3 code/check_inverse_involution_parity.py \
  --declaration code/results/inverse-involution-declaration.local.json \
  --output code/results/inverse-involution-controls.local.json
```

One complete checker execution made 42,274 top-level producer queries,
including the fourteen large queries, plus ten malformed calls. Nested
inverse/root calls are not counted again. There were no failed arithmetic
checks, input-family revisions, or producer reruns in this stage.
