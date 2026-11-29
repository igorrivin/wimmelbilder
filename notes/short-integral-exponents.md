# Short integral exponents without expanding the period

The full integral exponent lattice can be acquired using a large period
and then used to select a short signed exponent vector. The polynomial
interpolant only needs the selected vector's numerical size. It need
not expand a representative near the end of the period box.

This changes the cost parameter of the acquired construction. It does
not prove that its lattice always has a sufficiently short useful
vector, or that the resulting completion has an eligible component.
The algorithms and bounds below are ordinary proofs.

## 1. The actual signed lattice

Use the quadratic orders

$$
 O_i=\mathbb Z[y_i]/(y_i^2+C_i y_i-1),\qquad C_i>0,
$$

with distinct $C_i$. Include any prescribed linear helper components
with fixed value one, as in the
[integral exponent kernel](integral-exponent-period-kernel.md).
That algorithm, or its [smooth-period extension](smooth-integral-exponent-periods.md),
acquires a full-rank integer basis for

$$
 \Lambda=\{e\in\mathbb Z^s:
       (y_i^{2e_i})_i\text{ and the helper values one have an integral
       simultaneous interpolant}\}.
$$

The period proves full rank and bounds the basis's bit size. It does
not restrict the mathematical lattice to nonnegative exponents.
Indeed,

$$
                         y_i^{-1}=y_i+C_i
$$

is already integral, of norm $-1$. Thus every signed even power is
integral and has norm one. Given $e\in\Lambda$, put

$$
                             E=\max_i|e_i|.
$$

Binary powering of $y_i$ or $y_i+C_i$ computes the remainders with
$O(1+E(L+1))$ coefficient bits for $L$-bit $C_i$.
Solving the acquired remainder matrix gives the integral interpolant
with additional polynomial overhead in the number and bit size of
the components. Its work is polynomial in those parameters and
the numerical $E$. The [monic completion](integral-period-monic-completion.md)
then applies unchanged: its proof uses integral remainders of norm
one, not the sign of $e_i$.

In particular, a chosen negative exponent changes neither the seed
unit's public image $k_i(1)=C_i$ nor its saved square root.
All choices here use the public lattice, so the stipulated conditional
private-root fibers are retained.

## 2. An acquired nonzero short tuple

Write

$$
                         I=[\mathbb Z^s:\Lambda].
$$

It is an acquired positive integer, the absolute determinant of a
basis matrix. Applying lattice basis reduction with parameter $3/4$
gives a nonzero vector $e\in\Lambda$ with

$$
                \|e\|_\infty\le\|e\|_2
                     \le2^{(s-1)/4}I^{1/s}.
$$

The deterministic reduction has polynomial bit cost in the supplied
basis. These are the determinant guarantee and algorithm of
[Lenstra--Lenstra--Lovász, Proposition 1.6, equation (1.9), and
Proposition 1.26](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf).
No shortest-vector oracle is used.

The vector may be common across all coordinates. Nonzero and noncommon
are different requirements; the next operation enforces the latter
when $s\ge2$.

## 3. Removing the common direction, including pinned helpers

Let $\mathbf1=(1,\ldots,1)$ and acquire the positive integer $\tau$
defined by

$$
                \Lambda\cap\mathbb Z\mathbf1
                         =\tau\mathbb Z\mathbf1.
$$

An integer kernel computes this intersection. It has rank one because
some coordinate period $M$ gives $M\mathbf1\in\Lambda$.
Define

$$
 \pi(e)=(e_2-e_1,\ldots,e_s-e_1),\qquad
 \Gamma=\pi(\Lambda)\subset\mathbb Z^{s-1}.
$$

Projecting the acquired basis and taking column Hermite form acquires
a basis of $\Gamma$, together with integer preimages of its columns.
It has full rank. There is an exact sequence

$$
 0\longrightarrow\mathbb Z/\tau\mathbb Z
 \longrightarrow\mathbb Z^s/\Lambda
 \longrightarrow\mathbb Z^{s-1}/\Gamma
 \longrightarrow0.
$$

For the middle map use $\pi$. If an integer vector projects into
$\Gamma$, subtract a lift in $\Lambda$; what remains is a common
vector. The common vector's class is zero exactly at multiples of
$\tau$. This proves exactness, and hence

$$
                      [\mathbb Z^{s-1}:\Gamma]=I/\tau.
$$

Lattice reduction in dimension $s-1$ acquires a nonzero $v\in\Gamma$
with

$$
                  \|v\|_2\le
                   2^{(s-2)/4}(I/\tau)^{1/(s-1)}.
$$

Carry the integer basis transformations, or solve the corresponding
integer system, to obtain a lift $e\in\Lambda$ with $\pi(e)=v$.
Subtract a nearest multiple of $\tau\mathbf1$ so that
$|e_1|\le\tau/2$. Every other coordinate is $e_1+v_{i-1}$.
The resulting tuple is noncommon and satisfies

$$
             \boxed{
             \max_i|e_i|\le
               \tau/2+2^{(s-2)/4}(I/\tau)^{1/(s-1)}.\ }
$$

All acquisition before expansion is polynomial in the lattice basis's
bit size. Even if an initial lift has large coordinates, their binary
length is polynomial and the final centered lift has the displayed
numerical bound.

This is a noncommon integer tuple. It need not represent a noncommon
class in the old period box. The algorithm uses its actual signed
remainders, so reduction of the exponents modulo that period is
unnecessary and could discard the short representative.

## 4. The diagonal case has no offset charge

Without helpers the common vector $\mathbf1$ belongs to $\Lambda$,
since the tuple is the remainder of $Y^2$. Thus $\tau=1$.
For each $v\in\Gamma$ its normalized lift $(0,v)$ already belongs to
$\Lambda$: subtract the first coordinate of any lift times
$\mathbf1$. The noncommon vector obtained above therefore obeys
the sharper bound

$$
                 E\le2^{(s-2)/4}I^{1/(s-1)}.
$$

If nonnegative exponents are desired, subtract the minimum coordinate
from all coordinates. The new tuple is still noncommon and integral,
has minimum zero, and has maximum at most twice the displayed bound.
No such arbitrary common shift is asserted for general pinned helpers.

The same split holds with the single helper at zero. The polynomials
$H=\prod_i k_i$ and $Y$ are comaximal in $\mathbb Z[Y]$ because
$H(0)=(-1)^s$. Hence the additional value $P_e(0)=1$ imposes no
new condition on the quadratic exponent tuple.

For more helpers, $\tau$ is computed rather than assumed to be one.
Its contribution in the general bound is explicit. In particular,
the first-vector determinant estimate alone does not bound a
noncommon vector after arbitrary helper constraints are appended.

## 5. An unbounded family separates period size from expansion size

The distinction occurs in the actual quadratic family, not just in
an arbitrary integer lattice. Take an integer $a\ge2$ and put

$$
             d=2^a+1,\qquad (C_1,C_2,C_3)=(d,d+1,2d).
$$

The three supported-coordinate divisibility moduli from the full
period test are

$$
                        |D_1|=d,\qquad |D_2|=2^a,\qquad
                        |D_3|=d\,2^a.
$$

The first coordinate already has period one, since
$y_1^2-1=-d y_1\in dO_1$. The other two coordinate classes each
have exact order $2^{a-1}$. Here is a direct proof of that order.

In either ring modulo $2^a$, the coefficient $C$ is congruent to
$2$ modulo $4$. Put $u=y^2=1-Cy$. Its difference from one has
coefficient content of exact 2-adic valuation one. Furthermore,

$$
              u^2-1=C^2-(2C+C^3)y=4w,
              \qquad w\equiv1+y\pmod2.
$$

The ring is free on $1,y$, so $1+y$ is nonzero modulo two,
including when that residue ring is nonreduced. Once $k\ge2$,
squaring $1+2^kw$ gives

$$
       (1+2^kw)^2-1
             =2^{k+1}(w+2^{k-1}w^2).
$$

The new coefficient after division by $2^{k+1}$ has the same
nonzero residue modulo two. Induction gives exact valuation $r+1$
for $u^{2^r}-1$ for every $r\ge1$. Thus the order modulo $2^a$
is exactly $2^{a-1}$. For the third coordinate, reduction modulo
the odd factor $d$ has $C_3=0$ and $y_3^2=1$. Integer CRT then
gives the same order modulo $d\,2^a$.

Consequently the least full coordinate period is

$$
                              M=2^{a-1}.
$$

Nevertheless the noncommon tuple $e=(1,0,0)$ is integral and has
$E=1$. Its literal positive interpolant is

$$
                 P=1-k_2(Y)k_3(Y)(Y+d).
$$

Indeed $k_2(y_1)k_3(y_1)=d y_1^2$ and
$y_1(y_1+d)=1$, so its first remainder is
$1-dy_1=y_1^2$; the other two are one. It has degree five.
For the single helper at zero, use $P-dH$, where
$H=k_1k_2k_3$: since $P(0)=1-d$ and $H(0)=-1$, its value
at zero is one, while its quadratic remainders are unchanged.
Its degree is six, below $\deg(YH)=7$.

All these polynomial coefficients have $O(a)$ bits. Thus the
least period is exponentially large in the input-bit parameter
while the selected exponent and expanded interpolation remain small.
This is a parametric proof, not a numerical experiment.
It asserts no source of private square roots for these constants
modulo an arbitrary semiprime and no favorable field signature.

## 6. The revised expansion and expected-work target

The algorithm can impose a numerical cap $E_*\ge1$ before expanding:
acquire and reduce the lattice, inspect the resulting signed tuple,
and expand only if $\max|e_i|\le E_*$. An over-cap reduced vector
does not certify that no short vector exists; this is one specified
public source, not a complete bounded-box sampler.

The determinant bounds give sufficient conditions under which this
source always returns a bounded nonzero or noncommon tuple. For
example, the diagonal case has polynomial $E$ if
$s=O(\log n)$ and $\log I=O(s\log n)$. Neither condition is proved
for arbitrary semiprime-derived inputs. The exponential dependence on
lattice dimension in the reduction guarantee remains charged.

Suppose initial proposal generation and compact acquisition, including
seed data, lifts, helpers, prime selection, smooth-period selection
and failures of those operations, have uniformly polynomial
history-conditional expected cost in $n$ per proposal.
This allows a polynomial small-prime cutoff and a polynomial-bit
period whose numerical value is large. Suppose the input component
counts and coefficient-bit bounds are polynomial in $n$. A complete
proposal that expands only tuples with $E\le E_*$ then has polynomial
expected work in $n,E_*$, including all subsequent polynomial tests
and their rejections. Its model degree and logarithmic house
bounds are polynomial in the same parameters.

With a uniform conditional admission probability $\rho>0$ and helper
rank cap $h$, the several-helper readout gives

$$
                    \mathbb E W_N
                       \le \rho^{-1}(nE_*)^{O(h+1)}.
$$

The conditional probability includes the availability of the smooth
period family, the selected short tuple, and the actual component
rank/signature tests. If another operation selects a
signature-conditioned completion, nonemptiness and all remaining
component tests are still included. Complete proposal costs are
conditioned on the reached history; independence between cost and
success is not required.

Thus the next source need not prove a polynomial numerical period.
It can instead acquire the full lattice compactly and prove a useful
short-exponent and component-admission law. This is a strictly more
flexible sufficient route. It does not yet bound those source rates
or improve the recorded complete factoring exponent.
