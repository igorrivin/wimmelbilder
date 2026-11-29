# Equal determinant targets give global units at internal parents

The common-value theorem permits the smaller singleton targets
$F(P_1)=F(P_2)=D$, where $D$ is the positive odd point determinant.
For an internal parent, simplicity is then acquired by a point-stage
test with negligible rejection probability. The resulting ratio is a
global unit, so the previous support above 3 is unnecessary.

The construction uses the existing
[rational point-pair source](square-target-point-pair-source.md) and
[two-value coefficient sampler](planted-two-smooth-values.md).
It retains their complete costs and fixed-environment qualifications.
It does not acquire extra independent roots, a shared-field surplus,
or the old unconditioned field-pool law.

## 1. A point-stage simplicity test

Fix a retained internal level and admissible parent $(\ell,s)$,
where $\ell>B$, $\ell\le Y$, and $V=Y^6$. Work on the enlarged
common good environment of the point-pair theorem. Its two actual
eligible sets $\mathcal A_1,\mathcal A_2$ use the separated
rectangles and opposite numerator parities. In particular, their
points are primitive, have $\ell\nmid b_i$ and
$a_i\equiv sb_i\pmod\ell$, and satisfy

$$
 |\mathcal A_i|\ge c\frac{\rho V^2}{\ell\log B},
 \qquad \rho\ge e^{-\Lambda_b}.
$$

Every pair has positive odd determinant
$D=a_1b_2-a_2b_1$, divisible by $\ell$, and the required slope
separation. Retain the old test $\ell^2\nmid D$ and add

$$
                         b_2^d\not\equiv b_1^d\pmod\ell.
$$

For each fixed $P_1$, the polynomial $X^d-b_1^d$ is nonzero
over $\mathbb F_\ell$ and has at most $d$ roots. For any such
denominator residue, there are at most $C(V/\ell+1)$ possible
denominators in the box, and at most $C(V/\ell+1)$ numerators
satisfying the original root congruence. Ignoring all smoothness,
roughness and parity predicates gives the upper bound

$$
 \#\{P_2\in\mathcal A_2:b_2^d=b_1^d\pmod\ell\}
                  \le C d(V/\ell+1)^2.
$$

Consequently its conditional bad fraction is at most

$$
 \varepsilon_{\rm pow}
   =\frac{C d\log B}{\rho}
      \left(\frac1\ell+\frac2V+\frac\ell{V^2}\right).
$$

At the actual source scales this is bounded by

$$
 C d\log B\,e^{\Lambda_b}
                  (B^{-1}+2B^{-6}+B^{-11})=o(1),
 \qquad B=e^{100\Lambda_b}.
$$

No independence of the arithmetic predicates is used. The estimate
is uniform in the first eligible point and every parent and level
covered by the original common good event. It does not add a new
environment-exception union.

The previous determinant estimate bounds its bad fraction by

$$
 \varepsilon_D
      =\frac{C\log B}{\rho}
                      \left(\frac1\ell+\frac\ell V\right)=o(1).
$$

Eventually each bound is at most $1/4$, so the two point tests
together accept with probability at least $1/2$, uniformly in
$P_1$. These are consequences on the proved good environment,
not executable tests for membership in that event. The finite
proposal caps and initial-range handling remain those of the
existing point source.

Draw each eligible point by its own exact rejection sampler. Reject
and redraw the entire pair if either new pair condition fails.
For each fixed environment and parent, conditional on returning,
the pair is uniform on

$$
 \{(P_1,P_2)\in\mathcal A_1\times\mathcal A_2:
       \ell^2\nmid D,\quad b_2^d\ne b_1^d\pmod\ell\}.
$$

Holding the first point while retrying the second is not the stated
algorithm. Both tests use polynomial integer arithmetic and modular
exponentiation. Their rejection multiplies the sum of the two
point-acquisition costs by at most two eventually.

## 2. The singleton target has a simple root

For an acquired pair set

$$
             D=\ell\delta,\qquad F(P_1)=F(P_2)=D.
$$

Here $\delta$ is positive and odd, with $\ell\nmid\delta$.
No factorization or smoothness test of $\delta$ is made. Both
targets are odd multiples of $D$, so they satisfy the acquired
two-point evaluation compatibility. They are smaller than the
previous central targets; all actual offset and padding guards are
retained. The target family is a singleton, with no target bit or
smooth-shell draw.

The [proved Taylor identity](planted-parent-root-gate.md), applied
to these values, gives

$$
 f'(s)\equiv b_1b_2(b_1^{-d}-b_2^{-d})\pmod\ell,
 \qquad f(X)=F(X,1).
$$

Both values also force $f(s)=0$. The point-stage power test is
therefore exactly the simplicity condition. Each incoming value
has $\ell$-adic valuation one. This does not by itself assert
that the leading coefficient is an $\ell$-unit or that the
global discriminant is an $\ell$-unit.

## 3. Complete coefficient gates and their constant cost

Write $p_{\rm acc}=67584^{-128}/4$ for the existing pointwise
coefficient acceptance. For fixed points and targets the source
still has $d-2$ free padded indices, each of length $K$.
Its content bound is now

$$
 \varepsilon_{\rm cont}
       =\mathrm{bitlength}(D)(1/3+1/K)^{d-2}.
$$

Retain the primitive-form and leading-coefficient tests from the
[ideal-source proof](planted-square-cofactor-ideals.md). The latter
has raw failure at most $1/\ell+1/K$ at the parent, because the
first free index changes the leading coefficient by $2Qb_1b_2$.

One may also retain all earlier modular-map guards explicitly.
First test $\gcd(b_i,N)$ and $\gcd(D,N)$ under the eventual
checked sizes $0<b_i,D<N$; a nonunit gives a proper factor.
On the continuing branch the same leading increment is a unit
modulo $N$. The last free index changes $f'(m_N)$ by
$2G_1G_2/Q$, a unit modulo $N$. With the actual guard $K<N$,
full-$N$ divisibility in either test has raw probability at most
$1/K$. Every proper gcd is retained as a factor exit.

Impose the finite guards

$$
 \varepsilon_{\rm cont}\le p_{\rm acc}/4,
 \qquad 1/\ell+3/K\le p_{\rm acc}/4.
$$

They hold eventually at the retained parameters. The subtraction
of these raw bad-event probabilities leaves at least
$p_{\rm acc}/2$ probability of an admitted field or factor per
coefficient trial. It needs no independence between the gates.
The coefficient gcd, unit tests and every failed trial are paid.
The retained fixed initial range uses its separately charged backup.

Keep the entire acquired pair fixed through coefficient restarts.
For that fixed pair, the returned field has the exact original
coefficient law conditioned on its two target values and the actual
admission gates. Accepted fields do not acquire a uniform marginal
law over environments or point pairs. A fixed proposal-count cap
preserves this conditional law on successful completion.

With exact recursive rational predicates, the capped point component
retains uniform conditional mean $\exp((1+o(1))\Lambda_b)$ and
successful completion tending to one on the good environment.
The extra point test changes only a bounded retry factor, and
coefficient processing adds polynomial work with bounded retry
factor $2/p_{\rm acc}$. Thus the complete component has the same
exponential scale. It is not a polynomial bound in $\log N$ or a
new complete factoring recurrence.

## 4. Global unit and actual incidence

Apply the [common-value theorem](common-value-global-unit-source.md)
with $v=D$ and $a=b=1$. Since $D\mid D^2$, it acquires

$$
             \Phi(Z)=F(P_1-ZP_2)/D\in\mathbb Z[Z],
 \qquad \Phi(0)=1,\quad [Z^d]\Phi=(-1)^d.
$$

For the admitted irreducible field,

$$
                 \eta=\frac{a_1-b_1\alpha}{a_2-b_2\alpha}
$$

is a primitive global unit of norm one, with the previously proved
polynomial inverse and legal modular image $G_1/G_2$. Its group
rank needs only $r_1+r_2-1\le d-1$: no support above 3, bad
discriminant support, or class-group term is introduced. The
existing finite quotient and parent-derivative cores apply by
substitution; no new formalization of the point-count or cost proof
is asserted.

Equal determinant targets also work at the acquired distinct-top
pairs: neither top prime divides $D$, so the targets retain the
top-prime unit condition. Their saved-seed correction is exactly
the one already acquired in the common-value theorem. For an
internal pair, by contrast, the image $G_1/G_2$ is a known rational
ratio; the new global unit is not an additional independent seed.

The remaining construction must put enough useful units into shared
fields and control the rational correction incidence. This change
improves the actual source and rank interface, but does not provide
those further relations or transfer the old field-pool law.
