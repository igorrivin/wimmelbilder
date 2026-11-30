# Sparse useful square classes in the acquired conic cubic

The [correlated conic source](conic-joint-cubic-source.md) acquires
two complete private square-root fibers in one cubic at polynomial
expected cost. Its original two unit classes nevertheless admit a
nonzero global-square parity with probability at most
$O(\log N/N)$ under the actual accepted source law. This includes
every exact unit relation with a nonzero coefficient parity. The
bound concerns this canonical, coefficient-five source and these
supplied classes; it does not bound early factor exits or every
possible reader or correlated source.

## 1. The event and its real-sign restriction

Retain the source assumptions $N=pq$ with distinct primes
$p,q\ge7$, and its representative $1\le b\le N$. Put

$$
 J_b(T)=T^3+(25-5b)T^2+bT-1,\qquad
 K=\mathbb Q(\beta),\qquad J_b(\beta)=0.
$$

The polynomial is irreducible modulo two for either parity of
$b$. The acquired norm-one global units are
$\eta_1=\beta$ and $\eta_2=1-5\beta$. Define the event
$\mathcal E$ to mean that at least one of

$$
                         \beta,\qquad \eta_2,\qquad\beta\eta_2
$$

is a square in $K$. This definition permits an arbitrary subsequent
global-square test and does not assume that a modular square-root
specialization has already been acquired.

For $b\ge6$, the signature proof in the source note places the
three real roots of $J_b$ in

$$
 (0,1/5),\qquad (1/5,5(b-5)/2),\qquad
 (5(b-5)/2,\infty).
$$

Consequently $\beta$ is positive at every real embedding, while
$\eta_2$ and $\beta\eta_2$ each have signs $(+,-,-)$.
A nonzero square cannot have a negative real image. Thus, for
$b\ge6$, event $\mathcal E$ requires that $\beta$ itself be a
square. We include all five parameters $1\le b\le5$ as possible
exceptions without making a square assertion for each of them.

## 2. A square forces an integer Pell certificate

Suppose $\gamma^2=\beta$ with $\gamma\in K$. The element
$\gamma$ is integral, since it is integral over the ring of
integers through $Z^2-\beta$, and it is a unit. Moreover,
$\mathbb Q(\gamma)=K$ because it contains $\beta$. Its monic
minimal polynomial therefore has the form

$$
                g(Z)=Z^3+aZ^2+cZ+\varepsilon,
       \qquad a,c\in\mathbb Z,\quad \varepsilon\in\{1,-1\}.
$$

Here the constant coefficient is a sign because
$\mathrm{Norm}(\gamma)^2=\mathrm{Norm}(\beta)=1$.
Taking the product over the three embeddings gives the exact
polynomial identity

$$
 J_b(Z^2)=g(Z)(-g(-Z))
         =(Z^3+cZ)^2-(aZ^2+\varepsilon)^2.
$$

Coefficient comparison yields

$$
             2c-a^2=25-5b,\qquad b=c^2-2a\varepsilon.
$$

Eliminating $b$ gives

$$
 (a+5\varepsilon)^2=5c^2+2c,\qquad
 (5c+1)^2-5(a+5\varepsilon)^2=1.
$$

This is a necessary integer certificate, not a heuristic about
square classes. The implication from the coefficient identities
and the square-certificate identity below are
[Lean-checked](conic-cubic-source-formalization.md); integrality,
minimal-polynomial comparison and the counting proof remain ordinary.
The certificate is also sufficient: given these coefficient
identities, the element

$$
                        \gamma=-\frac{a\beta+\varepsilon}{\beta+c}
$$

has square $\beta$, since
$\beta(\beta+c)^2-(a\beta+\varepsilon)^2=J_b(\beta)=0$.
The denominator is nonzero because $\beta$ has degree three.
This field identity does not assert that $\beta+c$ has a unit
image modulo $N$; that is a separate readout issue. Only necessity
is used in the probability bound.

## 3. Only logarithmically many canonical parameters can pass

Write $x=5c+1$, $y=a+5\varepsilon$, and $t=|c|$.
For integer $c$,

$$
 y^2=5c^2+2c\le9c^2,\qquad
 b=c^2+10-2\varepsilon y\ge(t-3)^2+1.
$$

Thus $b\le N$ implies $|c|\le3+\sqrt N$. Define the
explicit integers

$$
 C=3+\lceil\sqrt N\rceil,\qquad
 B=\mathrm{bitlength}(15C).
$$

Every certificate above satisfies

$$
                  |x|\le5C+1,\qquad |y|\le3C,
                  \qquad x^2-5y^2=1.
$$

The number of these Pell solutions is at most $4B+2$.
Indeed, orient any solution with $y\ne0$ to $x>0,y>0$ and
associate the positive real number $u=x+y\sqrt5$. Then
$1<u<15C<2^B$. If $u_2>u_1$ arise from two such solutions,
their quotient is an element $x'+y'\sqrt5$ of $\mathbb Z[\sqrt5]$
with norm one and value greater than one. Its conjugate is its
positive inverse, so $x'>1$ and $y'>0$. In particular $y'\ge1$
and $u_2/u_1>2$. The same observation gives $u_1>2$ for the
first solution. Multiplicative spacing therefore permits at most
$B$ positive solutions below $2^B$. Restoring the four sign
choices, and the two solutions $(\pm1,0)$, proves the bound.
This argument neither computes nor assumes a fundamental unit.

For each signed pair $(x,y)$, the value $c=(x-1)/5$ is fixed
if it is integral. Each of the two choices of $\varepsilon$
then fixes $a=y-5\varepsilon$ and $b=c^2-2a\varepsilon$.
Hence at most $8B+4$ integers $b$ in the selected range can
have $\beta$ square. Including the five small exceptions from
Section 1, event $\mathcal E$ is supported on at most

$$
                                  K_N=8B+9
$$

canonical values of $b$. Since $B=O(\log N)$, this is the
claimed logarithmic count.

## 4. Transfer to the actual correlated source law

Let $\mathcal S_{5,\ell}$ be the accepted public conic values
at the prime $\ell$. The source proof gives
$|\mathcal S_{5,\ell}|\ge(\ell-1)/6$ and an exactly uniform
accepted public law on
$\mathcal S_{5,p}\times\mathcal S_{5,q}$. This does not say
that the integer coefficient $b$ is uniform.

For each fixed integer $b$, its admitted public residue $r$
satisfies $J_b(r)=0\pmod N$. This monic cubic has at most
three roots at either prime, hence at most nine CRT roots.
Union over the possible coefficients therefore gives

$$
 \Pr(\mathcal E\mid\text{accepted conic output})
 \le\frac{9K_N}{|\mathcal S_{5,p}||\mathcal S_{5,q}|}
 \le\frac{324K_N}{\varphi(N)}
 \le\frac{432(8B+9)}{N}.
$$

The bound can be replaced by its minimum with one. Testing all
three parities, or choosing a square certificate after seeing the
entire public output, remains inside the same event. A further
postselection must charge its own probability; it does not inherit
an unconditioned inverse-polynomial rate from the conic source.

Every exact relation $\beta^e\eta_2^f=1$ with a nonzero parity
vector implies $\mathcal E$: removing the even exponents expresses
the indicated nonzero parity monomial as a square in $K$.
The third affine unit of the source,
$\eta_3=\beta^3\eta_2^{-1}$, has no additional class in this
span, and its supplied private root has the corresponding dependent
sign. Thus the bound also covers useful odd relations in these
original rows and their supplied monomial extensions.

The polynomial joint-field construction remains valid, including
all sixteen conditional private roots. What this theorem rules out
is an inverse-polynomial admission rate for the stated global-square
or odd-relation event under its fixed coefficient-five, canonical-lift
law. It does not bound early gcd factor exits, other readout operations,
new independently acquired classes, changed coefficient lifts, or
different correlated laws. No complete factoring-time lower bound
or improvement follows from this event bound.
