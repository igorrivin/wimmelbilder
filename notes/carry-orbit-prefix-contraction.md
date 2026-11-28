# Direct contraction of a compact carry-orbit family

This family has both an acquired physical-mask fingerprint and a direct
exact inverse-kernel readout. It does not require evaluating the implicit
cyclic inverse from [the inverse-circuit note](cyclic-gate-inverse-amalgamation.md).
The construction below is ordinary mathematics; no numerical call or new
compiler execution accompanies it.

## 1. Actual masks and coherent carry prefixes

Fix $h\ge3$, $K=2^h$, $M=K/4$ and the subgroup
$$
 G=\langle3\rangle
   =\{x\in(\mathbb Z/K\mathbb Z)^\times:x\bmod8\in\{1,3\}\}.
$$
Its order is $M$; its other coset is $-G$.
Use $T_a f(x)=f(a^{-1}x\bmod K)$ and, for an odd integer lift $c$,
$$
 \epsilon_c(x)=\lfloor cx/K\rfloor\bmod2,\qquad
 e(x)=\mathbf1_G(x)\epsilon_3(x),\qquad
 F_r=\sum_{j=0}^{r-1}T_3^j e\quad(r\ge0).
$$
All sums of masks and kernel values are over $\mathbb F_2$. The coset
guard is essential: without it, the reflection-invariant full gate
would give a degenerate full-unit kernel family.

Every translation orbit in $G$ has length $M$, so $F_{2M}=0$ and
$F_{r+2M}=F_r$. Binary endpoint words are read in full and reduced modulo
$2M$ before powering. The gate has odd augmentation on $G$, by the exact
fold to the singleton quotient, and consequently $F_M=\mathbf1_G$.

The actual carry cocycle, with products retained modulo $2K$, gives
$$
 \sum_{j=0}^{n-1}\epsilon_3(3^j y\bmod K)
       =\epsilon_{3^n}(y).
$$
Reversing a finite orbit interval therefore proves
$$
 F_r(x)=\mathbf1_G(x)\epsilon_{3^r}(3^{1-r}x\bmod K).
$$
Equivalently, if $b=3^{1-r}\bmod2K$,
$$
 \boxed{F_r=\mathbf1_G(\epsilon_3+\epsilon_b).}
$$
Indeed, the cocycle for $3^r b\equiv3\pmod{2K}$ has exactly these
three terms. This also handles $r=0$ without an empty-power exception.
Only polynomial-size modular powers are constructed. Reducing $b$ modulo
$K$ too early would lose its complemented carry phase.

The same function has the operator representation
$F_r=T_{3^{-1}}E_{3^r}\mathbf1_G$, where $E_c=T_cM_{\epsilon_c}$.
This two-carry formula is preferable for acquisition: it eliminates the final
output translation instead of introducing another quotient variable.

## 2. At most four existing compact-mask calls

Consider first the guarded canonical carry $\mathbf1_G\epsilon_c$,
where $0<c<K$ is odd. Write a source point as
$$
 x=8v+d,\quad d\in\{1,3\},\quad 0\le v<M/2,
 \qquad cd=8\beta_d+t_d,\quad0<t_d<8.
$$
Reduction modulo $2K=8M$ shows
$$
 cx\bmod2K=8((cv+\beta_d)\bmod M)+t_d.
$$
Since $K=8(M/2)$ and $M$ is even, this gives the exact mask identity
$$
 \boxed{\epsilon_c(8v+d)=
       [M/2\le(cv+\beta_d)\bmod M<M].}
$$
The physical odd index is $(x-1)/2=4v+\rho_d$, with
$\rho_d=(d-1)/2\in\{0,1\}$. Its generating polynomial is therefore
the sum of **two existing raw compact-mask requests**, each with
$$
 (L_0,U_0,p,a,b,L_1,U_1)=
 (0,M/2,M,c,\lfloor cd/8\rfloor,M/2,M),
$$
evaluated at $z^4$ and multiplied by $z^{\rho_d}$. Slopes and offsets
may first be reduced modulo $M$. The smallest case $h=3$ has $M=2$
and the same integer endpoints; no limiting argument is needed.

Write $b=c+\delta K$ in the two-carry formula, with $0<c<K$ and $\delta\in\{0,1\}$.
Then $\epsilon_b=\epsilon_c+\delta$. Hence $F_r$ needs the fixed
scale-three pair of requests, the variable scale-$c$ pair and, if
$\delta=1$, the elementary guard polynomial
$$
                  (1+z)\sum_{v=0}^{M/2-1}(z^4)^v.
$$
The latter is a geometric sum, with its point-one branch evaluated
directly. Thus there are at most four mask requests, and only two new
ones per descriptor after sharing the fixed scale-three evaluations.

Arbitrary multiplicative translates remain in this acquired family.
For a unit $a\bmod K$, choose $d=a^{-1}\bmod2K$. The two copies of
$\epsilon_d$ in the cocycle cancel, giving
$$
 \boxed{T_aF_r=\mathbf1_{aG}
             (\epsilon_{3d}+\epsilon_{bd}).}
$$
The coset residues are either $\{1,3\}$ or $\{5,7\}$ modulo eight.
Apply the guarded-carry mask identity to those two residues; the prefactors are respectively
$1,z$ or $z^2,z^3$. Reduce each carry scale modulo $2K$, retain its
$K$-phase, and XOR the two phase contributions to the coset guard.
Again at most four raw-mask requests suffice. The actual functions,
not a sampled approximation to them, are represented by these formulas.

All calls use the same transformed point $z^4$. Frobenius is a bijection
on every finite binary field, including zero, so a uniform supplied
field point stays exactly uniform. Expected subroutine costs can be
summed without independence among the calls. This uses the existing
compact-mask evaluator's stated work and fallback premises; it does
not assert that arbitrary adaptive feature selection preserves its
sampling law. The compiler and its integration still require their own
reviewed implementation and controls before execution.

## 3. Three parity-selected prefixes replace a rectangle

For any sequence $w:\mathbb N\to\mathbb F_2$, define
$$
 H_w(n)=\sum_{0\le q<\lfloor n/2\rfloor}w(2q+(n\bmod2)).
$$
The floor in this endpoint is essential. Adjacent selected prefixes
partition an ordinary prefix:
$$
 H_w(n)+H_w(n+1)=\sum_{i=0}^{n-1}w(i).
$$
Inducting on $r$, or cancelling the two adjacent-prefix identities,
then proves the exact finite contraction
$$
 \boxed{\sum_{i=0}^{r-1}\sum_{j=0}^{s-1}w(i+j)
             =H_w(r)+H_w(s)+H_w(r+s).}
$$
This is a coefficient identity, with no probability or approximation.
For a ring element $X$, it is also the parity split of
$(\sum_{i<r}X^i)(\sum_{j<s}X^j)$. It remains valid when the powers
are evaluated in a cyclic algebra and the endpoints exceed its period.

## 4. Exact root contraction of every pair

For odd $N\bmod K$, let
$$
 K_N(f,g)=\sum_{x\in(\mathbb Z/K\mathbb Z)^\times}
                     f(x)g(Nx^{-1}).
$$
Reciprocal transport gives
$K_N(T_a f,T_b g)=K_N(f,T_{ab}g)$. For any binary mask $f$, the actual
involution readout is
$$
 K_N(f,T_c f)=\sum_{x^2=c^{-1}N\bmod K}f(x).
$$
These are the existing finite transport and paired-root identities,
applied to the masks defined above.

Set $w(t)=K_N(e,T_{c3^t}e)$. Then
$$
 w(2q+\eta)=K_N(T_3^q e,T_{c3^\eta}T_3^q e)
            =\sum_{x^2=(c3^\eta)^{-1}N}(T_3^q e)(x).
$$
For $d\ge0$, define
$$
 R_d(N,c)=\sum_{x^2=(c3^{d\bmod2})^{-1}N\bmod K}
                       F_{\lfloor d/2\rfloor}(x).
$$
Applying the rectangular contraction identity and interchanging finite sums proves
$$
 \boxed{K_N(F_r,T_cF_s)=R_r(N,c)+R_s(N,c)+R_{r+s}(N,c).}
$$
There are only two root sets, for scales $c$ and $3c$, each of size at
most four. All three prefixes reuse them. Each membership value follows
from the two-carry formula by modular powering and two carries; there is no orbit enumeration.
For two translated features use $c=ab$ in the pair contraction:
$K_N(T_aF_r,T_bF_s)=K_N(F_r,T_{ab}F_s)$.

After reading and reducing binary endpoint/scale words, this uses a
constant number of polynomial-bit modular powers, inversions and dyadic
root computations. A conservative schoolbook bound is $O(h^3)$ per
pair, plus the input-reading cost. Supplied root/evaluation intermediates
and all output coordinates are retained; no field fingerprint is needed
for this exact pair-value theorem.

For $R$ acquired translated descriptors, their entire $R\times R$
kernel Gram matrix therefore costs $O(R^2\mathrm{poly}(h))$.
Any explicitly supplied family of tensor coefficient matrices on these
descriptors can be contracted against that shared matrix, charging all
coefficients and output vectors. This is an acquired finite tensor family,
not a claim that an unknown outside tensor has already been represented.

## 5. A physical half-prefix and its translates

The canonical physical half-prefix is an explicit member of a small
extension of this family. Write
$$
 \Theta(x)=[0<x<K/2],\qquad C_a(x)=[x\equiv a\pmod4]
 \quad(a=1,3).
$$
For odd $0<x<K$, division of
$(1+K/2)x/K=x/2+x/K$ shows
$$
 \epsilon_{1+K/2}(x)=((x-1)/2\bmod2)+[x\ge K/2].
$$
Consequently
$$
 \boxed{\Theta=\epsilon_{1+K/2}+C_1.}
$$
For $h\ge4$, the coherent lift satisfies
$3^{M/2}\equiv1+K/2\pmod{2K}$. The base $K=16$ is $3^2=9$;
squaring proves the next width because $(K/2)^2$ is divisible by $4K$
at each such induction step. With $s=K/2+3$, the reversed-prefix
cocycle therefore gives
$$
 \mathbf1_G\epsilon_{1+K/2}=T_sF_{M/2}.
$$
The carry is reflection-invariant, and $-G$ is the other coset. Thus
$$
 \boxed{\Theta=T_sF_{M/2}+T_{-s}F_{M/2}+C_1\qquad(h\ge4).}
$$
At $h=3$, the physical half contains precisely $G=\{1,3\}$, so
$\Theta=F_2$ instead. These are exact integer endpoint statements.

It remains to price the added coarse rows, rather than silently assuming
that the pair formula applies to them. For $h\ge4$, the sums of $e$ on the two
exponent-parity cosets of $G$ are $(1,0)$, by its quotient to $Q_3$.
Therefore the sums of $F_r$ on physical residues one and three modulo
four are respectively
$$
 \left\lceil r/2\right\rceil\bmod2,\qquad
 \left\lfloor r/2\right\rfloor\bmod2.
$$
For $h=3$, these two values are swapped because the seed is the
odd-exponent point $e_3=X$. To compute
$K_N(T_bF_r,C_a)$, select the component with
$x\bmod4=Nb^{-1}a^{-1}\bmod4$. This is just endpoint arithmetic.
Symmetry gives the reverse mixed row.

For two coarse masks, the constraints are either incompatible or select
one residue class modulo four. That class has $K/4$ points, an even
number for every $h\ge3$. Hence $K_N(C_a,C_b)=0$.
The family consisting of translated $F_r$ and the two $C_a$ consequently
has a polynomial exact Gram readout. The half-prefix decomposition, or the $h=3$ case,
includes $\Theta$ and all its multiplicative translates in that family.
The coarse masks also have elementary geometric-sum fingerprints.

This establishes a concrete raw physical prefix, not all possible
thresholds. An arbitrary interval endpoint is not replaced by a
half-prefix without an acquired representation.

## 6. Scope of the general prefix bridge

The family contains actual physical carry masks with their coset guards.
For example $F_1$ is $\mathbf1_G$ times the physical middle-third
interval. More generally, every odd carry scale can be converted to a
coherent power of three up to sign modulo $2K$. The sign complements the
carry, and $F_M=\mathbf1_G$ retains that phase. A binary discrete logarithm
in this known power-of-two cyclic subgroup is acquired by successive
digit tests, not by enumerating its elements.

For a general raw physical interval, acquiring a short exact XOR of
these translated $F_r$ remains a separate problem. The family is closed
under multiplicative translation and supplied finite XOR. No closure
under arbitrary intersections, additional carry extraction, width changes
or arbitrary physical-prefix refinement is asserted.

One precise representation target is visible in the cyclic algebra.
If a mask on $G$ has coefficients $y=e_hz$, a translated $F_r$
decomposition is an interval-XOR description of $z$. Its cyclic boundary
is $(1+X)z=g_h(1+X)y$. A supplied sparse boundary can be integrated into
cyclic intervals; its constant-mask ambiguity is fixed by checking the
reconstructed physical mask at one point, since $e_h\Omega=\Omega$.
Acquiring that boundary for an arbitrary physical prefix is not supplied
by the pair contraction. Multiplicative translation shifts the boundary and preserves its
support size, so mere random conjugation does not make it sparser.

The new result removes a contraction obligation **for the stated acquired
family**. It does not prove that actual fixed-$N$ prefix queries enter
the family often, that their expected representation size is small, or
that an expectation may replace an exact tensor answer.

## 7. Checked finite core

[OrbitPrefixContraction.lean](../formalization/Wimmelbilder/OrbitPrefixContraction.lean)
proves the actual finite parity-prefix identities and the rectangular contraction, together with
the universal geometric-power product specialization, in characteristic
two. It does not assume the desired rectangle contraction. The actual
carry/GF compiler and dyadic root application above remain ordinary
mathematics, alongside their separately checked arithmetic and root
interfaces. No experiment or producer is silently extended by this note.
