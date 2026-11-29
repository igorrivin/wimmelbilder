# A flexible setup scale for the common-value unit source

The common-value source does not need the setup scale
$M\asymp N^{1/d}$ once its output is read as a global unit rather
than as a smooth algebraic value. A Bezout construction acquires the
source forms at any supplied scale of polynomial binary length.
Explicit coefficient windows then meet the finite two-point sampler's
guards, including at degree three. A content-unit test supplies one
common modular map for all acquired ratios; leading-coefficient,
derivative, determinant and discriminant inverses are unnecessary
for this map. In the cubic case, an additional explicit public
perturbation forces exactly one real embedding while preserving the
pair values and the common-map guard.

This is a polynomial-cost conditional field source for supplied
compatible points. The [square rational-cofactor point source](square-rational-cofactor-point-source.md)
acquires such points at the enlarged scale. Neither result supplies
enough independent saved-seed rows in one field, or transfers an old
shared-field distribution theorem to this new coefficient law.

## 1. Acquiring the source forms at a free scale

Let $N$ be odd, and let $d\ge3$ be odd. Supply a positive integer
$M$, a known prime $3M/4<Q\le M$ coprime to $N$, and an integer
$M/2<r\le3M/4$. All costs of acquiring this environment are charged.
In particular $0<r<Q$ and $\gcd(r,Q)=1$.

Extended gcd acquires integers $u,v$ with

$$
 ur+vQ=1,\qquad |u|,|v|\le M.
$$

Put $L=uX+vY$ and $G=QX-rY$. Supply an irreducible homogeneous
degree-$d$ form $E$ over $\mathbb F_2$ with leading coefficient one.
Its acquisition is part of the input cost. For the fixed cubic
application use the explicit form

$$
                         E=X^3+XY^2+Y^3.
$$

An irreducible form of degree at least two has value one at every
nonzero point of $\mathbb F_2^2$. Thus $E(r,Q)=1$ modulo two.
Define

$$
 \widehat F=N L^d.
$$

Then $\widehat F(r,Q)=N$ and
$E-\widehat F$ modulo two vanishes at $(r,Q)$.
It is therefore divisible by the nonzero linear form $G$ over
$\mathbb F_2$. Polynomial division acquires its degree-$(d-1)$
quotient, and lifting its coefficients to $\{0,1\}$ gives an
integer form $T$. Set

$$
 F_0=\widehat F+GT,\qquad
 F=F_0+2w\widehat F+2G R_c,
 \qquad
 R_c=\sum_{j=0}^{d-1}c_jX^{d-1-j}Y^j.
$$

The literal identities are

$$
 F(r,Q)=N(1+2w),\qquad F\bmod2=E.
$$

For supplied integers $W,H>0$, the new raw law chooses
$W<w\le2W$ and $-H\le c_j\le H$ independently and uniformly.
It has exactly the algebraic form required by the
[two-point coefficient sampler](planted-two-smooth-values.md),
with $T$ as its binary parity correction. This is a newly specified
law; the old choice of $M$ or its field-pool estimates are not used.

The parameterization is injective: evaluating at $(r,Q)$ recovers
$w$, after which cancellation of $2G$ recovers $R_c$.
Conversely, every integer form with the specified reduction modulo
two and value $N(1+2w)$ has this representation. After subtracting
$F_0+2w\widehat F$ and dividing by two, its vanishing at $(r,Q)$
makes it integrally divisible by the primitive form $G$.

The coefficients have polynomial bit length in the expanded input:
those of $\widehat F$ have length
$O(\log N+d\log M+d)$, and $T$ is binary. All polynomial
arithmetic here has degree at most $d$.

## 2. Explicit windows and the cubic acceptance constant

Supply primitive positive points $P_i=(a_i,b_i)$ with

$$
 0<a_i/b_i\le11/12,\qquad
 |a_1/b_1-a_2/b_2|\ge1/128.
$$

Write $D=a_1b_2-a_2b_1$ and assume $D$ is positive and odd.
Require $G_i=G(P_i)\ne0$ and $\gcd(N,G_1G_2)=1$.
These are executable tests; a proper gcd is a factor exit.
For this note choose either common singleton target

$$
                   F(P_1)=F(P_2)=v_0,
                   \qquad v_0\in\{D,D^2\}.
$$

Both are odd multiples of $D$, so the complete evaluation-lattice
compatibility from the two-point sampler applies. No factorization
of $D$ is required. More general supplied target sets are possible
under that sampler's actual finite compatibility conditions, but
are not assumed here.

Put $n=d-1$, $\beta=b_1b_2$, $A_i=\widehat F(P_i)$,
$f_i=F_0(P_i)$ and $R_i=|G_i|b_i^n$. One explicit choice is

$$
 W=2|G_1G_2|,
$$

$$
 H=\left\lceil\max\left\{
 22528(\beta+1),\ \beta N,\ \beta(n-1),\ 1,
 \max_{i=1,2}\frac{2048(|f_i|+4W|A_i|+|v_0|)}{R_i}
                       \right\}\right\rceil.
$$

All denominators in this formula are positive. In particular
$K=\lceil(2H+1)/\beta\rceil\ge N$, and the literal guards
on the multiplier period, padded coefficient count, offsets and
target sizes all hold. Integer ceilings and comparisons acquire
these windows with polynomial bit work. No loop has length $W$,
$H$, $K$ or $|G_1G_2|$.

The existing proof can retain its degree-dependent constant.
With $r_d=\min(d-2,128)$, the last $r_d$ selected coefficients
have conditional small-interval probability at least $67584^{-1}$
each. The earlier unrestricted selections jointly pass with
probability at least $1/2$, and the padded multiplier passes with
probability at least $1/2$. The same forced-terminal-coefficient
bounds therefore give

$$
                  p_d=\frac14\,67584^{-r_d}.
$$

This is a lower bound on one complete coefficient trial, including
all its padding failures. At degree three it gives

$$
                         p_3=1/270336.
$$

Every returned original parameter tuple still has exactly the same
trial mass $1/(K_wK^{d-2})$, where
$K_w=\lceil W/|G_1G_2|\rceil$. Consequently restarts with the
points fixed give the exact raw coefficient law conditioned on
the two values. The larger windows do not alter this path-count
argument.

For a concrete polynomial-bit application, take

$$
                 d=3,\quad M=N^2,\quad W=N^{20},\quad H=N^{100}.
$$

Suppose the point source gives $0<a_i,b_i<M$, as its enlarged
rectangles do. Then $|G_i|\le2M^2$, $\beta<M^2$, and
$|v_0|\le M^4$. The explicit Bezout construction gives

$$
 |\widehat F(P_i)|\le8NM^6,
 \qquad |F_0(P_i)|\le8NM^6+6M^4.
$$

Thus the offset plus target is at most $47N^{33}$ for $N\ge2$,
whereas the required cap is at least $N^{100}/2048$.
The other finite guards follow from
$|G_1G_2|\le4N^8$ and $\beta<N^4$.
For example $N\ge16$ suffices for all these window comparisons.
All guards may also be tested literally. These powers of $N$ have
only $O(\log N)$ bits at fixed degree.

## 3. A content-unit guard at fixed degree

The raw form may have odd content. Let $e$ be the positive gcd of
all its coefficients. Compute $g=\gcd(e,N)$: a proper nontrivial
$g$ is a factor, $g=N$ rejects, and $g=1$ admits the form.
There is no requirement that $e=1$.

Here is a bound under the actual padded trial, rather than the
unconditioned coefficient law. Fix the targets and an admitted
multiplier $w$. All integral solutions are

$$
       F=F^{(0)}+2G L_1L_2 S,
       \qquad L_i=b_iX-a_iY,\quad \deg S=d-3.
$$

Multiplication by $2G L_1L_2$ is injective over
$(\mathbb Z/N\mathbb Z)[X,Y]$. Indeed each linear factor is
primitive over the integers. Modulo every prime dividing odd $N$
their product is nonzero, so polynomial multiplication is injective
over that residue field. Induction through each prime power, then
the Chinese remainder theorem, proves the assertion modulo $N$.
This proof does not require factoring $N$ in the algorithm.

It follows that divisibility of every coefficient of $F$ by $N$
determines at most one vector of the $d-2$ coefficients of $S$
modulo $N$, or none. In the padded sampler each such coefficient
has the form $u_{j,\min}(\text{previous indices})+t_j$, with
$t_j$ uniform on $\{0,\ldots,K-1\}$. Conditional on each prefix,
one specified residue has probability at most $1/N+1/K$.
Continuing the index calculation even past a rejected prefix can
only enlarge the event being bounded. Hence

$$
       \Pr(N\mid e\text{ in a raw trial})
                     \le(1/N+1/K)^{d-2}.
$$

For $K\ge N$ and $N\ge4/p_d$, this is at most $p_d/2$.
Combining it with the coefficient acceptance lower bound proves
that a complete trial returns a field or a proper factor with
probability at least $p_d/2$. There is no assumption of independence
between these two events. The finite exceptional range is handled
by a charged fixed-size backup, or the component is used only when
the displayed finite guards hold.

In particular the cubic threshold is fixed, and the complete mean
number of trials is at most $540672$. Every failed coefficient
trial and every gcd calculation is included. Exact count-capped
versions may report failure and retain the same conditional output
law; a caller's backup is separately charged.

Conditional on returning a field, its law is exactly the new raw
coefficient law conditioned on the two targets and
$\gcd(\mathrm{content}(F),N)=1$. Proper-factor exits do not alter
the relative masses of returned field tuples. The form's primitive
part is irreducible of degree $d$ over $\mathbb Q$: its content is
odd and its reduction modulo two is the specified irreducible form.

## 4. The integer identity and a common modular map

Let $f(T)=F(T,1)$ and let $\alpha$ be a root of its primitive
irreducible part. Define

$$
 \xi_i(T)=a_i-b_iT,\qquad
 \eta=\xi_1(\alpha)/\xi_2(\alpha),\qquad
 \Phi(Z)=F(P_1-ZP_2)/v_0.
$$

The [common-value theorem](common-value-global-unit-source.md)
proves $\Phi\in\mathbb Z[Z]$, constant coefficient one and leading
coefficient $(-1)^d$. Both $\xi_i(\alpha)$ are nonzero, since
$d\ge3$ and the minimal polynomial of $\alpha$ is irreducible.
The inverse Mobius formula

$$
                  \alpha=\frac{a_1-a_2\eta}{b_1-b_2\eta}
$$

has nonzero denominator because $D\ne0$. Thus
$\mathbb Q(\eta)=\mathbb Q(\alpha)$, and $(-1)^d\Phi$ is
the actual monic minimal polynomial of $\eta$.
In particular $\eta$ is a global unit of norm one. If
$\Phi(Z)=1+\sum_{j=1}^d\phi_jZ^j$, its acquired inverse is
$-\sum_{j=1}^d\phi_j\eta^{j-1}$.

The following identity is over the integers:

$$
 \sum_{j=0}^d\phi_j\xi_1(T)^j\xi_2(T)^{d-j}
                       =\frac{(-D)^d}{v_0}\,f(T).
$$

It follows by substituting
$\xi_2(T)P_1-\xi_1(T)P_2=-D(T,1)$ into the homogeneous form.
The displayed scalar is an integer because $v_0\mid D^2$ and
$d\ge2$. This proves the cleared identity without inverting
$D$ or $v_0$.

Put $m=rQ^{-1}\pmod N$. The literal source value gives $f(m)=0$,
and $\xi_i(m)=G_i/Q$ is a unit. Therefore

$$
                        \Phi(G_1/G_2)=0\pmod N.
$$

Already this gives the direct order map
$\mathbb Z[\eta]\to\mathbb Z/N\mathbb Z$ taking
$\eta$ to $G_1/G_2$, even without the content-unit guard.
No leading coefficient or derivative is inverted.

For several ratios in the same field, separate order maps should
not simply be presumed to agree. The content-unit guard provides
the needed common map. Write $f_*=f/e$ for the primitive minimal
polynomial; since $e$ is a unit modulo $N$, $f_*(m)=0$.
Gauss' lemma identifies the kernel of
$\mathbb Z[T]\to\mathbb Z[\alpha]$ as $(f_*)$, including when
$f_*$ is nonmonic. Hence evaluation $\alpha\mapsto m$ defines
an actual map on $\mathbb Z[\alpha]$. Localize at all the
linear denominators used by the supplied ratios. Their images are
the verified units $G_i/Q$, so the map extends and restricts to
one map on the whole acquired unit-row ring.

This is the joint-map reason for retaining the content-unit test.
There is no discriminant, maximal-order, leading-coefficient,
derivative, determinant or individual-denominator gcd gate in this
argument. The explicit $Q$ and $G_i$ unit hypotheses remain.

## 5. Costs, private roots and the remaining construction

At fixed cubic degree, $M=N^2$, $W=N^{20}$ and $H=N^{100}$,
all source forms, point evaluations, normal forms, padded choices,
content gcds, unit polynomials and their inverses have polynomial
bit length and polynomial acquisition cost. The constant expected
trial count above makes the full two-point component polynomial
in the bit length of its supplied inputs. Environment acquisition
and the point source's own success/failure costs remain included
when these components are composed. The good-environment event for
points is not an executable membership oracle.

For the square-cofactor points
$G_i=-p_i z_i^2$, with all displayed residues units modulo $N$,
the acquired image is

$$
                  \psi(\eta)=\frac{p_1z_1^2}{p_2z_2^2}.
$$

In particular if a whole saved seed has public square
$R=p_1/p_2$ and private root $h$, then

$$
                  R'=R(z_1/z_2)^2=\psi(\eta),
                  \qquad h'=h z_1/z_2
$$

is its corrected row and root. For general paired signs use the
already acquired public correction in the point-source note.
All source, target, content and map decisions use the public square
images and fresh public coins. Consequently this transformation
preserves every complete conditional private-root fiber exactly.
It does not turn repeated use of one saved root into fresh seeds.

The sampler above has no signature condition. The next section
acquires the one-real-embedding signature for its single pair by
public postprocessing. It still supplies only one pair ratio per
field. Even a common environment does not make independently
constructed fields the same field. Obtaining compatible,
independently seeded rows in one actual field remains required;
the [elementary cubic reader](elementary-cubic-unit-readout.md)
acquires an odd relation once two such norm-one units and their
common map are supplied. No improved complete factoring bound
follows merely from the polynomial cost of these components.

## 6. Acquiring one real embedding for a single pair

Take an admitted cubic $F$ from the preceding sampler. Keep its
points, $D>0$ and common value $v_0>0$ fixed, and define

$$
                 F_t=F+2NtL_1^2L_2,
                 \qquad L_i=b_iX-a_iY.
$$

Every integer $t$ preserves both target values, the reduction
modulo two, and every coefficient modulo $N$. In particular the
content-unit guard remains true, the common modular root is the
same $m=rQ^{-1}$, and both $G_i$ remain verified units. This is a
change to the actual field polynomial, not an assertion that its
previous conditioned distribution has a large signature event.

Here is an explicit choice of $t$ that forces one real embedding.
First use a formal parameter $T$ in $F+T L_1^2L_2$, and translate
the dehomogenized variable by $a_1/b_1$. Writing the translated
polynomial as $A(T)z^3+B(T)z^2+C(T)z+D_0(T)$ gives

$$
 A(T)=A(0)+b_1^2b_2T,\qquad
 B(T)=B(0)+b_1DT,\qquad
 C(T)=C(0),\qquad D_0(T)=v_0/b_1^3.
$$

The cubic discriminant is

$$
 B^2C^2-4AC^3-4B^3D_0-27A^2D_0^2+18ABCD_0.
$$

Its only term of degree three in $T$ is $-4B^3D_0$.
Translation preserves the discriminant, so its leading coefficient
as a polynomial in $T$ is exactly

$$
                         -4D^3v_0<0.
$$

Acquire the actual integer discriminant polynomial after the
substitution $T=2Nt$:

$$
 \mathcal D(t)=-a t^3+c_2t^2+c_1t+c_0,
 \qquad a=4D^3v_0(2N)^3>0.
$$

All its coefficients are computed by a fixed number of exact
polynomial operations. Put

$$
 t=1+\left\lceil
           \frac{|c_0|+|c_1|+|c_2|}{a}
                                      \right\rceil.
$$

For $t\ge1$ the sum of the absolute values of its lower terms is
at most $(|c_0|+|c_1|+|c_2|)t^2<a t^3$. Thus
$\mathcal D(t)<0$. The leading coefficient of $F_t(X,1)$
is still odd, so it remains a cubic. Its primitive part remains
irreducible by reduction modulo two, and a negative cubic
discriminant gives exactly one real embedding. Removing its
positive content scales the discriminant by a positive fourth
power and does not change this conclusion.

The coefficient lengths of $\mathcal D$, $t$ and $F_t$ are
polynomial in the supplied input lengths. This is an actual
deterministic polynomial-bit completion, with no search for a
favorable discriminant sign. If the points have $G_i<0$, as the
square-cofactor top source does, the new multiplier is explicitly

$$
 w'=w+tL_1(r,Q)^2L_2(r,Q)>w>0,
 \qquad F_t(r,Q)=N(1+2w').
$$

It need not lie in the old multiplier window. The final law is
the pushforward of the exact pre-perturbation conditional source
under this deterministic public operation. It is not claimed to
be uniform on a new coefficient box or to inherit an old
shared-field pool law.

Apply the common-value construction to $F_t$ to acquire its global
unit $\eta_t$. The content-unit guard and the integer identity in
Section 4 give the same public image $\psi_t(\eta_t)=G_1/G_2$.
Thus the corrected saved square and root need no change. All
private fibers remain exact because the perturbation is public.
This acquires one independently seeded norm-one unit in a cubic
field with one real embedding, at polynomial component cost.
It does not preserve further prescribed values at distinct points:
the perturbation only vanishes at the two supplied points.
Acquiring two whole-seed rows in the same field remains separate.
