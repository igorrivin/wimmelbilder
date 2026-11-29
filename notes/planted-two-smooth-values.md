# Exact field sampling with two prescribed smooth values

For two supplied, sufficiently separated primitive points, an exact
coefficient sampler can plant two known smooth values in one field.
The determinant of the points supplies a convenient compatible
value family. The output is the original coefficient-window law
conditioned on that family, with all conditioning and failed work
explicitly charged.

This extends the [one-point sampler](planted-smooth-value-field-source.md).
The [Lean companion](two-point-coefficient-kernel-formalization.md)
checks the literal quadratic convolution, both homogeneous evaluations,
terminal coefficients and integer path uniqueness. The evaluation
lattice, sampling law and expected-work estimates below are ordinary
proofs.
It does not acquire the input points or their determinant
factorization. Nor does it transfer the old common-pool or recursive
success theorem to the more heavily conditioned field law.

## 1. The finite inputs

Fix the same odd degree $d\ge3$, rational environment $(r,Q)$,
and original forms and coefficient windows:

$$
 G(X,Y)=QX-rY,\qquad \widehat F(r,Q)=N,\qquad
 F_0=\widehat F+G R_{c^{\rm bin}},\qquad
 F=F_0+2w\widehat F+2G R_c,
$$

$$
 R_c=\sum_{j=0}^{n}c_jX^{n-j}Y^j,\qquad n=d-1,
 \qquad W<w\le2W,\quad -H\le c_j\le H.
$$

Here $c^{\rm bin}\in\{0,1\}^d$ is the original parity
correction, distinct from the particular coefficient
solution acquired below. The sampled parameters $w,c$
are independent and uniform before conditioning.
As in the original source, $\gcd(r,Q)=1$,
$Q$ is a unit modulo odd $N$, and $F_0$ reduces modulo two
to the prescribed irreducible degree-$d$ form. Write $\nu_g$
for this original raw law.

Supply primitive positive points $P_i=(a_i,b_i)$, $i=1,2$,
and put

$$
 \rho_i=a_i/b_i,\qquad
 0<\rho_i\le11/12,\qquad
 |\rho_1-\rho_2|\ge1/128,
$$

$$
 \Delta=|a_1b_2-a_2b_1|,\quad
 G_i=G(P_i),\quad A_i=\widehat F(P_i),\quad f_i=F_0(P_i).
$$

Require $\Delta$ odd, $G_1G_2\ne0$, and
$\gcd(N,G_1G_2)=1$. All these are actual integer tests.
The points need not belong to the same geometric box.

For the coefficient kernel set

$$
 L_i(X,Y)=b_iX-a_iY,\qquad
 \beta=b_1b_2,\quad \zeta=b_1a_2+a_1b_2,\quad
 \chi=a_1a_2.
$$

Thus $L_1L_2=\beta X^2-\zeta XY+\chi Y^2$.
Also put

$$
 M_w=|G_1G_2|,\qquad h=2H+1,\qquad
 K=\lceil h/\beta\rceil,\qquad K_w=\lceil W/M_w\rceil.
$$

Use the following explicit guards:

$$
 W\ge2M_w,\qquad H\ge22528(\beta+1),\qquad K\ge2(n-1),
$$

$$
 |f_i|+4W|A_i|
                   \le\frac{H|G_i|b_i^n}{2048}
                         \qquad(i=1,2).
$$

The target sets $\mathcal V_i$ will have acquired uniform
samplers and consist of values

$$
 v_i=\Delta z_i,\qquad z_i\text{ odd},\qquad
                 |v_i|\le\frac{H|G_i|b_i^n}{2048}.
$$

Section 6 supplies factored smooth instances. First the
exact integral compatibility of every such pair is proved.

## 2. The complete evaluation lattice and multiplier period

Let $\mathcal H_e$ denote the integer homogeneous
degree-$e$ forms. For $e\ge1$ define

$$
 \Gamma_e=\{(T(P_1),T(P_2)):T\in\mathcal H_e\}.
$$

Choose an integer linear form $U$ with $U(P_2)=1$.
Together with $L_2$, its coefficient matrix is unimodular,
up to sign. In these coordinates $P_2=(1,0)$ and
$P_1=(u,\pm\Delta)$, where $\gcd(u,\Delta)=1$.
Consequently

$$
 \Gamma_e=\{(x_1,x_2)\in\mathbb Z^2:
                           x_1\equiv u^e x_2\pmod\Delta\}.
$$

Indeed the constant coefficient in the second coordinate
fixes $x_2$. The possible remaining first-coordinate
differences generate the ideal

$$
 (\Delta u^{e-1},\Delta^2u^{e-2},\ldots,\Delta^e)
                                                    =\Delta\mathbb Z.
$$

This proves sufficiency as well as necessity. Extended
gcds or integer normal form acquire a realizing form in
polynomial bit work; no factorization of $\Delta$ is
needed for this calculation.

For $e\ge2$, the kernel of this evaluation is precisely

$$
                         L_1L_2\,\mathcal H_{e-2}.
$$

A form vanishing at $P_i$ is divisible by its primitive
linear factor $L_i$ over $\mathbb Q$. The two factors
are distinct, and their product is primitive. Gauss'
lemma therefore makes the quotient integral.

Now define a homomorphism

$$
 \Phi:\Gamma_d\longrightarrow\mathbb Z/M_w\mathbb Z,\qquad
       (T(P_1),T(P_2))\longmapsto T(r,Q)\pmod{M_w}.
$$

It is well defined: two realizing forms differ by
$L_1L_2 S$, whose value at $(r,Q)$ is
$G_1G_2 S(r,Q)$. It is onto, because a linear form
$U_g$ with $U_g(r,Q)=1$ exists and
$zU_g^d$ realizes every residue $z$.

Its kernel is exactly

$$
                    \mathrm{diag}(G_1,G_2)\Gamma_n.
$$

One inclusion follows by taking $T=G R$.
Conversely, if $T(r,Q)$ is divisible by $M_w$, choose
$S\in\mathcal H_{d-2}$ with

$$
                         S(r,Q)=T(r,Q)/(G_1G_2).
$$

For example, use this integer times $U_g^{d-2}$.
Then $T-L_1L_2S$ vanishes at $(r,Q)$ and is divisible
by the primitive form $G$ over the integers. It has
the same values at $P_1,P_2$, proving the other
inclusion. In particular

$$
       \Gamma_d/
          \mathrm{diag}(G_1,G_2)\Gamma_n
                         \simeq\mathbb Z/M_w\mathbb Z.
$$

This proves the full cyclic multiplier period, including
noncoprime $G_1,G_2$ and all prime-power divisors of their
product. No cancellation of a common divisor is assumed.

Because $\Delta$ is odd, choose the odd lift $\eta$ of
$u^d$ modulo $\Delta$. It is a unit modulo $2\Delta$.
The odd values $f_i$ satisfy
$f_1\equiv\eta f_2\pmod{2\Delta}$.
Every proposed pair $v_i=\Delta z_i$ with odd $z_i$
also satisfies this congruence. Hence

$$
                      t_i=(v_i-f_i)/2
$$

is an integer pair in $\Gamma_d$.
Acquire a realizing form $T$. Since $\widehat F(r,Q)=N$
and $N$ is a unit modulo $M_w$, precisely one residue
class

$$
                    w\equiv T(r,Q)N^{-1}\pmod{M_w}
$$

has
$(t_1-wA_1,t_2-wA_2)\in
\mathrm{diag}(G_1,G_2)\Gamma_n$.
The class does not depend on the chosen realizing form.
For each such $w$, the residuals

$$
                       \xi_i=\frac{t_i-wA_i}{G_i}
$$

are integers and belong to the actual lattice $\Gamma_n$.
An integral coefficient vector $c^{(0)}$ with these two
evaluations is acquired by integer normal form.

## 3. The padded coefficient algorithm

Draw $v_1,v_2$ independently and uniformly from their
sets. Compute the multiplier class from Section 2.
Let $w_{\min}$ be its first representative greater than
$W$. Draw $j_w$ uniformly from
$\{0,\ldots,K_w-1\}$, set $w=w_{\min}+M_wj_w$,
and reject if $w>2W$.

For an admitted $w$, compute $\xi_i$ and one deterministic
integral realizing vector $c^{(0)}$. Every coefficient
solution is uniquely

$$
 R_c=R_{c^{(0)}}+L_1L_2 S,\qquad
                  S=\sum_{j=0}^{n-2}u_jX^{n-2-j}Y^j.
$$

Set $u_{-2}=u_{-1}=0$. For $j=0,\ldots,n-2$, calculate

$$
                 r_j=c^{(0)}_j-\zeta u_{j-1}+\chi u_{j-2}.
$$

Let $c_{j,\min}$ be the first integer at least $-H$
congruent to $r_j$ modulo $\beta$. Choose uniformly
$t_j\in\{0,\ldots,K-1\}$, put
$c_j=c_{j,\min}+\beta t_j$, and reject if $c_j>H$.
Otherwise set $u_j=(c_j-r_j)/\beta$.

The last two coefficients are forced:

$$
 \begin{aligned}
 c_{n-1}&=c^{(0)}_{n-1}-\zeta u_{n-2}+\chi u_{n-3},\\
 c_n&=c^{(0)}_n+\chi u_{n-2}.
 \end{aligned}
$$

Reject unless both are in $[-H,H]$. The negative-index
convention covers $n=2$. On success return the raw form,
its coefficient tuple and both factored values.

Each returned form has the specified evaluations.
Conversely, the integral kernel description gives every
original coefficient tuple in this two-value fiber a
unique quotient $S$, hence a unique sequence of padded
indices. The original map $(w,c)\mapsto F$ is injective
by evaluation at $(r,Q)$ followed by cancellation of $G$.
Every accepted original source tuple therefore has trial
mass exactly

$$
                  \frac1{|\mathcal V_1||\mathcal V_2|
                                      K_wK^{n-1}}.
$$

Restarts give exactly the original law

$$
              \nu_g\bigm|
                 \{F(P_1)\in\mathcal V_1,
                   F(P_2)\in\mathcal V_2\}.
$$

The accepted pair of values is weighted by its original
coefficient-fiber size; it need not remain an independent
uniform pair after acceptance. No uniformity of the
altered field marginal is assumed.

## 4. A constant acceptance probability

The finite central guards imply

$$
                         |\xi_i|/b_i^n\le H/2048.
$$

The padded multiplier step succeeds with probability at
least $1/2$. At every prefix, each full coefficient
interval contains at least $K-1$ representatives of
its residue class, so an unrestricted coefficient step
passes with conditional probability at least $1-1/K$.

For the last $\min(n-1,128)$ selected coefficients,
restrict to $|c_j|\le H/22528$. Each required residue
class has at least $H/(22528\beta)$ such representatives:
the guard $H\ge22528(\beta+1)$ pays the end losses.
Since $K\le3H/\beta$, each of these restrictions has
conditional probability at least $1/67584$.

Put $r_*=\min(n-1,128)$ and $u_*=n-1-r_*$.
Multiplying the successive conditional bounds gives

$$
 (1-1/K)^{u_*}\,67584^{-r_*}
       \ge(1-u_*/K)\,67584^{-r_*}
       \ge\tfrac12\,67584^{-128}.
$$

No step is conditioned on a future small-coefficient
restriction in this calculation.

To check the forced coefficients, put

$$
             R_i=\frac{\xi_i}{b_i^n}
                      -\sum_{j=0}^{n-2}c_j\rho_i^{n-j}.
$$

They satisfy the actual two-by-two system

$$
                    \rho_i c_{n-1}+c_n=R_i.
$$

The restricted coefficient tail contributes at most

$$
                   \frac{11H}{22528}=H/2048.
$$

If earlier unrestricted terms exist, their contribution
is at most $11H(11/12)^{128}<H/2048$.
Here $2\cdot11^8<12^8$ gives
$(11/12)^{128}<2^{-16}$.
Thus $|R_i|<3H/2048$.
The supplied separation gives

$$
 \begin{aligned}
 |c_{n-1}|
   &=\left|\frac{R_1-R_2}{\rho_1-\rho_2}\right|<3H/8,\\
 |c_n|
   &=\left|\frac{\rho_1R_2-\rho_2R_1}{\rho_1-\rho_2}\right|
                                                            <3H/8.
 \end{aligned}
$$

Every such path therefore passes the final box checks.
One complete trial succeeds with probability at least

$$
                           p_2=\frac14\,67584^{-128}.
$$

This is a fixed constant independent of degree and all
numerical window sizes. It is intentionally conservative.
The proof does not estimate acceptance by the original
probability of two smooth values or of their determinant
divisibility.

## 5. Arithmetic work and the derivative gate

The evaluation matrices have at most $d+1$ columns and
entries of polynomial bit length in the expanded input.
Extended gcds and integer normal form acquire the
realizing forms, multiplier residue and particular
coefficient vector in polynomial bit work. Their output
vectors have polynomial bit length. During the triangular
recursion, at most $d$ additions, multiplications and
exact divisions per vector entry preserve a polynomial
bit bound, even if the chosen particular solution is
larger than the target box.

Uniform padded indices are drawn exactly from finite
integer intervals. Once each value marginal is acquired
in polynomial expected work, a full trial has polynomial
expected work and the constant $p_2$ gives the same
bound for the completed conditional sampler. Failed
trials, including their value draws and normal forms,
are charged. The renewal argument does not assume
independence of trial duration and success. Termination
is almost sure with finite mean, not on every infinite
random tape.

The output preserves $F(r,Q)=N(1+2w)$ and the original
irreducible reduction modulo two. Its primitive part
is irreducible over $\mathbb Q$. All original content,
leading-coefficient and parent-admission tests are
still made.

There is also a direct derivative-gate bound for the
new law. Assume $2H+1<N$ and the original coefficient
height guards. Fix a prefix before the last padded
coefficient choice. Increasing its index by one adds
$L_1L_2Y^{n-2}$ to $R_c$, and hence adds

$$
                    2G L_1L_2Y^{d-3}
$$

to the form. At $m_N=rQ^{-1}\pmod N$, the change of
its $X$-derivative is

$$
                    2Q L_1(m_N,1)L_2(m_N,1)
                         =2G_1G_2Q^{-1}\pmod N.
$$

This is a unit. There are $K<N$ possible indices,
so at most one gives derivative zero modulo $N$.
The raw trial probability of that outcome is at most
$1/K$; after successful coefficient sampling it is at
most $1/(Kp_2)$. Proper gcds are factor exits.
Content and leading-coefficient gcds equal to $N$ are
excluded by the same strict height guards as before.
This proves the rejection estimate directly under the
conditioned sampler, rather than transferring the old
unconditional derivative probability.

## 6. Factored targets and the actual source windows

For the full-value version, supply the complete
factorization of an odd $y$-smooth $\Delta$. Set

$$
             X_i=\left\lfloor
                 \frac{H|G_i|b_i^n}{4096\Delta}\right\rfloor,
 \qquad
 \mathcal V_i=\{\Delta z:X_i<z\le2X_i,
                                  z\text{ odd }y\text{-smooth}\}.
$$

The central bounds hold exactly. The
[uniform factored smooth-shell sampler](tilted-smooth-shell-source.md),
with the odd-output correction proved in the one-point
note, acquires each marginal when

$$
 X_i\ge2,\qquad
 \mathrm{bitlength}(X_i)^4\le y,\qquad
 y^{\mathrm{bitlength}(\mathrm{bitlength}(X_i))}\le X_i.
$$

The supplied factorization of $\Delta$ then gives the
complete factorization of each full value. No prime
base is enumerated by this value sampler.

The internal-parent variant is different. Supply an
odd prime $\ell>y$, a known $y$-smooth integer $\delta$,
and points in the same admissible root lattice modulo
$\ell$, with

$$
 \ell\nmid NQb_1b_2G_1G_2,\qquad
 a_i\equiv sb_i\pmod\ell,\qquad
                       \Delta=\ell\delta.
$$

Then $v_\ell(\Delta)=1$ and the same choices
$v_i=\Delta z_i$ give
$F(P_i)/\ell=\delta z_i$ $y$-smooth, with incoming
valuation exactly one. The full values are not asserted
to be $y$-smooth. Compatibility, coefficient sampling
and the acceptance proof are unchanged. Raw root
congruences follow since $\ell\nmid b_i$.
The content and ideal-admission checks must still be
performed; a raw root congruence alone is not a
primitive-field ideal certificate.

These distinctions matter for the source domain.
Two points in the same active top-parent lattice have
that parent prime $p>y$ dividing $\Delta$, so they
cannot satisfy the full-value version's $y$-smooth
determinant hypothesis. For a common internal parent,
division by its one required factor gives precisely
the variant above. Neither version assumes that
suitable points or smooth determinants have already
been acquired by the old geometric proposal.

For points from the original source boxes, with
$V_i\le V_0$, the same geometric estimates give
$\rho_i<11/12$ and

$$
 \frac{|A_i|}{|G_i|b_i^n}\le12d(d+1)2^d,\qquad
 \frac{|R_{c^{\rm bin}}(P_i)|}{b_i^n}\le12.
$$

The windows

$$
 W=M^2V_0^2E^4,\qquad
 H=2^{d+20}d^{10}WE^4,\qquad E=2^{d^2m_b},
$$

dominate all the displayed multiplier, coefficient and
central-height guards. In particular
$|G_1G_2|\le M^2V_0^2/64$ and
$\beta\le9V_0^2/16$.
The guards can be checked literally before sampling.
The point-separation and determinant-factorization
conditions are additional supplied inputs; the old
window bounds do not prove them.

Since $\Delta\le b_1b_2\le V_0^2$ and the selected
points have separated ratios, the chosen smooth-shell
scales remain in the source's comparable $u\asymp d$
range for same-level points. More generally the displayed
integer smooth-shell guards are required explicitly.
Their satisfaction and both points' rational eligibility
are not inferred for arbitrary supplied cross-level
inputs.

## 7. The exact law and its limits

All choices depend only on public data and fresh public
randomness. If the points and their supplied factorizations
were selected from public square images, the resulting
field and all its gates still depend on private roots
only through those images. Full conditional private-root
fibers are preserved. Reusing old roots does not provide
fresh independent directions.

The exact raw output is $\nu_g$ conditioned on the
two explicitly restricted value shells. In particular
the forced $\Delta$ divisibility can impose a substantial
change of law even when both values are easily acquired.
No old incoming profile, common-pool success probability,
or conditional moment theorem is inherited from the
one-point result.

If points are randomized by an outer construction, they
must be held fixed through the coefficient restarts to
obtain a stated mixture of these conditional laws.
Acquiring their rational eligibility, separation and
known smooth determinant remains part of that outer
construction. Sampling another field after fixing two
values is also distinct from finding two values in an
already fixed field.

The acquired operation is thus an exact polynomial-expected
two-value conditioned source for the supplied compatible
inputs, including the stated internal-parent cofactor
variant. A complete factoring improvement requires a
paid input-acquisition and shared-field analysis beyond
this finite construction.
