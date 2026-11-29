# A simple parent root from two disjoint target shells

The [two-point coefficient sampler](planted-two-smooth-values.md)
can impose a simple root at its supplied common parent without an
estimate for smooth numbers in residue classes. A preliminary target
test has acceptance at least one half for every pair of underlying
shell elements. The exact conditioned coefficient law and the
degree-independent coefficient acceptance bound are retained.

The [Lean companion](parent-root-gate-formalization.md) derives the
Taylor remainder, the integer derivative congruence and the two-choice
separation identities. The target distributions and expected-work
arguments below remain ordinary proofs.

The points and their determinant are still supplied. This operation
does not acquire them, guarantee the other prime-ideal admission
tests, or lower the complete factoring bound.

## 1. A derivative determined by the two target values

Retain the finite inputs and windows of the two-point construction.
In particular, for an odd prime $\ell>y\ge5$,

$$
 a_i\equiv sb_i\pmod\ell,\qquad
 \ell\nmid b_1b_2G_1G_2NQ,\qquad
 D=a_1b_2-a_2b_1=\sigma\ell\delta,
$$

where $\sigma\in\{1,-1\}$, $\delta>0$ is odd, and
$\ell\nmid\delta$. Write $\Delta=|D|=\ell\delta$ and
$f(X)=F(X,1)$. For the moment suppose the targets are

$$
                         F(P_i)=\Delta z_i.
$$

The inverses of $b_i$ exist modulo $\ell^2$. Put
$x_i=a_i/b_i$ in that ring. Then

$$
 x_1-x_2=\frac{\sigma\ell\delta}{b_1b_2},\qquad
 f(x_i)=\ell\delta z_i b_i^{-d},\qquad x_i\equiv s\pmod\ell.
$$

Integer Taylor expansion, applied modulo $\ell^2$, gives
$f(x_1)-f(x_2)=(x_1-x_2)f'(s)$ there. Dividing the resulting
congruence by $\ell$ and cancelling the unit $\delta$ modulo
$\ell$ proves

$$
 f'(s)\equiv
 \sigma b_1b_2\bigl(z_1b_1^{-d}-z_2b_2^{-d}\bigr)
                                      \pmod\ell.
$$

Both target values also force $f(s)=0\pmod\ell$.
Thus nonsimplicity is precisely the single residue condition

$$
                         z_2\equiv(b_2/b_1)^d z_1\pmod\ell.
$$

The condition depends on the values and supplied points, not on
which coefficient tuple in their fiber is drawn. It can be checked
before drawing that tuple.

## 2. A uniform target family with a constant successful fraction

Let $\mathcal S_i$ be the odd $y$-smooth integers in
$(X_i,2X_i]$, with the acquired exact uniform factored sampler.
Require its usual finite smooth-shell guards. Use

$$
 z_1\in\mathcal S_1,\qquad
 z_2\in\mathcal T_2:=\mathcal S_2\mathbin{\cup}3\mathcal S_2.
$$

The two sets in this union are disjoint, since $2X_2<3X_2$.
Consequently a uniform $u_2\in\mathcal S_2$ and an independent
fair choice of $z_2=u_2$ or $z_2=3u_2$ sample $\mathcal T_2$
exactly uniformly. Each value has one representation. Its complete
factorization is obtained from the supplied list for $u_2$.

For each fixed $z_1,u_2$, both choices of $z_2$ are units modulo
$\ell$ and their difference is $2u_2\ne0$. At most one choice
satisfies the forbidden residue condition. Draw the whole triple
$(z_1,u_2,\text{bit})$ afresh after a failed preliminary test.
The resulting target-pair law is exactly uniform on

$$
 \mathcal T=\{(z_1,z_2)\in\mathcal S_1\times\mathcal T_2:
              z_1b_1^{-d}\ne z_2b_2^{-d}\pmod\ell\},
$$

and its preliminary acceptance probability is at least $1/2$.
Resampling only the bit while holding the other two choices fixed
would generally give a different law, since one or two bits may pass.

For the smooth-cofactor construction retain the known factorization
of the $y$-smooth $\delta$. Put
$C_i=H|G_i|b_i^{d-1}/2048$. The explicit central guards needed here
are

$$
                  2\Delta X_1\le C_1,\qquad
                  6\Delta X_2\le C_2.
$$

For instance one may take
$X_1=\lfloor C_1/(2\Delta)\rfloor$ and
$X_2=\lfloor C_2/(6\Delta)\rfloor$, subject to the same
integer shell guards. The factor-three change in the second scale
preserves the previously proved asymptotic source range. All size
conditions remain actual tests. Every target still has the form
$\Delta$ times an odd $y$-smooth integer.

## 3. The complete conditioned law and work

One complete trial draws the entire target proposal, rejects it if
the preliminary residue test fails, and otherwise executes one trial
of the unchanged padded coefficient algorithm. Any rejection restarts
the whole trial, including both target draws; the input points remain
fixed.

Every accepted original coefficient tuple has a unique target pair
and padded path, with the same unconditioned trial mass. Therefore
the final field law is exactly the original raw coefficient law
conditioned on the selected two-value family and $f'(s)\ne0\pmod\ell$.
Accepted values have their coefficient-fiber weights, as before.

For every preliminary-accepted target pair, the coefficient algorithm
succeeds with probability at least

$$
                         p_2=\frac14\,67584^{-128}.
$$

Hence a complete trial succeeds with probability at least $p_2/2$.
If the two target draws have total expected work $\mu$, the full
expected work is at most

$$
                   \frac{2(\mu+\mathrm{poly}(\text{input}))}{p_2}.
$$

All failed value draws, residue tests and coefficient trials are
charged. This renewal bound needs no independence between trial work
and success. The original conditional law is the conclusion of the
equal-path calculation, not an assumed distribution after selection.

In particular $\ell$ cannot divide the content of an accepted raw
form: that would make $f'(s)=0\pmod\ell$. Its primitive part thus
also has a simple root at $s$. This does not exclude a repeated root
elsewhere modulo $\ell$, make the leading coefficient a unit, or
settle every maximal-order or ideal-admission guard. The separate
derivative test modulo $N$ retains the bound $1/(Kp_2)$ from the
two-point proof, by applying its prefix argument conditional on any
preliminary-accepted target law.

## 4. An arithmetic square-cofactor variant

The same operation applies to another compatible family,

$$
                F(P_i)=\ell\delta^2 z_i^2
                       =\Delta(\delta z_i^2).
$$

This only needs the integer $\delta$, not its factorization or
smoothness. Require $z_i$ to be positive odd units modulo $\ell$.
The targets are odd multiples of $\Delta$, so the complete integral
compatibility and coefficient algorithm still apply. Their incoming
valuation at $\ell$ is exactly one.

The Taylor identity now reads

$$
 f'(s)\equiv\sigma\delta b_1b_2
           \bigl(z_1^2b_1^{-d}-z_2^2b_2^{-d}\bigr)
                                               \pmod\ell.
$$

Use any acquired uniform root-integer sets
$\mathcal S_i\subset(X_i,2X_i]$ of positive odd units modulo
$\ell$, and again take $z_2$ from the disjoint union
$\mathcal S_2\cup3\mathcal S_2$. For fixed $z_1,u_2$, the two
candidate squares differ by $8u_2^2\ne0\pmod\ell$.
Thus the same preliminary acceptance bound holds. Positivity makes
the map from the chosen root integers to target values injective,
so the same exact-law proof applies.

Here one can use all odd units in an interval. Their exact counts
and prefix counts are acquired by elementary floor formulas, and
uniform rank selection samples them in polynomial expected bit work.
Require the sets to be nonempty and impose

$$
          4\ell\delta^2X_1^2\le C_1,\qquad
          36\ell\delta^2X_2^2\le C_2.
$$

These are finite integer tests; suitable upper endpoints can be found
by integer square roots. The output includes the literal square
cofactors $(\delta z_i)^2$. It is not asserted to include their
prime factorizations. A square value or square norm is not by itself
a square element or a supplied ideal-square certificate.

The subsequent [ideal construction](planted-square-cofactor-ideals.md)
adds explicit primitive and leading-coefficient gates and acquires
a square-ideal certificate outside the finite bad support. It does
not infer a global square from that certificate.

Both variants use only public points, public targets and fresh public
coins. Selection therefore preserves the original conditional
private-root fibers. Neither operation acquires point pairs, useful
relation rank or a new complete source success rate.
