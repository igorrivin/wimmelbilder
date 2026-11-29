# Source changes checked before the exceptional cubic construction

These working calculations explain why the next construction uses
an explicitly square-producing cubic. They do not alter the complete
factoring bound. All statements here are ordinary mathematics.

## 1. Conic offsets give a bounded reweighting of the old square source

For the [conic source](conic-root-source.md), let $a_\ell$ count
roots of $-1$ modulo $\ell\in\{p,q\}$, so $a_\ell\in\{0,2\}$.
On successful unit-root output the public offset is uniform on
$\mathcal V_N$, and

$$
 \lvert\mathcal V_N\rvert
       =\frac{(p-1-a_p)(q-1-a_q)}4.
$$

For $\sigma\in G=\mathrm{QR}_N$, write $r_N(\sigma-1)$ for
the number of offsets $v$ satisfying $v^2=\sigma-1$. Its public
square mass is $r_N(\sigma-1)/\lvert\mathcal V_N\rvert$.
Each prime coordinate has at most two roots, so $r_N\le4$.
Since $p,q\ge5$, each ratio $(\ell-1)/(\ell-1-a_\ell)$ is at
most two. Relative to the uniform law on $G$, the mass ratio is

$$
 r_N(\sigma-1)\,
 \frac{(p-1)(q-1)}
 {(p-1-a_p)(q-1-a_q)}
                              \le16.
$$

Four independent successful calls are therefore dominated pointwise
by $16^4$ times the old uniform-square tuple law. The private fibers
are still complete conditional on all offsets; domination concerns
only the public-square distribution.

Consequently the [bounded-height density theorem](mixed-unit-square-density.md)
still gives $O(N^{-1/2}\log N)$ for existence of any compatible
square-producing parameters in the same numerical-$O(N)$ mixed
family. Allowing the parameter choice to use the extra offsets does
not change this conclusion: existence of some compatible tuple in
that whole box is already an event of the square tuple alone.
Additional rejection may concentrate the output, but its unsuccessful
work must be charged. Early gcd factor exits remain separate.

This argument does not cover every possible atom construction from
conic offsets. It covers using that source to reweight the same
mixed-family square images.

## 2. Height growth by transport preserves the old square classes

For the septic equation $\gamma\prod_i(\gamma^2+c_i)=a$,
a nonzero rational scaling gives

$$
 \gamma'=t\gamma,\qquad c_i'=t^2c_i,\qquad a'=t^7a,
 \qquad
 \frac{(\gamma')^2+c_i'}{(\gamma')^2}
                  =\frac{\gamma^2+c_i}{\gamma^2}.
$$

Thus the three units, all seven square tests, and their square classes
are unchanged. Where the modular map is defined and $t$ is a unit,
the residues transform as
$(\sigma_0,\sigma_i)\mapsto(t\sigma_0,t^2\sigma_i)$, leaving
$R_i=\sigma_i/\sigma_0^2$ unchanged. If $t=b^2$ is supplied with
a public square root, the corresponding private representatives
$h_0'=bh_0$, $h_i'=th_i$ satisfy
$h_i'/(h_0')^2=h_i/h_0^2$. There is no new private parity.
For the literal numerator-three family, $A'=A/t^7$ must also meet
the original integer and coprimality requirements.

Translation with the actual formulas transported is likewise just
a change of presentation. If one instead asks for centered atoms
to stay equal under $\gamma'=\gamma+b$, equality would give

$$
 (c_i'-c_i)\gamma^2-2c_i b\gamma-c_i b^2=0.
$$

The degree-seven minimal polynomial forces these degree-two
coefficients to vanish. Since $c_i\ne0$, this gives $b=0$ and
$c_i'=c_i$. Nontrivial new centered atoms require new norm, ideal
and source arguments.

## 3. A fixed field with rescaling admits very few independent seeds

Fix one septic field and its atoms before drawing four independent
uniform square seeds. Use the supplied monogenic ring $\mathbb Z[\beta]$
localized only at elements with verified unit images. A map on this
ring is determined by the image of $\beta$; no map of an arbitrary
larger order or integral closure is assumed.
A modular map is determined by a root of its supplied monic
degree-seven integral polynomial. There are at most $49$ choices
modulo a distinct semiprime.

For each map, the three ratios $R_i$ are fixed. Once
$\sigma_0\in G$ is chosen, the equations
$\sigma_i=R_i\sigma_0^2$ determine the remaining squares.
All admissible rescalings therefore accommodate at most $|G|$
seed tuples per map, compared with $|G|^4$ possible tuples.
The admission probability is at most $49/|G|^3$.
A fixed public list of $M$ such field/atom descriptions gives the
union bound $49M/|G|^3$. These statements concern fields fixed
before the seed draws and rescaling of their actual atoms.

Arbitrary unit-power transport is a different operation. It changes
the ratios through modular exponents and reintroduces the
representation acquisition isolated in the
[unit-image coverage proof](mixed-unit-image-coverage.md).
That acquisition is not supplied by rescaling.

## 4. The selected continuation changes the square condition itself

The [exceptional cubic](cubic-square-construction.md) has

$$
 a=3/A,\qquad r=6T,\qquad s=6AT^2,\qquad
 c=s^2-2r,\qquad r^2=2as.
$$

These equations force the unit to be a square by an actual
polynomial identity. Its compatible quartic congruence is soluble
with a usable map for at least one quarter of the fresh square
source. The remaining modular root acquisition is explicit.

Once $A\bmod N$ is fixed by the source, changing $A$ by multiples
of $3N$, or enlarging a representative of $T$, leaves that modular
quartic unchanged. Larger numerical lifts alone do not solve this
remaining equation.
