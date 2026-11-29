# An explicit square-producing cubic family and its modular acquisition problem

There is an explicit family of irreducible complex cubic fields in
which the supplied norm-one unit is an algebraic square. For every
fixed distinct semiprime $N=pq$, $p,q\ge5$, at least one quarter of
uniform unit squares admit compatible parameters with a usable
modular map. The parameters have $O(\log N)$ bits.

This proves existence at a constant rate for an exceptional family,
rather than an acquisition algorithm at that rate. The remaining
operation is to find a root of one explicit quartic congruence modulo
the unfactored $N$. None of the proofs below assume that operation
has polynomial expected cost. All statements in this note are
ordinary mathematics except for the narrow checked core described
below; no numerical experiments are used.

## 1. Exact classification of the square-producing cubics

Let $a,c\in\mathbb Q$, with $a>0$, $c>0$, and suppose

$$
                    f(T)=T^3+cT-a
$$

is irreducible. Write $K=\mathbb Q(\gamma)$ for its cubic field.
The unit candidate is

$$
 U=\frac{\gamma^2+c}{\gamma^2}=\frac a{\gamma^3}.
$$

Then $U$ is a square in $K$ if and only if there are rational $r,s$
satisfying

$$
                       r^2=2as,\qquad c=s^2-2r.
$$

Indeed, $U$ is a square if and only if some $w\in K$ satisfies
$w^2=\gamma/a$. This element generates $K$, since its square does.
Also $\mathrm N(w)^2=1/a^2$. Choose its sign so that
$\mathrm N(w)=-1/a$. Its minimal polynomial, multiplied by $a$,
then has the form

$$
                         G(W)=aW^3+rW^2+sW+1.
$$

The element $w$ satisfies $a^2w^6+cw^2-1=0$. The minimal
polynomials of $w$ and $-w$ are distinct: their squared values
generate the same cubic, so an embedding identifying them would
fix that cubic and send the nonzero $w$ to $-w$. Comparing leading
coefficients therefore gives

$$
 a^2W^6+cW^2-1=-G(W)G(-W).
$$

The actual product is

$$
 -G(W)G(-W)
   =a^2W^6+(2as-r^2)W^4+(s^2-2r)W^2-1,
$$

which proves necessity. Conversely those two coefficient equations
factor the sextic. If $w$ is a root of $G$, then $aw^2$ is a root
of $f$. Irreducibility of $f$ forces
$\mathbb Q(aw^2)=\mathbb Q(w)$ of degree three. Thus
$w\in K$ after identifying $aw^2$ with $\gamma$, proving sufficiency.

There is also a literal polynomial identity under the same two
parameter equations:

$$
 (X^2+c+r)^2-(X^2+c)(X+s)^2
                    =-2s(X^3+cX-a).
$$

Evaluation gives a direct identity in the supplied field. Set
$\zeta=\gamma^2+c=a/\gamma$. The two parameter equations give

$$
                      (r+\zeta)^2=\zeta(\gamma+s)^2.
$$

Both denominators $\gamma+s$ and $r+\zeta$ are nonzero, since
otherwise $\gamma$ would be rational. Hence
$(r+\zeta)/(\gamma+s)$ is an explicitly acquired square root
of $\zeta$, and its quotient by $\gamma$ is a square root of $U$.

## 2. An integer family with exact norms and ideals

Choose integers $A>6$, $\gcd(A,3)=1$, and $T\ge1$. Put

$$
 a=3/A,\qquad r=6T,\qquad s=6AT^2,
 \qquad c=36A^2T^4-12T.
$$

Then $c>0$, $3\mid c$, and the classification equations hold
exactly. The polynomial

$$
                           A(X^3+cX)-3
$$

is primitive and Eisenstein at three. Its field has one real
embedding and one pair of complex embeddings, since
$3x^2+c>0$ for real $x$. The actual norms are

$$
            \mathrm N(\gamma)=a,\qquad
            \mathrm N(\gamma^2+c)=a^2,\qquad
            \mathrm N(U)=1.
$$

The ideal equality $(\gamma^2+c)=(\gamma)^2$ follows from the
same valuation proof as in the
[mixed-signature construction](mixed-signature-quadratic-seed-family.md):
outside primes over $3A$, both atoms are integral and their product
has valuation zero; over a divisor of $A$, $v(\gamma)<0$ gives
$v(\gamma^2+c)=2v(\gamma)$; at three, positivity and the product
equation give $2v(\gamma)<v(3)\le v(c)$ and the same equality.
Thus $U$ is a global unit. In this explicit subfamily it is also
an algebraic square, not merely a locally soluble candidate.

## 3. The actual public congruence and safe readout

Fix $N=pq$ as above. Choose any public unit $u\pmod N$; $u=1$
is sufficient. Acquire one fresh uniform unit $h$ and expose only
$\sigma=h^2$. Proper gcds during seed acquisition are factor exits.
No second independently prescribed square is needed.

Choose $A_0\in[0,3N)$ by CRT so that

$$
              A_0\equiv3(u\sigma)^{-1}\pmod N,
                         \qquad A_0\equiv1\pmod3,
$$

and set $A=A_0+3N$. Then $3N<A<6N$ and $A$ is coprime
to $3N$. The remaining equation is

$$
              36A^2T^4-12T\equiv\sigma-u^2\pmod N.
$$

For any solution, choose the representative $1\le T\le N$,
using $T=N$ for residue zero, and apply Section 2. The resulting
integer $c$ satisfies $0<c<1296N^6$. All parameters, field
coefficients, and explicit square-root descriptions have $O(n)$
bits for $n=\mathrm{bitlength}(N)$. Their construction and
verification are deterministic polynomial work once $T$ is supplied.

The field has the actual localized map $\gamma\mapsto u$,
$\gamma^2+c\mapsto\sigma$: an integral model is
$\beta=A\gamma$, with monic polynomial
$X^3+A^2cX-3A^2$ and selected root $Au\pmod N$.
The exact parameter identity gives

$$
                         (r+\sigma)^2=\sigma(u+s)^2.
$$

Before finding $T$, compute $D=\gcd(\sigma+2u^2,N)$.
A proper gcd is already a factor. If $D=1$, every compatible
solution has both $u+s$ and $r+\sigma$ invertible modulo $N$.
To check this, work modulo either prime. The displayed identity
and $\sigma\ne0$ show that one denominator vanishes exactly when
the other does. In that case $s=-u$, $r=-\sigma$, and
$r^2=2u\sigma s$ forces $\sigma=-2u^2$, contradicting $D=1$.
Thus the public expression

$$
                         Y=(r+\sigma)(u+s)^{-1}\pmod N
$$

is a verified square root of $\sigma$. This guard is sufficient;
the converse claim that every point on the derivative locus has
an unusable readout is not needed.

## 4. Exact solvability over each prime

Fix a prime $\ell\ge5$ and a nonzero $u\in\mathbb F_\ell$.
For nonzero square $\sigma$, normalize

$$
 R=\sigma/u^2,\qquad v=s/u,\qquad w=r/u^2.
$$

The two required parameter equations become

$$
                         w^2=2Rv,\qquad R=v^2-2w+1.
$$

They imply $(w+2v)^2=2v(v+1)^2$. If $v=-1$, they force
$R=-2$. Away from that excluded derivative value, put
$t=(w+2v)/(v+1)$. Then

$$
 v=t^2/2,\qquad
 w=\frac{t((t-1)^2+1)}2,\qquad
 R=\left(\frac{(t-1)^2+1}{2}\right)^2.
$$

Conversely these formulas satisfy the two equations for every $t$.
Because $6$ and $A$ are units, a compatible $(r,s)$ corresponds
exactly to a solution $T=r/6$ of the public quartic: the first
equation fixes $s=Ar^2/6=6AT^2$.

Let $\chi$ be the quadratic character, with $\chi(0)=0$, and set
$d=\chi(-1)$ and $e=\chi(-2)$. A nonzero square $R=y^2$ is
in the displayed image if either $2y-1$ or $-2y-1$ is a square,
where zero is allowed. It fails precisely when both characters
are $-1$. The number of such nonzero $y$ is

$$
                         F_\ell=\frac{\ell-4+2e+d}{4}.
$$

For completeness, sum
$(1-\chi(2y-1))(1-\chi(-2y-1))$ over all $y$.
The two linear sums vanish and
$\sum_y\chi(1-4y^2)=-d$, so the sum is $\ell-d$.
The quadratic character identity follows by counting
$(x-z)(x+z)=1$, which has $\ell-1$ solutions.
Subtract the $y=0$ contribution $(1-d)^2=2-2d$ and the
two zero-argument contributions at $y=\pm1/2$, whose sum is
$2(1-e)$. Every remaining failure contributes four, giving
the claimed formula.

The failure set is invariant under $y\mapsto-y$, with no fixed
point. There are $(\ell-1)/2$ nonzero squares, so their image
count is

$$
                         A_\ell=\frac{3\ell-2e-d}{8}.
$$

The bad value $R=-2$ is a square exactly when $e=1$, and in
that case it belongs to the image: if $y^2=-2$, then
$2y-1=(y+1)^2$ and $-2y-1=(y-1)^2$.
The exact number of squares which are both soluble and off the
derivative locus is therefore

$$
               B_\ell=A_\ell-\frac{1+e}{2}
                       =\frac{3\ell-4-6e-d}{8}.
$$

For $\ell\ge11$, the inequalities $d,e\le1$ give
$B_\ell\ge(3\ell-11)/8\ge(\ell-1)/4$.
At five the nonzero squares are $1,4$, and at seven they are
$1,2,4$; in both cases $e=-1$ and the formula gives
$B_\ell=(\ell-1)/2$. Thus at least one half of the nonzero
squares at every prime $\ell\ge5$ satisfy both requirements.

## 5. Fixed-input existence and the remaining cost

Conditional on any public unit $u$, the two CRT coordinates of
the uniform square $\sigma$ are independent and uniform in their
prime square groups. Section 4 and CRT therefore prove

$$
 \Pr\bigl[\gcd(\sigma+2u^2,N)=1
       \text{ and the quartic has a root modulo }N\bigr]\ge\frac14.
$$

For every input in this event there is an integer representative
$1\le T\le N$, hence a polynomial-bit-size square-producing
field with a usable map. This is a statement for every fixed
semiprime, not an average over $N$.

If a root is acquired using only public data, the corresponding
$Y$ is public. Conditional on $\sigma$ and all such choices, the
private $h$ remains uniform over its four roots. Hence
$\gcd(h-Y,N)$ is proper with probability exactly one half.
The public derivative test and public solvability event do not
disturb that law. A failed private readout requires a fresh seed;
its roots cannot be reused under the same unconditioned argument.

The quartic-root operation is still unpaid. Enumerating all $N$
residues would find a root or certify absence in
$O(N\,\mathrm{poly}(n))$ work, but a short quartic description
does not give a polynomial-time root finder modulo an unfactored
composite. Factoring the quartic over $\mathbb Q$ does not solve
this modular problem. Nor can one use the private $h$ to choose
the parameters and then invoke a fresh four-root law: the choices
must not reveal or encode that branch.

Likewise, first choosing $r,s$ and manufacturing
$\sigma=Y^2$ from a known $Y$ does not acquire an independent
private root of that prescribed square. Such a source requires its
own distribution and readout proof. The constant existence theorem
above uses an actual uniform square sampled before the public
parameter search.

This construction supplies a concrete exceptional family beyond
mere scaling of the septic units. It improves the existence target
and identifies an exact modular acquisition problem; it does not
lower the complete factoring bound $L_N[1/3,200000]$.

The [finite companion](cubic-square-construction-formalization.md)
checks ten actual coefficient, factorization, polynomial-defect,
guarded readout, denominator and parameter-initializer statements.
It does not formalize the number-field classification or ideal
arguments, the finite-field character count, seed probabilities,
parameter acquisition or cost. Those conclusions remain the
ordinary proofs above.
