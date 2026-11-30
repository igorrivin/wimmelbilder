# Two complete conic seeds in one acquired cubic

A correlated conic source acquires two norm-one global units in
one irreducible cubic, one common modular map, and all sixteen
conditional private root pairs in polynomial expected bit work.
This closes joint integral compatibility for this particular source.
Its exact signature classification explains what it does not supply:
almost all parameters give a totally real cubic, whose unit rank is
two. The sole one-real parameter has a fixed cubic admission equation
and probability at most $432/N$, with no positive lower bound claimed.

The construction uses the full-fiber conic mechanism from
[the conic source scope](conic-commuting-source-scope.md), with
coefficient five instead of the difference of two squares.

## 1. The actual conic source and its complete law

Let $N=pq$ for distinct odd primes. Trial division through five
returns a factor or leaves $p,q\ge7$. Draw a private parameter $t$
uniformly from $1,\ldots,N-1$. Test $\gcd(t,N)$; a proper gcd is
a factor exit. On the unit branch put

$$
 D=1+5t^2,\qquad
 u=2tD^{-1},\qquad v=(1-5t^2)D^{-1}\pmod N.
$$

The inverse is used only after testing $D$ to be a unit. Also test
$1-5t^2$ to be a unit. Every proper gcd returns a factor; a full
gcd $N$ discards this proposal. On the continuing branch $u,v$ are
units and satisfy the literal identity

$$
                              5u^2+v^2=1.
$$

Keep $t,u,v,D$ and their inversion data private. Publish only
$r=u^2$ and $s=v^2=1-5r$, followed by the public cubic data below.
In particular publishing the conic denominator would reveal
$v=2D^{-1}-1$ and would not preserve the stated private law.

Every unit pair satisfying the conic equation has the unique
parameter

$$
                               t=u/(1+v).
$$

Indeed $1+v$ is a unit: at either residue prime, $v=-1$ would
force $5u^2=0$. Substitution gives $D=2/(1+v)$ and recovers
both displayed coordinates. This proves a bijection between
accepted unit parameters and all unit points on the conic.

For each accepted public $r$, every independent choice of the
four roots of $r$ and the four roots of $1-5r$ is such a point.
The bijection therefore gives exactly sixteen parameter preimages,
all equally likely. Conditional on the entire published output,
the two roots $u,v$ are independent and uniform on their complete
four-element fibers. The public cubic is a deterministic function
of $r$, so its publication does not change this law.

The source has a constant raw acceptance bound. At a prime
$\ell\ge7$, the excluded nonzero parameters solve
$5t^2=1$ or $5t^2=-1$. If $\ell\equiv3\pmod4$, at most
two parameters are excluded. Otherwise $\ell\ge13$ and at most
four are excluded. In both cases at least $2/3$ of unit parameters
pass. The two-prime pass probability, conditional on a unit $t$,
is therefore at least $4/9$.

Distinct primes at least seven satisfy
$\varphi(N)/N\ge(6/7)(10/11)>3/4$. Hence a raw draw from
$1,\ldots,N-1$ returns a full conic point with probability at
least $1/3$; early factor exits only improve the useful terminal
probability. Uniform integer padding, gcds, modular inversion and
every rejection have polynomial expected bit cost.

## 2. The cubic, two units and common map are acquired

Since $r$ and $s=1-5r$ are units, compute the public residue

$$
                    b\equiv\frac{1-r^3-25r^2}{r(1-5r)}\pmod N
$$

and choose its unique integer representative in $1,\ldots,N$.
Set

$$
             A=25-5b,\qquad J_b(T)=T^3+AT^2+bT-1.
$$

The defining residue equation gives $J_b(r)=0\pmod N$.
For even $b$, its reduction modulo two is $T^3+T^2+1$;
for odd $b$, it is $T^3+T+1$. Both cubics have no root over
$\mathbb F_2$, hence are irreducible there and over $\mathbb Q$.
Thus every conic output supplies an actual cubic field
$K=\mathbb Q(\beta)$, $J_b(\beta)=0$, and the explicit order
$\mathbb Z[\beta]$.

The elements

$$
                             \eta_1=\beta,\qquad
                             \eta_2=1-5\beta
$$

are norm-one global units. Their norms are respectively the
negative constant coefficient of $J_b$ and

$$
                   J_b(1,5)=1+5A+25b-125=1.
$$

Here $J_b(X,Y)=X^3+AX^2Y+bXY^2-Y^3$ is the homogeneous form.
Their actual inverse certificates in the same order are

$$
 \beta^{-1}=\beta^2+A\beta+b,\qquad
 (1-5\beta)^{-1}=126+(630-125b)\beta+25\beta^2.
$$

Multiplication and substitution of $J_b(\beta)=0$ verify both
identities. The monic equation gives one common map

$$
 \psi:\mathbb Z[\beta]\longrightarrow\mathbb Z/N\mathbb Z,
 \qquad\beta\longmapsto r,
 \qquad\psi(\eta_2)=1-5r=s.
$$

No discriminant, content, or leading-coefficient inverse is needed.
The already saved roots are exactly $u^2=\psi(\eta_1)$ and
$v^2=\psi(\eta_2)$. All coefficients and inverse certificates
have $O(\log N)$ bits. Field arithmetic has fixed degree, so this
entire two-unit joint construction has polynomial expected work,
including all conic failures. It does not call a unit-group or
fundamental-unit algorithm.

## 3. Exact signature classification

There is exactly one integer value of $b$ for which this cubic
has one real embedding: $b=5$.

If $b\le4$, put $a=5(5-b)\ge5$, so
$J_b(T)=T^3+aT^2+bT-1$. Write $k=5-b\ge1$.
Then

$$
 a^2-4b=25k^2+4k-20\ge9,\qquad
 J_b(-a/2)=a(a^2-4b)/8-1>0.
$$

Since $J_b(0)=-1$, while its signs at negative and positive
infinity are negative and positive, respectively, it has two
distinct negative roots and one positive root.

If $b\ge6$, put $a=5(b-5)\ge5$, so
$J_b(T)=T^3-aT^2+bT-1$. With $k=b-5\ge1$,

$$
 a^2-4b=25k^2-4k-20\ge1,\qquad
 J_b(a/2)=-a(a^2-4b)/8-1<0.
$$

But $J_b(0)=-1$ and $J_b(1/5)=1/125>0$, with
$a/2>1/5$. The signs at $0,1/5,a/2,+\infty$ prove that
it has three distinct positive roots.

Finally, at $b=5$ the cubic is $T^3+5T-1$, whose derivative
is everywhere positive. It has exactly one real root and
discriminant $-527$. Thus every $b\ne5$ gives a totally real
cubic with unit rank two, whereas $b=5$ has unit rank one.
This is a classification, not a probabilistic signature heuristic.

## 4. The one-real branch keeps its signs but is sparse

For the selected representative $1\le b\le N$, $b=5$ is
equivalent to

$$
                              r^3+5r-1=0\pmod N.
$$

At a prime $\ell$, let $\mathcal S_{5,\ell}$ be the set of
public conic values $r$. Each has four unit-parameter preimages,
so Section 1 gives
$|\mathcal S_{5,\ell}|\ge(\ell-1)/6$.
The accepted public law is uniform on
$\mathcal S_{5,p}\times\mathcal S_{5,q}$.
The cubic equation permits at most three residues at each prime.
Consequently, under the actual accepted-conic law,

$$
 \Pr(b=5)
 \le\frac9{|\mathcal S_{5,p}||\mathcal S_{5,q}|}
 \le\frac{324}{\varphi(N)}
 \le\frac{432}{N}.
$$

The bound may be replaced by its minimum with one. It neither
asserts a positive lower bound nor includes earlier gcd factor
exits. On this branch the exact unit relation is
$\eta_2=\beta^3$, but the public-only test has retained all
sixteen private root pairs. Thus $v/u^3$ is a uniform square root
of one and gives a proper factor with conditional probability
$1/2$. Generating $v$ instead as the literal power $u^3$ would
lose precisely this useful parity.

## 5. A third affine unit does not add a third seed

There is a further explicit norm-one unit for every $b$:

$$
                    \eta_3=1-(b-5)\beta,\qquad
                    \eta_2\eta_3=\beta^3.
$$

The identity follows by expanding and using $J_b(\beta)=0$;
it also acquires an inverse and norm one for $\eta_3$. Its
modular image is $r^3/s$. The available saved square root is
the monomial $u^3/v$. At either prime its sign is the sum of
the signs of $u$ and $v$, so these three root coordinates have
only two independent directions. The displayed unit relation
evaluates to the literal private identity
$u^{-3}v(u^3/v)=1$.

A third independently hidden root of that image would be a new
acquisition operation. It is not supplied by the additional
affine unit or by its known monomial root. The present theorem
therefore supplies joint cubic compatibility with two full seeds,
while leaving an actual relation surplus or other useful readout
to be acquired. It changes no complete factoring bound.
