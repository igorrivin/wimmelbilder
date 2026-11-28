# Two carry blocks separated by one translation

Two same-width scale-three carry blocks separated by an arbitrary unit
translation admit an exact three-variable lattice encoding. The number
of intervening translations does not create a band for each ternary
digit: their product is first reduced to one public scale. This is a
bounded mixed-word extension of
[repeated scale-three carry](repeated-triple-carry.md), not closure under
arbitrarily many alternating carry and translation blocks.

## 1. Actual source and output maps

Fix $K=2^h$, $h\ge2$, and $H=K/2$. Physical residues are canonical odd
$x=2u+1$, with $0\le u<H$. Use the pushforward convention
$T_s\delta_x=\delta_{sx\bmod K}$ and $E_3=T_3M_{\epsilon_3}$.
The chronological word considered here is
$$
                     E_3^n T_s E_3^m,
$$
where $s$ is an odd canonical residue modulo $K$. A final reflection
$S=T_{-1}$ may optionally follow this word. The two carry blocks are at
the same width. No intervening projection, width change, fresh mask or
additional carry gate is implicit.

Write
$$
 a=3^m,\quad b=3^n,\qquad
 \delta_m=\frac{(1-H)(a-1)}2,
 \quad \delta_n=\frac{(1-H)(b-1)}2.
$$
These are integer offsets. The checked actual modular path theorem gives
$$
 E_3^m:\quad x\longmapsto H+a(x-H)
 \quad\text{on}\quad |a(x-H)|<H.
$$
Equivalently its odd-index source interval is
$$
 J_m=\left\lfloor\frac{H-1}{a}\right\rfloor,
 \quad \ell_m=\left\lfloor\frac{H-J_m}{2}\right\rfloor,
 \quad r_m=\left\lfloor\frac{H+J_m+1}{2}\right\rfloor,
 \qquad U_m=[\ell_m,r_m),
$$
and the output index is $a u+\delta_m$. Use the same definitions for
$U_n$. They include $U_0=[0,H)$. A block is empty exactly when its power
is at least $H$; in particular an input depth at least $h$ permits an
immediate zero answer without constructing that power.

For every odd integer $s$ and every integer $v$, not just canonical ones,
$$
 \frac{(s(2v+1)\bmod 2H)-1}{2}
       =\left(sv+\frac{s-1}{2}\right)\bmod H.
$$
Thus put
$$
               c=sa,\qquad
               \gamma=s\delta_m+(s-1)/2.
$$
After the first block and the translation, the actual intermediate index
is
$$
               v=(cu+\gamma)\bmod H.
$$
It survives the second block precisely when $v\in U_n$, and its final
index then is $w=bv+\delta_n$. This derives the affine expressions from
the modular map; no affine iteration is assumed in place of the gates.

## 2. Exactly three bands, with no multiplicities

Take a supplied raw source feature
$$
 f(u)=[A\le u<B]\,
      [L\le(\alpha u+\beta)\bmod p<U],
 \quad 0\le A\le B\le H,\quad 0<p,\quad0\le L\le U\le p.
$$
The usual periodic-feature interface also has $p\mid H$ and unit
$\alpha$ modulo $p$. Neither is necessary for the following lattice
bijection. Set
$A'=\max(A,\ell_m)$ and $B'=\min(B,r_m)$. Surviving sources are in
bijection with the integer triples $(u,t,q)$ satisfying
$$
 \begin{aligned}
 A'&\le u<B',\\
 L&\le \alpha u+\beta-pt<U,\\
 \ell_n&\le cu+\gamma-Hq<r_n.
 \end{aligned}
$$
For each accepted $u$, the witnesses are exactly
$$
           t=\left\lfloor\frac{\alpha u+\beta}{p}\right\rfloor,
   \qquad q=\left\lfloor\frac{cu+\gamma}{H}\right\rfloor.
$$
Existence follows by Euclidean division. Uniqueness follows because both
residual bands lie within their canonical period intervals. Signed
$\alpha,\beta,\gamma,t,q$ cause no exception: the quotient is Euclidean
floor division by a positive denominator. Empty intersections and empty
raw bands are handled before cone acquisition.

The output attached to this unique triple is
$$
    w=bc\,u-bHq+\omega,\qquad
    \omega=b\gamma+\delta_n.
$$
It lies in $[0,H)$. The composite map on surviving sources is injective,
since each step is a restricted permutation of the odd residues. Thus
neither the auxiliary coordinates nor the output assignment introduce
extra multiplicity. The finite pushforward sum would still be the
correct parity sum without this latter observation.

The three bands have the exact affine-box geometry of
[SingleCarryBoxGeometry](single-carry-box-geometry-formalization.md):
the three integer forms are
$$
             u,\quad \alpha u+\beta-pt,\quad cu+\gamma-Hq.
$$
Its linear determinant has absolute value $pH$. When each interval is
nonempty, replacing $[l,r)$ on each integer form by the closed rational
band $[l-1/2,r-1/2]$ preserves precisely the integer points and yields a
full-dimensional rational parallelepiped with eight vertices. This
also covers singleton integer bands. Normal determinant, primitive
normal indices and primitive tangent indices remain distinct notions;
the generic geometry does not assert they all equal $pH$.

## 3. Generating function and reflection

Let $\mathcal P$ be the integer triples in those bands, and let
$G_{\mathcal P}(X_1,X_2,X_3)=\sum_{(u,t,q)\in\mathcal P}
X_1^uX_2^tX_3^q$. For nonzero field $z$, the exact output fingerprint is
$$
 \sum_w(E_3^nT_sE_3^mf)(w)z^w
       =z^\omega G_{\mathcal P}(z^{bc},1,z^{-bH}).
$$
Negative lattice coordinates or the signed prefactor do not invalidate
the Laurent substitution; the final polynomial has exponents in
$[0,H)$. A final reflection sends $w$ to $H-1-w$, so it replaces the
linear form $(bc,0,-bH)$ by $(-bc,0,bH)$ and the prefactor by
$H-1-\omega$. The same lattice polytope is used.

At $z=0$, use the coefficient of output index zero directly. The
unreflected candidate source is the unique odd residue
$(3^{m+n}s)^{-1}\bmod K$; with reflection it is the unique source whose
unreflected output is $K-1$. Test that candidate against the raw feature
and the two blocks. Modular inversion and all tests are charged. This
avoids assigning a value to negative powers at zero.

## 4. Output prefixes preserve the three-band form

An additional requested output interval $[P,Q)$ imposes no new quotient
coordinate. Since $b>0$ and $w=bv+\delta_n$, replace the intermediate
band $U_n$ by its intersection with
$$
 \left[\left\lceil\frac{P-\delta_n}{b}\right\rceil,
       \left\lceil\frac{Q-\delta_n}{b}\right\rceil\right).
$$
For the reflected output, use instead
$$
 \left[\left\lceil\frac{H-Q-\delta_n}{b}\right\rceil,
       \left\lceil\frac{H-P-\delta_n}{b}\right\rceil\right).
$$
The latter follows from $P\le H-1-w<Q$ if and only if
$H-Q\le w<H-P$ for integer $w$. These are exact interval tests,
including signed numerators and empty intersections.

For fixed $(h,m,s,\alpha,p)$, all eight signed normal cones remain the
same as the second depth $n$, raw/source/output interval endpoints and
$\beta$ vary. Thus one acquired signed cone catalogue can serve this
entire parametric prefix family. Empty instances are handled directly;
for the others only the rational vertices and integer leaf apices must
be updated, using the checked two-apex lattice translation. All such
updates are charged. The second depth also changes the final linear
form and prefactor of the output. In particular the numerical denominator jets
at a fixed field point need not be identical across these instances;
sharing cones does not make all later specialization work free.

## 5. Acquisition and interface boundary

Depths may be supplied in binary. Read and validate their complete input
encodings, then return zero if either is at least $h$. Otherwise
$m,n<h$, so $a,b,\delta_m,\delta_n,c,\gamma,\omega$ all have $O(h)$ bits
for canonical $s$. Binary powering and arithmetic construction cost
$O(h^2\log(h+1))$ with schoolbook multiplication, in addition to reading
the supplied depth words. Testing the sharper power cutoff is included.
Raw feature parameters add their own bit lengths to this bound.

The scale can be supplied directly. If it is specified as
$s=3^r\bmod K$ with a binary natural exponent $r$, modular binary
powering costs $O(h^2(1+\mathrm{bitlength}(r)))$; it never constructs
the integer $3^r$. A long translation-only gap therefore does not
increase the dimension or the number of interval constraints. It still
has a charged encoding and powering cost.

The resulting three-dimensional rational input has bit size polynomial
in the modulus bit width $h$ and the other supplied encoding lengths,
not merely in $\log h$.
The ordinary [signed cone-acquisition route](single-carry-cone-acquisition.md)
and [unimodular lattice formula](unimodular-cone-lattice-formalization.md)
apply to these general affine bands, with all cone acquisition,
decomposition, apex, term-count and certificate costs retained. A finite
acquired expression can then use the exact degree-four-jet evaluator;
the number of terms and field construction/operations are charged.
This is a fixed-dimensional polynomial route under that stated
acquisition theorem, not a claim that an existing call has compiled
this family or that an unpriced cone catalogue is supplied.

In particular, the frozen `latte_single_carry.py` runner accepts a
specific third carry band and its specific output substitution. It
does **not** accept the generic third band above, nor its arbitrary
output linear form. A new declared interface and independent controls
are required before this extension can be executed. The current native
and ternary controls remain unchanged; this note contains no new run.

Each further genuinely separated carry block generally needs another
modular quotient in this encoding. No claim here bounds the dimension
of arbitrary mixed words, combines different widths, or controls the
number of distinct words acquired along a prefix search. This exact
local compiler can contribute to a joint visited-work ledger, but does
not itself prove a favorable average or justify random changes to a
requested target.

## 6. Checked algebraic core

[MixedCarryBlocks.lean](../formalization/Wimmelbilder/MixedCarryBlocks.lean)
checks the actual odd-index translation, its composition with the
checked first carry endpoint, the canonical two-quotient band
equivalence and uniqueness, and the affine final output/reflection.
The precise boundary is recorded in the
[formalization scope note](mixed-carry-blocks-formalization.md).
The explicit support-endpoint counting, polytope and generating-function
instantiation, binary arithmetic cost, and compiler interface remain
ordinary arguments above. It does not assume a generating-function
identity as a hypothesis or claim a formalized runtime bound.
