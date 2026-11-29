# Cross-completion identities and prime-indexed helper costs

This working note separates two explicit arithmetic constructions from
the missing acquisition of new seed-relation directions. The completion
pencil has an exact cross-resultant, and literal prime-indexed unit
shifts satisfy an integer coefficient divisibility condition. Neither
identity supplies a useful model rate or a second independent relation.

The [saturated seed-relation procedure](saturated-seed-relation-basis.md)
can use relations acquired from different public models on the same
batch. Its input remains the actual union of their seed-exponent rows.
Counting models, shifts, or primes does not itself increase that union's
rational rank.

## 1. The exact cross-completion resultant

Fix one acquired label in the
[dense block family](growing-block-critical-path.md). Write

$$
 k_i(Y)=Y^2+C_iY-1,\qquad H(Y)=\prod_{i=1}^s k_i(Y),
 \qquad J(Y)=YH(Y),
$$

where $s$ is even. Its integral interpolant has $P(0)=1$ and
$\deg P\le2s$. The monic constant-one completions are

$$
 F_t(Y)=(Y+t)J(Y)+P(Y),\qquad D=\deg F_t=2s+2.
$$

In each quadratic order, the acquired remainder of $F_t$ is
$y_i^{2e_i}$, including signed exponents interpreted using the
integral inverse of $y_i$. Since the norm of $y_i$ is $-1$,

$$
                  \mathrm{Res}(F_t,k_i)=1.
$$

Also $\mathrm{Res}(F_t,Y)=F_t(0)=1$, because $D$ is even.
Resultant multiplicativity therefore gives

$$
                         \mathrm{Res}(F_t,J)=1.
$$

For any integers $t,u$ the literal difference and resultant are

$$
 F_u-F_t=(u-t)J,\qquad
                  \mathrm{Res}(F_t,F_u)=(u-t)^D.
$$

The second identity follows by taking the multiplication norm in
$\mathbb Q[Y]/F_t$: the class of $F_u$ is $(u-t)J$, and the
norm of $J$ is one. This proof also permits repeated factors of
$F_t$. In particular, distinct parameters have no common rational
polynomial factor.

In any irreducible component with coordinate $\alpha$, one has

$$
             F_u(\alpha)=(u-t)\alpha\prod_i k_i(\alpha).
$$

Every factor on the right except $u-t$ is an actual global unit.
Thus $F_u(\alpha)$ is a global unit exactly when $|u-t|=1$.
For those two differences it is already a signed monomial in the
supplied seed units and coordinate unit; adjoining it introduces
no new multiplicative relation after substitution.

For two completions satisfying the same public root condition
$F_t(1)\equiv F_u(1)\equiv0\pmod N$, the source has
$J(1)=\prod_i C_i$ invertible modulo $N$. Hence
$u\equiv t\pmod N$. A distinct such pair has $|u-t|\ge N$,
so these evaluated cross-completions are not global units.
The known divisibility $N^D\mid\mathrm{Res}(F_t,F_u)$ alone
does not provide a proper factor or an additional seed relation.
Other relations from the two fields are not excluded by this
calculation.

## 2. Literal prime-indexed helpers consume coefficient height

Let $F\in\mathbb Z[Y]$ be any monic polynomial of positive degree
$D$, with $F(0)=1$. Fix distinct positive primes
$\ell_1,\ldots,\ell_h$, and suppose

$$
                         F(-N\ell_j)=1\qquad(1\le j\le h).
$$

These are actual full-polynomial unit certificates. At a selected
algebraic root $\alpha$, each $\alpha+N\ell_j$ is a global unit:
division of $F(Y)-F(-N\ell_j)$ by $Y+N\ell_j$ gives an integral
polynomial inverse up to sign. When $\alpha$ specializes to one,
the helper also specializes to one.

The distinct monic linear factors divide over $\mathbb Z[Y]$, so
there is a monic $Q\in\mathbb Z[Y]$ with

$$
                 F(Y)-1=Y\prod_{j=1}^h(Y+N\ell_j)Q(Y).
$$

Consequently

$$
                        N^h\prod_{j=1}^h\ell_j\mid F'(0).
$$

For the completion normalization in Section 1, one always has

$$
                         F_t'(0)=t+P'(0).
$$

For the natural interior complementary labels, the
[literal coefficient calculation](paired-helper-integer-range.md)
gives $P'(0)=-\sum_i C_i$, and hence $F_t'(0)=t-\sum_i C_i$.
The general divisibility statement does not require that additional
label restriction.

If $F'(0)=0$, the displayed divisibility by itself gives no height
bound. One can instead use the first nonzero coefficient. Let
$v\ge1$ be the multiplicity of zero in $F-1$. There is then a
monic integral $Q_v$ with $Q_v(0)\ne0$ such that

$$
              F(Y)-1=Y^v\prod_{j=1}^h(Y+N\ell_j)Q_v(Y).
$$

Thus $h\le D-v$ and, with $a_v=[Y^v](F-1)\ne0$,

$$
        a_v=N^h\left(\prod_j\ell_j\right)Q_v(0),\qquad
        h\log_2N+\sum_j\log_2\ell_j\le\log_2|a_v|.
$$

This handles the zero-derivative case without assuming it away.
If the nonconstant coefficients of $F$ have absolute value at
most $2^B$, the right side is at most $B$.
After sorting the distinct primes, $\ell_j\ge j+1$, so their
additional bit cost is at least $\log_2((h+1)!)$. This elementary
bound uses no prime number theorem.

## 3. What a prime-indexed search does and does not acquire

For an explicit $F$, all such prime-indexed shifts are already
acquired by factoring the integer polynomial $(F-1)/Y$ over
$\mathbb Q$, retaining its integer roots, and testing whether
their negatives divided by $N$ are positive primes. Rational
polynomial factorization, the finite integer-root list and
deterministic primality testing have polynomial bit cost in the
expanded input. No factorization of the large integer $F'(0)$
is required.

The helper list need not be multiplicatively independent.
Exact relations of the supplied elements remain an acquired
algebraic test. Likewise, varying a prime label among completion
parameters does not show that the resulting projected relation
rows are new. Repeated or scalar-multiple rows can persist across
arbitrarily many publicly named candidates.

Prime-count estimates can quantify the number of labels available
under a bit budget. To improve the factoring bound one still needs
an arithmetic statement that these labels acquire enough actual
seed-relation rank, or a useful model with positive conditional
probability. No such novelty or admission estimate is inferred
here. All identities and costs in this working note are ordinary;
no additional Lean claim or numerical experiment is asserted.

## 4. A prime-indexed specialization of the existing helper interpolation

Simultaneous helper interpolation and its added-degree charge are
already acquired in
[the several-helper construction](several-kernel-unit-readout.md#6-a-literal-helper-block-for-the-current-interpolation-source),
[the integral period kernel](integral-exponent-period-kernel.md),
and [the monic completion](integral-period-monic-completion.md).
The [short-exponent construction](short-integral-exponents.md)
also permits those linear helper components. The following is an
explicit specialization, not a new integral-feasibility theorem.

Retain $H,P$ from Section 1, with distinct $C_i\ge2$, and prescribe
distinct positive primes $\ell_1,\ldots,\ell_h$. Put

$$
 a_j=N\ell_j,\qquad
                    B(Y)=Y\prod_{j=1}^h(Y+a_j).
$$

We seek an integral completion retaining the quadratic remainders
of $P$, with value one at zero and every $-a_j$. Write it as
$P+HT$. The quadratic polynomials have no integer roots, so
$H(-a_j)\ne0$. The individual necessary conditions are

$$
        b_j=\frac{1-P(-a_j)}{H(-a_j)}\in\mathbb Z.
$$

They must hold simultaneously. Include the value $b_0=0$ at
the node zero, since $P(0)=1$. Solve the explicit rational
Vandermonde system for the unique polynomial $T_0$ of degree
at most $h$ satisfying

$$
                       T_0(0)=0,\qquad T_0(-a_j)=b_j.
$$

There is an integral $T$ of any degree with the required values
if and only if every coefficient of $T_0$ is integral. Indeed,
reduction modulo the monic polynomial $B$ preserves integer
coefficients and all those evaluations. On success every integral
solution is $T=T_0+BQ$, with $Q\in\mathbb Z[Y]$.
This is a complete test, not merely a collection of pairwise
divisibility conditions. Rational linear algebra and the coefficient
tests have polynomial bit cost in the expanded $H,P$, node list
and $N$.

Put $S=P+HT_0$, so $\deg S\le2s+h$, and choose

$$
 F_t=S+HB(Y+t),\qquad
             t\equiv-1-S(1)\bigl(H(1)B(1)\bigr)^{-1}\pmod N.
$$

Since $B(1)\equiv1$ and $H(1)=\prod_iC_i$ is a unit modulo $N$,
the least nonnegative $t$ is acquired by the extended Euclidean
algorithm. The resulting polynomial is monic of degree
$D=2s+h+2$, has constant one and modular root one, preserves all
quadratic unit remainders, and has $F_t(-a_j)=1$. This is precisely
the earlier monic-completion operation with $h+1$ linear helpers.
Increasing the final degree does not remove a failed integral
interpolation condition for the fixed $P$ and nodes.

There is a particularly explicit unconditional interpolation case:
take the zero exponent tuple, hence $P=1$. Then $T_0=0$ and

$$
 F_t(Y)=1+Y\prod_{j=1}^h(Y+N\ell_j)\,H(Y)(Y+t),
 \qquad t\equiv-1-H(1)^{-1}\pmod N.
$$

This family needs no period search and no block-unit compiler.
It uses any already acquired positive lifts of the original unit
square images. All seed resultants are one, and every listed
linear helper has signed unit norm. Choices of the primes,
coefficients and completion use only public data, preserving the
original complete conditional private-root fibers.

If the $C_i$ have $L$ bits and the primes have $L_\ell$ bits,
this explicit family's coefficient lengths are

$$
                O\bigl(n+s(L+1)+h(n+L_\ell+1)\bigr).
$$

Its multiplication and modular-root acquisition have polynomial
work in the full input. Supplied prime labels are checked by
primality testing; generating them by a sieve through a bound
$P_{\max}$ separately charges numerical $P_{\max}$. For a
nonzero signed exponent tuple, expansion still charges its actual
numerical exponent cap, as in the short-exponent note.

In a selected field component the $h+1$ supplied helper candidates
are $\alpha,\alpha+N\ell_1,\ldots,\alpha+N\ell_h$. Their actual
free rank $h_0$ must be measured. If $F_t$ is irreducible of the
full degree and has $r_{\mathbb R}$ real roots, the field-rank
certificates for one or two seed-relation directions are,
respectively,

$$
 h+2+r_{\mathbb R}\le2h_0,\qquad
                         h+4+r_{\mathbb R}\le2h_0.
$$

If all candidates are independent, these reduce to
$r_{\mathbb R}\le h$ and $r_{\mathbb R}\le h-2$.
For a smaller component, use its actual degree, real-root count
and helper rank instead. Directly acquired supplied-group rank
can also succeed without these sufficient ambient inequalities.

No independence or favorable signature is supplied by the explicit
family. Its extra unit $\alpha+t$ has public image
$-H(1)^{-1}$, and the displayed product identity merely expresses
it in terms of the seed units and the listed helpers. It is not
an additional independent image-one helper: when that image is
one, the chosen least residue is $t=0$ and it repeats $\alpha$.
Finally this polynomial differs
from the earlier [common-power family](common-power-completion-signature.md)
$H+Y^{2e}$: the acquired modular root is paid for by the extra
completion degree. The old signature classification does not
classify this enlarged family. Its actual seed-relation rank and
useful admission probability remain open inputs.

For the constant specialization at $h=3s/2$, the
[complete classification](boundary-helper-factor-geometry.md) now
proves irreducibility for every integer parameter; the reducible
event is empty. The supplied-group rank in an irreducible model
is a separate question. The
[component target count](component-unit-seed-count.md) now excludes
the proposed nonconstant-interpolant continuation too, for even $s$,
$h\ge s+1$ and degree at most $2s+h+2$. The
[normalized construction](normalized-helper-ratio-source.md)
acquires a different integral unit family; its actual projected
seed rank must still be assessed.
