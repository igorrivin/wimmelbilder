# Density of catalogue matches to a fixed monomial pool

Every fixed seed monomial gives a nonzero polynomial obstruction to
matching an additional norm-$4$ quadratic atom in the canonical
normalized field. This extends the
[original-image bound](original-image-catalogue-density.md) to a
prescribed monomial pool. Proper matching gcds and canonical atoms
are included. The numerical exponent degree, rather than just the
binary length of the exponents, enters the probability bound.

This ordinary theorem bounds the specified matching operation. It
does not classify the remaining integer catalogue targets, bound
unrelated factor exits, or establish a general factoring lower bound.

## 1. Fixed pool and actual fresh-batch law

Fix $N=pq$ for distinct primes $p,q\ge5$, and fix $s\ge3,h\ge0$.
Trial division by three is a separate paid factor exit when needed.
Use the [canonical normalized source](normalized-helper-ratio-source.md)
and its independent uniform public images

$$
                  R_1,\ldots,R_s\in\mathrm{QR}_N.
$$

This is the law at the output of a fresh unit-seed batch. Earlier
unit-sampling gcds and deterministic preprocessing exits are separate.
The same theorem applies conditional on any preceding history for
which this fresh-batch law holds.

Before inspecting these images, supply a finite pool
$\mathcal B\subset\mathbb Z^s$. Independent pool-selection coins may
also be fixed first. For $b\in\mathcal B$, put

$$
                 X_b=\prod_iR_i^{b_i},\qquad
                 |b|_1=\sum_i|b_i|.
$$

Acquire the complete integer quadratic catalogue and compare each
coefficient $C$ to every $X_b$ by $\gcd(C-X_b,N)$.
Retain a full match with its actual original-seed incidence column
$b$, together with the original seed units and kernel helpers.
Acquire and project the exact relation lattice of this list.
Call the outcome useful if a proper matching gcd is returned or
the resulting projected seed-relation rank is positive.

The scope is this list and these matches. In particular, an
unmatched unit has not acquired a saved root, and two representations
of the same image have not acquired independent roots.

## 2. One universal Laurent polynomial

Work first with independent indeterminates $x_1,\ldots,x_s$ and an
additional indeterminate $X$. Write

$$
 P=\prod_ix_i,\qquad
 M(X)=\prod_i(x_i-X),\qquad m=s+h+2.
$$

Let

$$
 L_j(X)=\mathrm{Tr}_{Y^2+XY-1}(Y^j),\qquad
 L_0=2,\quad L_1=-X,\quad L_{j+2}=-XL_{j+1}+L_j.
$$

For $j\ge1$, the degree of $L_j$ is $j$ and its leading coefficient
is $(-1)^j$, over every field.

The [catalogue trace identity](complete-normalized-quadratic-atoms.md)
shows that a noncanonical norm-$4$ coefficient satisfies

$$
            2\mathrm{Tr}(T)+M_-(C)\mathrm N(T)=0.
$$

Modulo either prime divisor of $N$, the actual source gives
$T=Y^m(Y+t)$ and $t=-1-2/P$. Multiplying this equality by the
unit $P^2$ gives the following polynomial, evaluated at $X=C$:

$$
\begin{aligned}
\mathcal Q(x;X)
={}&2P^2L_{m+1}(X)-2P(P+2)L_m(X)\\
 &+(-1)^mM(X)\bigl(XP^2+(2X+4)P+4\bigr).
\end{aligned}
$$

Here $\mathrm N(Y)=-1$ and
$P^2\mathrm N(Y+t)=XP^2+(2X+4)P+4$.
Thus, if any noncanonical catalogue coefficient matches $X_b$
at a prime $\ell\mid N$, then

$$
                    \mathcal Q(x;x^b)=0\pmod\ell,
                    \qquad x^b=\prod_i x_i^{b_i}.
$$

This one event covers all noncanonical catalogue coefficients at
once; no union over the catalogue size is necessary.
The restriction $s\ge3$ uses the proved exclusion of norm $-4$
in this canonical catalogue.

## 3. Nonvanishing for every integer monomial vector

For every $b\in\mathbb Z^s$, the Laurent polynomial
$\mathcal Q(x;x^b)$ is nonzero over every field of characteristic
at least five. We prove this by a literal leading-term calculation.

Choose a coordinate $z=x_i$ and regard the other variables as
elements of their rational-function field. Write $P=Bz$ and
$x^b=Az^{b_i}$, where $A,B$ are nonzero monomials in the other
variables.

If $b_i=c>0$, the highest $z$ exponent in the first trace term is
$2+c(m+1)$, with nonzero coefficient
$2B^2(-A)^{m+1}$. The other trace terms have smaller exponents.
The norm term has exponent at most $2+c(s+1)$: the degree of
$M(Az^c)$ is at most $cs$. Since $m>s$, the first trace term is
strictly higher.

If $b_i=-c$ with $c\ge2$, the lowest exponent in that same first
trace term is $2-c(m+1)$. The competing trace exponents are at
least $1-cm$, which is strictly larger. The norm term has lowest
exponent at least $1-c(s+1)$, again strictly larger. The same
nonzero coefficient therefore proves nonvanishing.

It remains to treat $b_i\in\{0,-1\}$ for every $i$.
If some $b_i=-1$, use that coordinate. The two lowest trace
terms now tie at exponent $1-m$, and their sum has coefficient

$$
                         -2B(-A)^m(AB+2).
$$

The norm term has lowest exponent at least $-s>1-m$.
Moreover

$$
                         AB=\prod_{j\ne i}x_j^{1+b_j}.
$$

If any other coordinate has exponent zero, this is a nonconstant
monomial, so $AB+2$ is a nonzero polynomial.
If all coordinates have exponent $-1$, then $AB+2=3$, still
nonzero in characteristic at least five.

Finally, if $b=0$, then $X=1$. The norm term has the unique
highest-total-degree monomial $(-1)^mP^3$, whereas every trace
term has total degree at most $2s$. This proves the remaining case.

Put $b_i^-=\max\{-b_i,0\}$. Multiplication by the monomial

$$
                         \prod_i x_i^{(m+1)b_i^-}
$$

clears every negative exponent of $\mathcal Q(x;x^b)$ without
changing its zeros on unit tuples. The resulting nonzero polynomial
has total degree at most

$$
                         D_b=3s+(m+1)|b|_1.
$$

Indeed, every term before substitution has the form $x^aX^j$,
where $a$ has nonnegative coordinates, $|a|_1\le3s$, and
$0\le j\le m+1$. After clearing, its degree is at most the
displayed bound.

## 4. Canonical matches and complete probability bounds

The CRT components of a fresh uniform $\mathrm{QR}_N$ batch are
independent uniform tuples on $\mathrm{QR}_p^s$ and
$\mathrm{QR}_q^s$. A nonzero polynomial of total degree $D$
vanishes on at most a fraction $D/|S|$ of $S^s$ for any finite
subset $S$ of a field; induction on the number of variables gives
this elementary root-count bound.

Consequently, for every fixed $b$ and either $\ell=p,q$,

$$
 \Pr\bigl(\mathcal Q(R;X_b)=0\pmod\ell\bigr)
       \le \min\left\{1,\frac{2D_b}{\ell-1}\right\}.
$$

Canonical catalogue atoms require a separate comparison.
For $b\ne e_i$, the Laurent polynomial $x_i-x^b$ is nonzero
over every field. Clearing its denominators gives a polynomial
of degree at most

$$
                               d_b=1+|b|_1.
$$

Thus a canonical comparison $C_i\equiv X_b\pmod\ell$ with
$b\ne e_i$ has probability at most
$\min\{1,2d_b/(\ell-1)\}$.
For $b=e_i$, the deterministic self-match is just the original
unit with its original incidence column.

Outside all these exceptional one-prime events, every retained
row is an original canonical unit or helper, possibly copied
with identical incidence. The
[canonical independence theorem](normalized-seed-relation-rank.md)
then gives zero projected seed rank, and there is no proper
matching gcd. Define

$$
 A_{\mathcal B}
   =\sum_{b\in\mathcal B}D_b+
      \sum_{\substack{1\le i\le s,\ b\in\mathcal B\\b\ne e_i}}d_b.
$$

The complete specified operation therefore satisfies

$$
 \boxed{\displaystyle
 \Pr(\text{useful outcome})
 \le\min\left\{1,\,
 A_{\mathcal B}\left(\frac2{p-1}+\frac2{q-1}\right)\right\}.}
$$

This includes proper matching gcds; no independence between
different catalogue targets, pool entries or matching events is used.
An augmented score equal to acquired rank on continuation and $s$
on a proper matching-factor exit has mean at most $s$ times this
bound.

For full-modulus matches alone, CRT independence gives the sharper
bound

$$
 \min\left\{1,\,
 \frac{\displaystyle\sum_{b\in\mathcal B}D_b^2+
       \displaystyle\sum_{\substack{1\le i\le s,\ b\in\mathcal B\\b\ne e_i}}d_b^2}
      {|\mathrm{QR}_N|}\right\},
$$

Equivalently, one may multiply the clipped one-prime bounds for
each fixed comparison before summing. This sharper expression
bounds any noncanonical full match or canonical nonself full
match; it omits proper matching-factor exits.
For a pool consisting only of the original images, the linked
original-image theorem has smaller degree constants.

## 5. Acquisition, conditioning and scope

The catalogue, exact integer roots, normalized inverse polynomials,
public matching gcds and projected relation lattice have their
already proved polynomial cost in the actual expanded field and
pool data. Modular monomials are computed by binary powering.
The probability proof does not require expanding the potentially
large Laurent polynomial.

In particular, polynomial binary exponent length is not the same
as a polynomial value of $|b|_1$. The displayed estimate is small
for polynomial numerical degrees and large prime factors. It
can be vacuous for large numerical exponents, even when the public
monomials themselves are cheap to evaluate.

The pool must be fixed independently of the fresh images.
If an algorithm chooses its exponents after inspecting them,
one may union over a prescribed family of all possible exponent
vectors, charging that whole family. Its number is not bounded
merely by the size of the eventual chosen pool. No bound for an
arbitrary image-adaptive pool follows here.

Likewise, conditioning on a later public gate of probability
$\eta>0$ gives at most the raw upper bound divided by $\eta$;
the gate and all rejected work must be charged. Fresh repeated
batches satisfy the same bound conditional on preceding history
when their pool is fixed before each fresh draw. The theorem
does not condition for free on a favorable catalogue or match.

The necessary polynomial equation for noncanonical norm-$4$ atoms
depends only on the displayed source residues, so changing integer
coefficient lifts without changing those residues does not change
that equation. Arbitrary lifts need not retain the canonical
exclusion of norm $-4$.
The useful-rank conclusion additionally uses the canonical
independence theorem and is only asserted for its actual source.
No classification of all extra atoms, positive useful-event rate,
or bound on other factoring routes is claimed.

In particular, the [public square-correction reader](catalogue-square-correction.md)
keeps unmatched auxiliary units and uses exact relations with even
auxiliary exponents. It does not require their images to match this
fixed pool. Its acquired parity-rank event is not bounded by the
matching theorem proved here.
