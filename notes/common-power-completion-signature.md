# Common-power completions: signature and actual readout

Dropping monicity of the adaptive anchor is a legitimate change: the
completed polynomial can remain monic. The literal common-power
choice has exact unit resultants and admits a complete elementary
test for the no-real-root sufficient condition. Failure of that test
does not exclude an eligible field component. A four-atom square
example below makes this distinction explicit.

The source gate remains a substantive condition. Its honest private
roots already give an explicit factor-producing comparison; this
note does not acquire that source or improve the complete factoring
bound.

## 1. The nonmonic anchor and its actual relation

Let $s\ge1$, let $C_1,\ldots,C_s$ be distinct positive integers,
and let $0\le e<s$. Put

$$
 k_i(Y)=Y^2+C_iY-1,\qquad H(Y)=\prod_i k_i(Y),
 \qquad A(Y)=-Y^{2e},\qquad F_e(Y)=H(Y)+Y^{2e}.
$$

The anchor is not monic, but $F_e$ is monic of degree $2s$. In
$\mathbb Z[Y]/(k_i)$, the element $Y$ has norm $-1$ and the
integral inverse $Y+C_i$. Consequently

$$
                  \mathrm{Res}(A,k_i)=1,
                  \qquad \mathrm{Res}(F_e,k_i)=1.
$$

Every irreducible monic factor of $F_e$ therefore retains the $k_i$
as global units, by the integer resultant argument in
[factor-or-field extraction](factor-or-field-extraction.md).
When $e>0$, $F_e(0)=(-1)^s$, so the class of $Y$ is also a
global unit in every component. The exact relation there is

$$
                             \prod_i k_i(Y)=-Y^{2e}.
$$

For $e=0$ this relation does not need $Y$ to be a unit. Thus
nonmonicity alone is not a reason to reject this changed family.

## 2. Exact classification of the no-real-root cases

Under the stated positive, distinct-integer and $0\le e<s$
hypotheses, $F_e$ has no real roots if and only if

$$
                      s=2,\qquad e=1,\qquad |C_1-C_2|=1.
$$

First suppose $s$ is odd. Regardless of $e$,

$$
                  F_e(1)=1+\prod_i C_i,
                  \qquad F_e(-1)=1-\prod_i C_i.
$$

The latter is nonpositive. A positive-leading even-degree polynomial
with such a value has a real root, including when that value is zero.

For even $s$, let

$$
                  t=Y-Y^{-1},\qquad Q(t)=\prod_i(t+C_i).
$$

For $Y\ne0$, $H(Y)=Y^sQ(t)$. The points $Y>0$ and $-1/Y$
have the same $t$. If $F_e$ were positive everywhere, evaluation at
both points would give

$$
 Q(t)>-\min\{Y^{2e-s},Y^{s-2e}\}\ge-1.
$$

As $Y$ ranges over the positive reals, $t$ ranges over every real
number. Hence $Q(t)>-1$ would hold on all of $\mathbb R$.

For even $s\ge4$ this is impossible. Order the distinct integer
roots of $Q$ as $a_1<\cdots<a_s$ and set
$x=(3-\sqrt5)/2\in(0,1)$. At $t=a_1+x$, the first factor is
$x$ and the next three negative factors have absolute values at
least $1-x,2-x,3-x$. The remaining even number of negative
factors each have absolute value greater than one. Thus

$$
 Q(a_1+x)\le x(x-1)(x-2)(x-3)=-1.
$$

The last identity follows from $x(x-3)=-1$ and
$(x-1)(x-2)=1$. This proves the exclusion for all even $s\ge4$.
The paired-point argument itself does not require $e<s$; the degree
restriction is retained here to match the chosen completion family.

It remains to consider $s=2$. For $e=1$,

$$
                  F_1(Y)/Y^2=(t+C_1)(t+C_2)+1.
$$

The quadratic on the right has minimum
$1-(C_1-C_2)^2/4$. Distinct integer lifts make this strictly
positive exactly when their gap is one. Every real $t$ is attained
by a positive $Y$, so a nonpositive minimum otherwise gives a real
root of $F_1$. In the gap-one case the displayed expression is
positive for every nonzero real $Y$, and $F_1(0)=1$ completes the
proof of positivity.

For the remaining $s=2,e=0$ case, write $C_{max}>C_{min}\ge1$.
At $Y=-C_{max}$, the factor with index $C_{max}$ is $-1$,
whereas the other factor is
$C_{max}(C_{max}-C_{min})-1\ge1$. Hence $F_0(Y)\le0$.
The case $s=1$ was already covered by the odd argument.

This is a classification of the no-real-root criterion for the
literal anchor $-Y^{2e}$. It does not apply to the different anchor
$-\mathrm{rem}_H(Y^{2e})$ obtained by reducing a larger power,
nor to unequal exponent tuples.

## 3. A real square completion with eligible components

The no-real-root criterion is sufficient for the earlier rank
argument, not necessary. Take

$$
             s=4,\quad e=2,\quad
             (C_1,C_2,C_3,C_4)=(c,c+1,c+2,c+3),\quad c\ge1.
$$

With $t=Y-Y^{-1}$, an exact identity is

$$
 \prod_{j=0}^3(t+c+j)+1
   =\bigl(t^2+(2c+3)t+c^2+3c+1\bigr)^2.
$$

Therefore $F_2=K^2$, where

$$
 K(Y)=Y^4+(2c+3)Y^3+(c^2+3c-1)Y^2-(2c+3)Y+1.
$$

The quadratic in $t$ has two distinct real roots, since its
discriminant is five. Each real $t$ gives two distinct real roots
of $Y^2-tY-1=0$, and the pairs for distinct $t$ are disjoint.
Thus $K$ has four distinct real roots.

Every irreducible component has degree $d_j\le4$ and is totally
real, so its unit rank is $d_j-1\le3$. All four atom units survive
in that component. This is an actual rank surplus even though $F_2$
has real roots and repeated factors. Polynomial rational factorization
and component gcds are the paid extraction procedure; irreducibility
of $K$ is not assumed.

For the modular evaluation $Y\mapsto1$,

$$
                        K(1)=c^2+3c+1.
$$

For the fixed squarefree semiprime $N=pq$, $F_2(1)=0\pmod N$
is equivalent to $K(1)=0\pmod N$. The actual source must therefore
acquire this congruence together with the four square images
$c,c+1,c+2,c+3$ and their required private fibers. This acquisition
is not supplied by the polynomial identity.

## 4. The source gate and private directions

For every literal common-power completion in Section 1, the public
evaluation point is $Y=1$, corresponding to $T=0$ in the adaptive
source. Its modular gate is exactly

$$
                       \prod_i C_i=-1\pmod N.
$$

Suppose an admitted source gives square images $R_i=C_i\pmod N$
and saved roots $x_i$, with all $4^s$ choices uniform conditional
on the full public data and the previous history. Then

$$
                        Z=\prod_i x_i,
                        \qquad Z^2=-1\pmod N
$$

is uniform on the four roots of $-1$. This follows by varying one
saved root while fixing the others. The known algebraic relation
already has odd exponent one on every private seed. No generic
free-rank argument or new private root for the public value $Y=1$
is needed for this particular readout.

Store the first such $Z$ and compare each fresh one with it by gcd.
Every repeat has conditional proper-factor probability $1/2$,
even after earlier failures. Thus at most three admitted source calls
are needed in expectation. This is the one-key specialization of
[torsion-image pooling](torsion-image-pooling.md). It applies only
when $-1$ is a square modulo both primes and the stated source is
actually acquired. The arithmetic field need not be constructed to
perform this modular comparison.

For independent uniform target images chosen before this gate, its
probability is $1/|\mathrm{QR}_N|$ when $-1\in\mathrm{QR}_N$,
and zero otherwise. Filling in the last private root from a fixed
known root of $-1$ instead fixes the private product; it does not
produce the required four choices for that product. Thus the known
relation does not make the source gate free.

The two small algebraic exceptions reveal simpler comparisons still.
For $s=2$, the consecutive case has gate
$c^2+c+1=0\pmod N$, whence $c^3=1$ and
$(c^2)^2=c$. The public value $c^2$ is a square root of the first
image. An honest fresh private root of $c$ can therefore be compared
with it for a proper factor with probability $1/2$.

For the four-atom square completion, the gate gives

$$
                            (c+1)(c+2)=1\pmod N.
$$

The product of the two corresponding private roots is uniform on
the four roots of one, and its gcd comparison with the public root
one has the same success probability. Setting one of these private
roots to the inverse of the other would fix their product to one,
removing exactly that private direction. Neither exception supplies
an algorithm for acquiring the honest conditional source.

In a different construction, merely adding a unit with public image
one and a known root does not count as adding an independent private
seed. A surplus in the total number of algebraic rows alone need
not give a relation with an odd coefficient on a genuine seed.
The common-power relation above succeeds at this check because its
seed coefficients are explicitly one.

The separate [known-unit theorem](kernel-unit-rank-readout.md)
does give a valid benefit from a short non-torsion unit with public
image one. It divides only the genuine seed coordinates of a
relation and bounds the remaining public order by the unit's degree
and house. That argument supplies no new private coordinate and
does not bypass the common-power source gate above.

The exact compatible-tuple and common-shift operations in
[the exponent source](adaptive-exponent-compatibility.md) remain
available for unequal patterns. This note neither discards their
eligible components nor asserts a useful admission rate for them.
All statements here are ordinary proofs; no experiments or additional
Lean module are used.
