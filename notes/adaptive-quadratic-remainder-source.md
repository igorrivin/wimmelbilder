# A target-first family with explicit quadratic unit remainders

This note gives a concrete adaptive alternative to fixing an anchor
before drawing its target images. Every prescribed positive constant
lift admits an explicit real quadratic with a known short unit. The
remaining choice is a finite tuple of nonnegative exponents and integer
lifts; for each supplied tuple, integer linear algebra acquires the
unique possible low-degree anchor or proves that none exists.

The tuple selection and its admission probability are not acquired
here. The point is to replace an unspecified norm-equation query by
literal unit powers, explicit pair tests and an actual linear completion.
There is no new complete factoring bound.

## 1. Public targets and actual quadratic units

Let $N=pq$ be a product of two distinct odd primes. Generate independent
uniform units $x_1,\ldots,x_s$ modulo $N$, save them privately, and
publish only

$$
                  R_i=x_i^2\pmod N,\qquad
                  P=\prod_i R_i\pmod N.
$$

Uniform-unit draws have polynomial expected work; a proper gcd may
return a factor earlier. Conditional on all the public images, the
saved roots have all $4^s$ joint CRT choices uniformly. Every later
choice in this note must use only these squared images and independent
public coins, not the saved roots or root-dependent timing disclosures.

Choose distinct positive integer lifts $C_i\equiv R_i\pmod N$.
This part alone has a paid default: if $r_i\in\{1,\ldots,N-1\}$
is the canonical target residue, set $C_i=r_i+iN$ for $1\le i\le s$.
These lifts are distinct and have $O(n+\log(s+1))$ bits. Other public
lifts may be chosen, with their size and acquisition work charged.

Define

$$
 h_i(T)=T^2+(C_i+2)T+C_i,
 \qquad Y=T+1,
 \qquad k_i(Y)=Y^2+C_iY-1.
$$

The shift gives $h_i(T)=k_i(T+1)$. Each $k_i$ is irreducible over
$\mathbb Q$: its discriminant is $C_i^2+4$, which is five when
$C_i=1$, and lies strictly between $C_i^2$ and $(C_i+1)^2$ when
$C_i\ge2$. Distinct $C_i$ therefore give pairwise coprime monic
quadratics over $\mathbb Q$.

In the actual order $O_i=\mathbb Z[Y]/(k_i)$, write $y_i$ for
the class of $Y$. Then

$$
                    y_i(y_i+C_i)=1,
                    \qquad \mathrm N(y_i)=-1.
$$

Thus $y_i$ is an explicitly known global unit, with the displayed
integral inverse. No factorization of $C_i$, Pell equation, maximal
order or fundamental unit oracle is needed to obtain it.

For every supplied nonnegative exponent $e_i$, the literal remainder

$$
                              -y_i^{2e_i}
$$

is a totally negative unit of norm one in the real quadratic field.
The negative sign is deliberate. If $F=\prod h_i-A$ is monic with
no real roots, then $A$ must be negative at both real roots of every
$h_i$. These remainders satisfy that necessary sign condition
automatically. They do not assert the sufficient global inequality
$F(t)>0$ for every real $t$.

## 2. Exact completion for supplied lifts and exponents

Fix a positive degree $g<2s$ and integers $0\le e_i\le E$.
Seek a monic integer polynomial $A(T)$ of degree $g$ satisfying

$$
 \begin{gathered}
 A(T)\equiv-(T+1)^{2e_i}\pmod{h_i(T)}\quad(1\le i\le s),\\
                              A(0)\equiv P\pmod N.
 \end{gathered}
$$

Writing $\widetilde A(Y)=A(Y-1)$, these become

$$
 \widetilde A\equiv-Y^{2e_i}\pmod{k_i},\qquad
 \widetilde A(1)\equiv P\pmod N.
$$

All required coefficient pairs are computed by the exact update

$$
 (a,b)\longmapsto(b,a-C_i b),
 \qquad a+bY\equiv Y^j\pmod{k_i}.
$$

Start at $(1,0)$ and acquire the pairs for $Y^j$, $0\le j\le g$,
and for $Y^{2e_i}$. Now write
$\widetilde A=Y^g+\sum_{j<g}a_jY^j$.
The remainder conditions are $2s$ integer linear equations in the
$a_j$. Add an integer unknown $z$ and the equation

$$
                         1+\sum_{j<g}a_j-Nz=P,
$$

using a fixed integer representative of $P$. Hermite-normal-form
arithmetic decides integral feasibility and returns a solution when
one exists, as in the
[existing integer interpolation procedure](growing-degree-unit-interpolation.md#4-supplied-parameter-completion-is-integer-linear-algebra).
This is an integer linear system, not a rational CRT solution whose
denominators may be cleared afterward.

There is at most one possible $\widetilde A$ of degree below $2s$
with these remainders. The difference of two candidates would be
divisible by every pairwise coprime $k_i$, and hence by their
degree-$2s$ product, while having smaller degree. Thus, for the fixed
lift/exponent tuple, the algorithm either rejects or acquires the
unique monic degree-$g$ candidate. Shifting back gives $A$ exactly.

This uniqueness does not turn HNF into a general bounded-height
integer-solution enumeration algorithm. A supplied coefficient cap is
checked on the returned candidate. The procedure does not search
different $C_i$, different $e_i$, or all tuples within their bounds.

## 3. Certificates, costs and the field test

In each quadratic field the acquired congruence gives

$$
                \mathrm{Res}(A,h_i)
                   =\mathrm N(-y_i^{2e_i})=1.
$$

The sign from reversing the resultant is one because $h_i$ has
degree two. The literal remainder computation or the
[shared norm compiler](shared-quadratic-norm-search.md) verifies each
identity and constructs a polynomial Bezout certificate. There is no
assumed norm evaluator.

Set $H_0=\prod_i h_i$ and $F=H_0-A$. Then $F$ is monic of degree
$2s$, and

$$
                  F(0)=0\pmod N,
                  \qquad \mathrm{Res}(F,h_i)=1.
$$

The saved private product $\prod_i x_i$ is a root of $A(0)$ modulo
$N$. It is not exposed and is not an additional independent root
coordinate. Unlike the fixed-before-targets Gram proposal, here $A$
is allowed to depend on all the public target images.

If the chosen framework requires a simple totally real anchor, use
gcd and Sturm tests on $A$ to check that property. Test $F$ for no
real roots, or apply the more general component eligibility test in
[factor-or-field extraction](factor-or-field-extraction.md).
That procedure returns a proper factor or an eligible component with
the same $s$ global unit images when its stated conditions hold.
Irreducibility of $F$ need not be imposed separately.

Let $L$ bound the bit lengths of all $C_i$. In the displayed recurrence,
the coefficient one-norm grows by at most a factor $C_i+2$ at each
step. The residue of $Y^{2e_i}$ therefore has
$O(1+e_i\log(C_i+2))$ bits, and the residues of $Y^j$, $j\le g$,
have $O(1+g\log(C_i+2))$ bits. The expanded residues are charged.
A binary encoding of an enormous exponent does not make its expansion
free.

The matrix dimensions and coefficient bit lengths are polynomial in
$s,g,E,L,n$. Polynomial integer linear algebra returns polynomial-size
coordinates; polynomial shifts, products, resultants, gcds, Sturm
tests and rational factorization preserve that bound. Thus one supplied
tuple is completed and fully checked in polynomial bit work in these
parameters. The result is polynomial in $n$ when the explicit tuple,
$s,g,E$ and lift bit lengths obey polynomial bounds in $n$.

All selection and verification use only public data. Conditional on
admission and the resulting public field component, the original
private root fibers are therefore preserved. This does not bound the
probability of admission or the work spent on failed tuples.

## 4. Exact pair compatibility is a bounded power test

For $i\ne j$, put $D=C_j-C_i\ne0$. Since
$k_j-k_i=DY$ and $Y$ is a unit modulo $k_i$,

$$
                  (k_i,k_j)=(k_i,D)\subseteq\mathbb Z[Y].
$$

For two prescribed residues, a simultaneous integer polynomial exists
if and only if their difference lies in this sum of ideals. In the
present family this is exactly

$$
      Y^{2e_i}=Y^{2e_j}
           \quad\text{in }(\mathbb Z/D\mathbb Z)[Y]/(k_i).
$$

Both leading signs were negative and have canceled. The displayed
identity $Y(Y+C_i)=1$ remains valid in this possibly composite quotient.
Hence the condition is equivalently

$$
               Y^{2|e_i-e_j|}=1
           \quad\text{in }(\mathbb Z/D\mathbb Z)[Y]/(k_i).
$$

This last form uses only a nonnegative exponent. Literal pair recurrence
or binary powering decides it in polynomial bit work in
$\log|D|$, $\log(C_i+2)$ and the charged exponent bound. When
$|D|=1$ the test is vacuous. No factorization of $D$ or computation of
the full unit-group order is needed.

Pair compatibility is a useful exact rejection test. It is not claimed
to replace the full multi-polynomial integer system, the monicity and
degree conditions, or the real-root tests. A list of polynomially many
possible exponents at each index can still have exponentially many
joint tuples.

## 5. A common short exponent does not give the required anchor

Suppose all $e_i=e$ and $2e<2s$. The polynomial $-Y^{2e}$ already
has every prescribed remainder. By the degree argument of Section 2,
it is the unique polynomial of degree below $2s$ with those
remainders. It is not monic of positive degree: for $e>0$ its leading
coefficient is $-1$, and for $e=0$ it is the constant $-1$.

Thus this obvious common choice cannot supply the monic anchor. The
statement is restricted to $2e<2s$; reduction of a larger common power
modulo $\prod k_i$ is a different candidate and is not excluded here.
Nor does the pair test alone show that an unequal exponent tuple exists
with the required global properties.

The narrower arithmetic target is now explicit: select public lifts
and bounded nonnegative exponents for which the actual integral
completion passes the degree, modular-value and component-rank tests
at useful uniform conditional mean cost. Every proposed tuple has a
paid exact completion and verification procedure, and all its local
norm identities are supplied by explicit known units. No useful tuple
distribution, recursive contraction, or polynomial factoring algorithm
has yet been derived. This note is ordinary mathematics; it adds no
Lean theorem or numerical observation.
