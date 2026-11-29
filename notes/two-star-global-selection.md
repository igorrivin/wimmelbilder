# A polynomial global selector for one canonical quadratic window

The [complete local classification](quadratic-unit-neighbor-search.md)
also gives a polynomial algorithm for the joint interpolation problem
in one shared endpoint window. This removes the exponential search
over one local choice per seed. Its input restrictions and acceptance
rate are separate: the ordinary independent-base source still has
field-admission probability at most a polynomial divided by $N$.

## 1. The exact predicate

Let $N=pq$ with distinct primes $p,q\ge5$. Supply integers $v,w$
with $3\le|v-w|<N$ and $\gcd(vw,N)=1$, and one integer interval
$I$ containing at most $N$ integers and containing both $v,w$.
Fix the ordered base

$$
 h_0(T)=(T+v)(T+w)+1,\qquad F\bmod h_0=T+v,
 \qquad R_0=h_0(0)\pmod N.
$$

Supply $s-1$ further target residues $R_1,\ldots,R_{s-1}$, all
distinct and different from $R_0$. The selector must find, or certify
the absence of, ordered endpoints $v_i,w_i\in I$ and a polynomial
$F\in\mathbb Z[T]$ satisfying all of

$$
\begin{aligned}
 h_i(T)&=(T+v_i)(T+w_i)+1,& h_i(0)&\equiv R_i\pmod N,\\
 F&\equiv T+v_i\pmod{h_i},&F(0)&\equiv0\pmod N,\\
 \deg F&=2s-1,& F&\text{ monic and irreducible},
\end{aligned}
$$

with exactly one real root. The base row is included in these degree
and remainder requirements. Irreducibility is over $\mathbb Q$.
The same interval $I$ is used for both endpoints of every row.
Allowing unrelated endpoint windows would invalidate a uniqueness
step below and is not covered by this algorithm.

The running time is polynomial in the full supplied bit length,
including $s$ and the interval endpoints. The constants in the
algorithm below are large; this is a complexity theorem, not a
practical implementation claim.

## 2. Two stars and at most twenty exceptional indices

Acquire each complete local candidate list by the targeted neighbor
algorithm. Each list has at most sixteen ordered candidates. Apart
from at most ten fixed exceptional quadratics determined by the base,
every candidate has unordered endpoints of one of the forms

$$
                             \{v,t\},\qquad\{w,t\}.
$$

Call these the two stars. The divisor families in the classification
also belong to these stars; their divisors do not create a third type.

For a fixed target and center $v$, the other endpoint satisfies
$vt+1\equiv R_i\pmod N$. Since $v$ is a unit and $I$ contains
at most $N$ integers, at most one such $t\in I$ exists. Thus each
index has at most one unordered quadratic in each star, although its
two orientations may both occur. The same applies to center $w$.
The base quadratic is the only member of both stars. No new index
can choose it because its target differs from $R_0$.

Mark an index special if its list contains either a fixed exceptional
quadratic or a star quadratic with endpoint gap at most two in
absolute value. There are at most ten fixed exceptions and at most
five such small-gap quadratics per star. Every fixed quadratic has
one modular image, and the target images are distinct. Therefore

$$
                    \#\{\text{special indices}\}\le20.
$$

Every other index is regular. Its choices belong uniquely to one of
the two stars and have gap at least three. A regular unordered
quadratic is irreducible over $\mathbb Q$ and has two real roots.

## 3. A mixed compatible selection has at most forty-two regular rows

Fix a regular quadratic with unordered endpoints $\{v,t\}$ in the
first star. Here $t\ne w$, since the base is excluded. Consider a
compatible regular quadratic $\{w,u\}$ in the second star, allowing
either orientation of each polynomial.

For either fixed orientation of $\{v,t\}$, its complete neighbor
classification says that a compatible quadratic either shares one
of its endpoints or is among at most ten fixed exceptions. Sharing
an endpoint with $\{w,u\}$ can only mean $u=t$: $w=v$ and
$w=t$ are excluded, and $u=v$ would give the excluded base.
Allowing both orientations of the fixed quadratic therefore gives
at most

$$
                              D=1+2\cdot10=21
$$

possible unordered neighbors in the opposite star. Distinct target
images ensure that each of these quadratics belongs to at most one
index. The same argument applies with the stars exchanged.

Now take any pairwise compatible selected family containing a regular
row in each star. Fix one selected row in the first star: all selected
rows in the second star lie among its at most $D$ neighbors. A fixed
selected row in the second star similarly bounds the first. Hence
the selected family has at most $2D=42$ regular rows.

Consequently, if more than forty-two indices are regular, every valid
assignment must choose all their unordered quadratics from the same
star. There are only two such center choices, and each fixes the
regular unordered quadratics uniquely. A missing candidate rejects
that center choice immediately.

The finite filtered-neighbor argument is separately
[Lean-checked](two-star-selection-formalization.md). The arithmetic
identification of the stars and the constant $21$ are ordinary proofs.

## 4. The real root determines the regular orientations

For a monic polynomial of odd degree with exactly one real root $\rho$,
the sign on the real line is negative to the left of $\rho$ and
positive to its right. Each nonreal conjugate pair contributes a
strictly positive quadratic factor.

Let $h=(T+a)(T+b)+1$ with $a<b$ and $b-a\ge3$, and let its real
roots be $r_-<r_+$. Both lie strictly between $-b$ and $-a$.
Thus $T+a$ is negative at both roots and $T+b$ is positive at both.
If $F\bmod h=T+a$, then $\rho>r_+$; if $F\bmod h=T+b$, then
$\rho<r_-$. A root in $[r_-,r_+]$ permits neither orientation.
In particular $F$ cannot vanish at either endpoint, because neither
permitted remainder does.

For each of the two center choices, sort the real roots of its regular
quadratics and the base. Their open complementary intervals number at
most $2s+1$. In each interval, all comparisons to these roots are
fixed, so every regular orientation is forced or that interval is
impossible. Require the forced orientations to belong to the acquired
local lists and respect the fixed base orientation. Exact real-root
isolation and comparison have polynomial bit cost in the polynomial
descriptions; all these quadratics have polynomial bit size.

This step enumerates orientation patterns. The subsequent verifier
checks the actual polynomial. Every valid $F$ is covered because its
unique real root is not a root of any of these selected quadratics
and therefore lies in one of the open intervals considered.

## 5. Completing and verifying every remaining assignment

If at most forty-two indices are regular, enumerate all ordered
choices at those indices and the at most twenty special ones. This
uses at most $16^{62}$ assignments, a constant independent of the
input. If more are regular, enumerate the two center choices, their
root intervals, and the at most $16^{20}$ choices at special indices.
A uniform upper bound for the number of complete assignments tested is

$$
                        16^{62}+(4s+2)16^{20}.
$$

This deliberately coarse bound is polynomial in $s$. No growing
exponent is hidden in the constants.

For each assignment the selected quadratics are distinct, since their
modular images are distinct. An integer polynomial
$(T+a)(T+b)+1$ is irreducible over $\mathbb Q$ unless
$|a-b|=2$, when it is the square of one integer linear polynomial.
Indeed its discriminant is $(a-b)^2-4$, which is a nonnegative
integer square only in that case. Two distinct members of this family
therefore cannot have a common root. The selected quadratics are
pairwise coprime over $\mathbb Q$.

It follows that the prescribed remainders determine a unique rational
polynomial of degree below $2s$. Rational polynomial CRT or the
equivalent integer linear system acquires this candidate in polynomial
bit work, including coefficient heights. Check its integrality,
degree $2s-1$, leading coefficient one, and $F(0)\equiv0\pmod N$.
Polynomial factorization over $\mathbb Q$ and exact real-root counting
then check irreducibility and the single real root. All these operations
have polynomial cost in the supplied data; no arbitrary member of an
affine family needs to be selected.

Accept a verified candidate, or reject after the complete bounded list
is exhausted. The preceding arguments prove both soundness and
completeness for the predicate in Section 1. Together with the paid
canonical base sampler, the entire attempt has polynomial expected
work when $s$ is polynomial in the bit length of $N$.

For an accepted field, the
[existing exact relation readout](growing-degree-unit-interpolation.md#3-polynomial-readout-also-in-growing-degree)
is polynomial in the expanded field and atom descriptions. The atom
norms are one, and their inverses lie in the monogenic integer order
by the integer adjugate. No further modular-evaluation acquisition
is hidden in this continuation.

## 6. The independent-base source still has sparse admission

There is a separate probability restriction for the concrete sampler
which acquires the base first and then draws independent uniform square
targets. Let $G=\mathrm{QR}_N$, and condition on any accepted base.
Do not condition on the absence of exceptional targets or on successful
interpolation. Reject a whole attempt with duplicate images; a separate
factor test may be made on such a duplicate before restarting.

The fixed exceptional and small-gap quadratics have at most twenty
possible images. A union bound on the $s-1$ fresh targets gives

$$
 \Pr[\text{at least one special index}\mid\text{base}]
                         \le\frac{20(s-1)}{|G|}.
$$

Suppose no index is special and $s-1>42$. Any admitted selection
then lies in one common unordered star, including the base. Shift
its shared endpoint to $Y=0$, so

$$
 h_i=Y^2+c_iY+1,\qquad |c_i|\ge3,
 \qquad F\bmod h_i=Y+\delta_i c_i,
 \quad\delta_i\in\{0,1\}.
$$

When $c_i,c_j$ have the same sign, their real-root intervals are
nested: for positive $c$ they contain $-1$, and for negative $c$
they contain $1$. Opposite orientations would require the unique
root of $F$ to lie to the right of one interval and to the left of
the other, which is impossible. Thus their orientations agree.

For opposite signs, different orientations have resultant
$(c_i-c_j)^2$ in the pair test and would require

$$
                       |c_i-c_j|=\gcd(c_i,c_j).
$$

But the left side is $|c_i|+|c_j|$, larger than that gcd.
So the orientations also agree across opposite-sign groups.
All $\delta_i$ are equal.

If they are zero, the unique degree-bounded interpolant is $F=Y$,
which fails the prescribed degree. If they are one, it is

$$
                              F=\frac{\prod_i h_i-1}{Y}.
$$

The identity $YF+1=\prod_i h_i$ at the public modular root forces
$\prod_iR_i=1$. Conditional only on the base, this product event has
probability exactly $1/|G|$, since the remaining targets are independent
uniform group elements. It is not necessary to assume independence
after excluding special indices.

Therefore the actual field-admission probability obeys

$$
 \boxed{\quad
 \Pr[\text{field admitted}\mid\text{accepted base}]
       \le\frac{20(s-1)+1}{|G|},\qquad s>43.
 \quad}
$$

For polynomial $s$, this is $\mathrm{poly}(n)/N$. It rules out an
inverse-polynomial field-admission rate for this independent-base
rejection source. It does not bound arbitrary factor exits, nor a base
chosen jointly from all the targets. Duplicate events, if used for
separate factor exits, have probability at most $\binom{s}{2}/|G|$;
they need no extra term in the field-admission bound when rejected.
After a failed private-root gcd test, restart the whole attempt rather
than treating the conditioned roots as fresh.

The acquired selector remains valid for a supplied base chosen
adaptively from the images: its proof is deterministic. What changes
is the probability argument. A next source must deliberately acquire
the exceptional arithmetic relation or change the interpolation family,
and must retain a useful private-root direction. Faster repeated
evaluation of this same independent-base source cannot provide that
missing admission rate.
