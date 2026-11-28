# A retained carry row already forces a large affine profile

The complete interior carry row gives a concrete limitation on the
rank-deficit target. With both endpoint states and the multiplicand
retained, every affine XOR representation of this row has exponentially
large profile. This is stronger than the earlier comparator marginal:
no endpoint state is summed while an adjacent row might still use it.
It does not show that the globally preprocessed contraction tree must
construct this message, or that other exact representations are costly.

The arithmetic is the actual row emitted by
[the carry-state source](../code/carry_state_source.py) and described in
[the source proof](carry-state-compiler-path.md). No new experiment is
reported here.

## 1. The full row and its guarded version

Fix $m\ge3$, a public bit $\nu\in\{0,1\}$, and an odd leading-one
$m$-bit multiplicand

$$
2^{m-1}\le a<2^m,\qquad a\text{ odd}.
$$

Both $C,D$ are retained $m$-bit states. Define

$$
\sigma=\nu\mathbin\oplus(C\bmod2),\qquad
F_{m,\nu}(a,C,D)=[2D+\nu=C+\sigma a].
$$

The low-bit equation and oddness of $a$ force exactly this selector.
For every allowed $(a,C)$ the numerator $C+\sigma a-\nu$ is even,
nonnegative, and less than $2^{m+1}$. Thus it supplies exactly one
allowed $D$. The oddness and leading-bit pins on $a$ leave $m-2$ free
bits, so the function has ambient dimension $3m-2$ and support

$$
                 |\mathrm{supp}F_{m,\nu}|=2^{2m-2}.
$$

The guarded function also requires $0\le C,D<a$. For each fixed $a$,
the actual carry transition permutes $[0,a)$: modulo $a$ it is
$D=2^{-1}(C-\nu)$, with the declared range choosing its unique lift.
In particular it again has one output for each allowed incoming state.
Its support is

$$
\sum_{\substack{2^{m-1}\le a<2^m\\a\text{ odd}}}a
 =2^{m-2}\cdot3\,2^{m-2}
 =3\,2^{2m-4}.
$$

The state guards are part of the latter Boolean function. Neither
support formula treats the multiplicand as fixed in advance.

## 2. An actual addition cofactor gives a degree lower bound

Put $k=m-2\ge1$. On the affine cofactor

$$
a=2^{m-1}+2u+1,\qquad C=2v+1-\nu,
\qquad 0\le u,v<2^k,
$$

the incoming state's highest bit is zero and its lowest bit is
$1-\nu$, so $\sigma=1$. Write the output on the affine subspace

$$
D=z+2^k(1-h)+2^{k+1}h
  =2^k+z+2^kh,
\qquad 0\le z<2^k,\quad h\in\{0,1\}.
$$

This is affine in binary coordinates: the low bits are $z$, and the
two high bits are $(1+h,h)$ over $\mathbb F_2$. The carry equation is
now exactly

$$
                 z+2^kh=u+v+c,\qquad c=1-\nu.
$$

Every satisfying point of this addition graph also satisfies the guarded
conditions. Indeed $C<2^{m-1}<a$, and the original equality gives
$D=(C+a-\nu)/2<a$. Thus the pullback of either the full or guarded row
is the same full addition graph, including its overflow bit.

Consider its squarefree Boolean polynomial. The coefficient of

$$
                   z_0\prod_{i=0}^{k-1}u_i v_i
$$

is the parity of the function summed over precisely these variables,
with all other coordinates set to zero. Here that means $h=0$ and
$z_i=0$ for $i>0$, so the equation is $u+v+c=z_0$.
For $c=0$ its three solutions are
$(u,v,z_0)=(0,0,0),(1,0,1),(0,1,1)$; for $c=1$ its sole solution
is $(0,0,1)$. All these words fit because $k\ge1$.
The coefficient is therefore one in both cases, giving degree at least
$2k+1=2m-3$.

An affine substitution cannot increase Boolean polynomial degree, even
after square reduction. Hence both retained-row functions have degree
at least $2m-3$ on their original $3m-2$ free coordinates. This argument
derives a particular nonzero coefficient; it does not assume that a
generic addition graph has high degree.

## 3. Consequence for every affine XOR list

For any nonzero Boolean function $f$ on $V$ free bits, let an exact affine
XOR list have nonempty term ranks $r_i$, maximum $R$, and profile
$\Phi=\sum_i2^{R-r_i}$. Each term indicator has degree at most its
rank, so $R\ge\deg f$. Its tagged support mass covers every supported
point at least once. Consequently

$$
\Phi=2^{R-V}\sum_i2^{V-r_i}
       \ge |\mathrm{supp}f|\,2^{\deg f-V}.
$$

Applying the actual support and coefficient calculations above gives,
respectively for $m\ge3$ and $m\ge5$,

$$
\boxed{\Phi(F_{m,\nu})\ge2^{m-3}},\qquad
\boxed{\Phi(F_{m,\nu}^{\mathrm{guarded}})\ge3\,2^{m-5}}.
$$

Before restricting to $m\ge5$, the guarded argument gives the real lower
bound $3\cdot2^{m-5}$, whose integer ceiling is also valid. The conclusion permits overlapping affine pieces and
arbitrary exact XOR cancellation. It is a bound on every affine list for
this particular retained function, not just the source's initial split.

Suppose an exact construction acquires such a guarded retained-boundary
row, with $m\ge5$, on an event of probability $\pi_m$. The whole visited profile then
has expected contribution at least

$$
                         \pi_m\,3\,2^{m-5}.
$$

Thus polynomial expected profile would require a correspondingly small
visit probability when $m$ grows linearly with the input width. This is
not an unconditional work lower bound. A row has a compact ripple tensor
description; a different representation may be inexpensive despite large
$\Phi$. Global affine preprocessing, earlier legal sums, arithmetic masks,
or retained information from other rows may also change the function being
acquired. The lemma does not assert that either declared tree order reaches
this unrestricted boundary on the factoring inputs.

## 4. Why genuine selector words cannot pair at a retained block boundary

For a complete $t$-row block, the actual telescoping equation is

$$
                   2^tS+R=A+aU,\qquad 0\le U<2^t.
$$

For fixed retained $(a,A,S)$ with $a>0$, two satisfying selector words
must be equal. The internal trajectory is also unique when the guarded
transition conditions hold. Therefore distinct genuine selector words
cannot supply a parity pairing at this retained boundary.

The disjoint source pieces assign one branch history to every satisfying
full assignment. On a block with a unique private extension, two surviving
projected disjoint histories cannot overlap: such an overlap would give
two distinct private assignments at the same boundary. An overlapping
parity source can have cancelling expansion artifacts, but it must still
represent the retained row above. Artifact cancellation alone cannot defeat
its profile lower bound.

This narrows the useful search: a new pairing must exploit a legally
different boundary, or an exact representation whose cost is not controlled
by the affine profile. Output coefficients or retained factor pins cannot
be forgotten to manufacture the pairing.

## 5. A constant-state tensor for the same full row

The profile lower bound does not require a large tensor network for this
row. Keep all the $a,C,D$ bit indices and scan horizontally from low to
high. The only internal states needed are

$$
                 (\sigma,c)\in\{(0,0),(1,0),(1,1)\},
$$

where $c$ is the addition carry. At bit zero, $a_0=1$ and the prescribed
output is $\nu$, so set

$$
\sigma=\nu\mathbin\oplus C_0,\qquad
c_1=(C_0+\sigma-\nu)/2.
$$

These formulas give one initial state. For $1\le i<m$, the local
zero/one tensor enforces

$$
C_i+\sigma a_i+c_i=D_{i-1}+2c_{i+1},
$$

with unchanged $\sigma$. When $\sigma=0$, the carry stays zero.
When $\sigma=1$, the next carry is again a bit. The terminal tensor
enforces $D_{m-1}=c_m$. There is exactly one state path for every
retained assignment satisfying the row, so summing the internal state
indices gives the exact indicator over both the natural numbers and
$\mathbb F_2$. The descriptor has $O(m)$ constant-sized tensors and
$O(m\log(m+1))$ index bits; it does not enumerate states $C,D$.

The guarded row requires at most six horizontal states. Append the one
subtraction-borrow bit for $C-a$: start $b_0=0$ and update
$b_{i+1}=[C_i<a_i+b_i]$. Accept $b_m=1$, which is exactly $C<a$.
There is one such borrow path for the retained words. The carry equation
then already implies $D<a$, because
$2D+\nu=C+\sigma a\le C+a<2a$. No second comparator is needed.
This proves a concrete separation: the very same guarded row has a
constant-bond exact tensor description and exponentially large minimum
affine profile.

Stacking $t$ complete rows still shares the multiplicand bits and the
whole intermediate state words. A straightforward horizontal contraction
can have up to $3^t$ carry-state tuples, rather than three; the initial
state guard adds its own bounded comparator if needed. The compact local
row descriptions do not by themselves bound the width or cost of that
larger contraction. This shared-row closure is the actual remaining issue.

## 6. A positive anchored two-row descriptor

The actual initial boundary is $C_0=0$, and the public number is odd.
Its first row has selector one and $C_1=(a-1)/2$, an affine bit shift.
For the first two rows write $r=N\bmod4\in\{1,3\}$ and
$a=a_0+4t$, where $a_0\in\{1,3\}$. The unique two-bit selector word is

$$
b=r a_0^{-1}\bmod4\in\{1,3\},\qquad
C_2=b t+\frac{a_0b-r}{4}.
$$

The four possibilities are

| Public low word $r$ | Low multiplicand $a_0$ | $b$ | $C_2$ |
|---|---:|---:|---|
| 1 | 1 | 1 | $t$ |
| 1 | 3 | 3 | $3t+2$ |
| 3 | 1 | 3 | $3t$ |
| 3 | 3 | 1 | $t$ |

The two residue branches are disjoint and retain every multiplicand bit.
The nontrivial branch has a three-state digit transducer. For $3t+c$,
$c\in\{0,2\}$, start at carry $q_0=c$ and scan the bits $t_i$ from
low to high:

$$
z_i=(3t_i+q_i)\bmod2,\qquad
q_{i+1}=\lfloor(3t_i+q_i)/2\rfloor.
$$

Every transition stays in $q_i\in\{0,1,2\}$, has one next state, and
the final carry supplies the high output bits. The exact invariant is
$3(t\bmod2^i)+c=(z\bmod2^i)+2^iq_i$.
This acquires $O(m)$ constant-sized local tensors with polynomial label
work and a unique state path. Arbitrary pins or prefix restrictions on
$a$ restrict retained input bits, so the same descriptor preserves the
entire first-factor prefix family. It is a compact exact boundary tensor,
not a small-affine-profile claim or an evaluated factor count.

For three or more anchored rows the analogous selector word depends on
more low bits of $a$. A fixed residue modulo $2^t$ gives an integer
affine map with multiplier below $2^t$, but separately enumerating all
residues or all multiplier-carry states would grow exponentially in $t$.
The next closure question is whether the shared low-bit selector structure
can remain compact under the next legal block join without that expansion.

An implementable bounded test would acquire the same anchored two- and
three-row sources with all multiplicand bits retained, compare their
disjoint and overlapping affine histories to the explicit integer maps,
and audit the three-state descriptor at the two-row boundary. It should
record cancellation by full trace and output key, intermediate pairs,
term counts, profiles and all paid work. A separate free-endpoint row
control can verify that the unavoidable large profile is not mistaken
for a normalization defect. Widths, public digit words, caps, source
bindings and literal truth oracles must be fixed in a separate reviewed
declaration before any such call. This note authorizes no execution.

## 7. Checked arithmetic scope

[ThreeStateCarryRow](../formalization/Wimmelbilder/ThreeStateCarryRow.lean)
now checks the concrete three-state initialization and transition, local
and finite-path uniqueness, output width and exact whole-word row iff.
The [separate scope](three-state-carry-row-formalization.md) distinguishes
this checked positive construction from the ordinary tensor-sum and
guarded-product interpretations.

[RetainedCarryRowAddition](../formalization/Wimmelbilder/RetainedCarryRowAddition.lean)
checks the actual cofactor equality, its natural width/state bounds, the
three-versus-one finite addition solution sets and their odd parity. It
also checks the multiplication-by-three quotient/remainder transition and
its finite word telescope. The [formalization scope](retained-carry-row-addition-formalization.md)
records the successful check. The ANF interpretation, full support counts,
profile and expected-visitation lower bounds, constant-state tensor
construction and unresolved shared-row closure are ordinary arguments.
