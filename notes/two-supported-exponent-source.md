# Acquiring two supported exponent directions with honest square fibers

A simultaneous lcm and CRT construction acquires two individual
supported integral exponent directions for arbitrarily many quadratic
seed slots. It uses fresh square roots and public gcd gates, keeps
polynomial coefficient bit lengths, and does not require a period,
integer factorization, or rejection over large integer lift boxes.

Together with the common direction it supplies the actual family
$b\mathbf1+\kappa_1e_1+\kappa_2e_2$ at its numerical expansion cost. This
changes the relative pattern and lift geometry of the
[one-supported source](adaptive-supported-exponent-source.md).
No favorable signature or component admission is claimed. The
[central obstruction](supported-source-central-obstruction.md) for
that previous source is not a theorem about this changed family.

## 1. A paid public source for the required residue gates

Let $N=pq$ with distinct odd primes, let
$n=\mathrm{bitlength}(N)$, and let $s\ge3$ be the desired number
of seed slots. Trial division by the integers through $16s$ either
returns a proper factor or establishes $p,q>16s$. This is polynomial
work in $s,n$; no factorization oracle is used.

Draw a uniform unit $x_1\pmod N$, save it privately, and publish
$R_1=x_1^2$. Draw a fresh uniform unit $x_2$, retaining it when

$$
                              \delta=R_2-R_1
$$

is a unit modulo $N$. A proper gcd is an immediate factor; a gcd
equal to $N$ causes a new draw in that slot. Uniform unit draws
themselves are implemented by uniform residues and gcd tests, with
the same proper-factor exits.

For each $j\ge3$, draw a fresh saved unit root $x_j$ and image
$R_j=x_j^2$. Require all of

$$
 R_j-R_1,\qquad R_j-R_2,\qquad
 R_j-R_i+\delta,\qquad R_j-R_i-\delta\quad(3\le i<j)
$$

to be units modulo $N$. Test these conditions by gcds. Return any
proper gcd, and retry the current slot if a failed gate supplies
no proper factor.

For a fixed history modulo a prime $p$, at most $2j-4$ values
are forbidden for the new square image. A uniform unit square is
uniform on the $(p-1)/2$ quadratic residues. Since $p>16s$,

$$
             \frac{2j-4}{(p-1)/2}\le\frac{4s-8}{16s}<\frac14.
$$

The same bound holds at $q$. For the new uniform unit draw, its
two CRT coordinates are independent conditional on the preceding
public history. Thus every later slot passes with probability at
least $9/16$. The second-slot difference test obeys this bound too.
Treating all failures as retries only increases expected work over
the actual factor-or-source algorithm. Uniform unit acquisition
also has constant expected overhead, since $p,q>16s$. Consequently
the entire source has polynomial history-conditional expected work
in $s,n$, including all failed draws and gcd tests.

These are exclusively public-image tests. Conditional on the full
public transcript of a successful call, the retained private roots
are still independent uniform members of their four-root fibers.
The accepted public images are not asserted to be independent
uniform squares. In particular, repeated images among later slots
are permitted when they pass the displayed gates.

## 2. Acquire all cross coprimalities with one lcm

For $3\le j\le s$, acquire the canonical residue
$r_j\in\{0,\ldots,N-1\}$ satisfying

$$
                    r_j=\delta^{-1}(R_j-R_1-1)\pmod N,
$$

and choose the separated positive lifts

$$
                               w_j=r_j+2jN.
$$

They are distinct, exceed one, and any two differ in absolute value
by at least $N+1$. Therefore every integer

$$
                    m_{ij}=w_i-w_j+1\qquad(3\le i,j\le s)
$$

is nonzero. The diagonal value is one. Modulo $N$,

$$
                    \delta m_{ij}=R_i-R_j+\delta.
$$

The source gates imply that each $m_{ij}$ is a unit modulo $N$.
For the reverse ordered pair the other signed gate applies. Acquire

$$
                    L=\mathrm{lcm}_{3\le i,j\le s}|m_{ij}|.
$$

It is a positive integer coprime to $N$. All its inputs have
$O(n+\log(s+1))$ bits and there are at most $s^2$ of them, so
$L$ has $O(s^2(n+\log(s+1)))$ bits. Integer gcd/lcm operations
acquire it without factoring any input.

One CRT computation now gives a positive $a<NL$ such that

$$
                       a=\delta\pmod N,\qquad a=0\pmod L.
$$

When $L=1$, this is simply the positive canonical lift of $\delta$.
Set

$$
 b_j=aw_j+1,\qquad
 B=\prod_{j=3}^s b_j,\qquad
 C=\prod_{j=3}^s(b_j-a).
$$

The integers $b_j$ are distinct and exceed $a$, so $B,C>0$.
Their residues are $b_j=R_j-R_1$ and
$b_j-a=R_j-R_2$ modulo $N$; hence $a,B,C$ are all units
modulo $N$.

The construction has the stronger exact property

$$
                                  \gcd(B,C)=1.
$$

To prove it, fix $i,j\ge3$ and put
$g=\gcd(b_i,b_j-a)$. Since $b_i=aw_i+1$, $g$ is coprime
to $a$. The difference of the two arguments is $a m_{ij}$, so
$g\mid m_{ij}$. But $m_{ij}\mid L\mid a$, whence
$b_i\equiv1\pmod g$. Thus $g=1$. This holds for every cross
pair, proving the product coprimality.

This simultaneous step is important for the cost. It uses small
public integer expressions determined before $a$ is lifted; it
does not successively impose congruences modulo previously enlarged
coefficients, which could cause exponential growth of their bit
lengths.

## 3. A second CRT supplies two supported divisibilities

Using $\gcd(B,C)=\gcd(C,N)=1$, acquire the positive integer
$T<NC$ satisfying

$$
                TB=-1\pmod C,\qquad
                T=R_1(aB)^{-1}\pmod N.
$$

A modulus $C=1$ is harmless. The residue modulo $N$ is a unit,
so the least nonnegative CRT representative is nonzero. Define

$$
 C_1=aBT,\qquad C_2=C_1+a,\qquad C_j=C_1+b_j\quad(j\ge3).
$$

These are distinct positive integers, with
$C_i\equiv R_i\pmod N$. Every $C_i$ is therefore a unit modulo
$N$. Put

$$
                   D_i=\prod_{j\ne i}(C_j-C_i).
$$

The first two values are

$$
                  D_1=aB,\qquad D_2=-aC.
$$

The first divides $C_1$ by definition. The second divides

$$
                              C_2=a(BT+1)
$$

by the first CRT congruence. Thus both individual supported-coordinate
conditions are proved by the actual acquired integers:

$$
                              D_1\mid C_1,
                              \qquad D_2\mid C_2.
$$

All bit lengths remain polynomial. Specifically, $\log a$ and
$\log b_j$ are $O(s^2(n+\log(s+1)))$, while $B,C,T$ and the
final coefficients have $O(s^3(n+\log(s+1)))$ bits. The CRTs,
inversions, product construction and gcd/lcm arithmetic therefore
have deterministic polynomial bit cost after the paid root source.

## 4. Literal integral representatives and the acquired exponent family

Set $k_i(Y)=Y^2+C_iY-1$, $H=\prod_i k_i$, and
$H_i=\prod_{j\ne i}k_j$. At a root $y_i$ of $k_i$,

$$
                H_i(y_i)=D_i y_i^{s-1},\qquad
                y_i(y_i+C_i)=1.
$$

For $i=1,2$, the literal integer polynomial

$$
        U_i(Y)=1-\frac{C_i}{D_i}
                       H_i(Y)(Y+C_i)^{s-2}
$$

has value $y_i^2$ in component $i$ and one in every other
quadratic component. At $y_i$ the subtracted term is
$C_i y_i^{s-1}y_i^{-(s-2)}=C_i y_i$, so the value is
$1-C_i y_i=y_i^2$. At another component its actual factor in
$H_i$ vanishes. These are the finite interpolation identities
underlying [SupportedExponentInterpolation](supported-exponent-interpolation-formalization.md),
applied after relabeling the chosen base coordinate.

Reduce the inverse-power factor modulo $k_i$ before multiplying
by $H_i$ to obtain a representative of degree at most $2s-1$.
This preserves the selected component's value and all the other
values. All computations are monic integer polynomial divisions.
The resulting coefficient bits and work are polynomial in $s,n$.

In the full integral exponent lattice $\Lambda$, this proves

$$
                              e_1,e_2\in\Lambda.
$$

The common vector $\mathbf1$ also belongs, represented by $Y^2$.
Each coordinate tuple is an integral unit of norm one in
$\mathbb Z[Y]/H$, so its inverse is acquired by the integer
multiplication-matrix adjugate. Consequently, for any supplied
integers $b,\kappa_1,\kappa_2$, the actual family

$$
                          b\mathbf1+\kappa_1e_1+\kappa_2e_2
$$

has an integral interpolant. Binary powers, or direct quadratic
power recurrences followed by the acquired interpolation matrix,
construct it in polynomial work in $s,n$ and the numerical
exponent magnitudes. No full basis of $\Lambda$, least period,
or uniform box sampler is being asserted by this operation.

The helper at zero costs no additional integrality condition:
$H(0)=(-1)^s$, so an integral representative $P$ is replaced by

$$
                     P+(1-P(0))(-1)^sH
$$

to give value one at zero. Its quadratic remainders are unchanged
and its degree is at most $2s$. The ordinary monic completion and
the exact signature-lift selector can then be applied. Everything
uses only public data and coins, so the saved private-root fibers
survive these choices.

For $s=3$, the three acquired directions $\mathbf1,e_1,e_2$
already generate $\mathbb Z^3$. For larger $s$ this theorem
asserts only their generated sublattice, not all coordinate periods
equal to one.

## 5. A complete bounded search over the acquired family

Supply a nonnegative integer numerical cap $E_*$. Enumerate all
$(b,\kappa_1,\kappa_2)\in[-E_*,E_*]^3$, retaining their labels
even if two labels describe the same exponent vector. There are
$(2E_*+1)^3$ labels, and every coordinate of
$e=b\mathbf1+\kappa_1e_1+\kappa_2e_2$ has absolute value at
most $3E_*$. Section 4 constructs its integral representative
$P_e$, normalized to $P_e(0)=1$ and degree at most $2s$, at
polynomial bit cost in $n,s,E_*$.

Set $\widetilde H=YH$. It is monic, squarefree and totally real:
the distinct positive $C_i$ give distinct irreducible real
quadratics, none with root zero. At every root of a quadratic
factor, $P_e$ is the nonzero positive even power $y_i^{2e_i}$,
and its value at zero is one. Thus
$\gcd(\widetilde H,P_e)=1$. Since
$\widetilde H(1)=\prod_i C_i$ is a unit modulo $N$, acquire

$$
 t_e\equiv-1-P_e(1)\widetilde H(1)^{-1}\pmod N.
$$

Every polynomial

$$
 F_{e,t}(Y)=(Y+t)\widetilde H(Y)+P_e(Y),
 \qquad t\equiv t_e\pmod N,
$$

is monic of degree $2s+2$, has constant term one, and satisfies
$F_{e,t}(1)=0\pmod N$. The
[signature-conditioned lift algorithm](signature-conditioned-monic-completion.md)
acquires the complete finite set of such integer $t$ for which
$F_{e,t}$ has no real roots. It counts and uniformly samples this
set exactly, or certifies it empty, in polynomial bit work in the
expanded input. Its integer endpoint and progression calculations
do not impose a guessed height bound on $t$.

Applying that algorithm to every triple has total expected work
polynomial in $n,s,E_*$, including the original source call. The
post-source deterministic construction and exact counts have
polynomial cost; sampling uses the stated expected exact-bit cost.
The total count over all labels has polynomial bit length, so one
may also sample a labeled pair $(e,t)$ uniformly from the entire
retained family by cumulative counts. Duplicate exponent vectors
simply retain their labels. This is a complete search and sampling
operation for this particular bounded three-direction family, not
an enumeration of every element of the integral exponent lattice.

Every retained polynomial has actual global seed units and the
coordinate helper of image one. The latter is non-torsion in
every irreducible component, by the argument below. Consequently
the factor-or-component procedure and the one-helper readout apply
to any retained member. All triple choices, counts and lift choices
are functions of public images and public coins, so they preserve
the private-root law of Section 1. The unresolved source question
is the fixed-input probability that this entire searched family is
nonempty (or that a separately acquired smaller component is
eligible). The local search theorem supplies no positive lower
bound for that probability.

## 6. Limits relevant to the next constructor

The coefficient condition $D_i\mid C_i$ cannot hold at more than
three individual coordinates, even if there are additional
coordinates not satisfying it. Among satisfying coordinates,
two odd $C_i$ are impossible: their even difference would divide
an odd coefficient. Among three satisfying even coefficients,
choose one with smallest positive two-adic valuation $\nu$.
Its two differences with the others both have valuation at least
$\nu$, so $v_2(D_i)\ge2\nu>\nu=v_2(C_i)$, a contradiction.
Other factors of $D_i$ cannot reduce that valuation. Thus there
are at most one odd and two even satisfying coordinates.

This finite restriction concerns individual exponent-one generators;
it does not bound the rank of the full exponent lattice, higher
coordinate periods, common shifts, or other short combinations.
In particular the present construction gives two such generators
at polynomial cost for arbitrary $s$, but does not promise an
iterated construction of every individual generator.

The acquired source changes two inputs used by the earlier
one-supported central obstruction: its relative pattern can have
two exceptions, and its differences are the new simultaneous CRT
lifts rather than the earlier canonical intervals. That obstruction
therefore does not by itself settle this source's signature. The
later [clustered-source proof](two-supported-nonnegative-obstruction.md)
does settle the natural common-shift range: no nonnegative completion
exists there for $s\ge12$, for any integer exceptional increments.

For this one-zero-helper completion, the coordinate helper is again
automatically non-torsion in every component: all $C_i\ge2$ and
each $k_i(\alpha)$ is a global unit, whereas a torsion $\alpha$
would make every conjugate of that unit have absolute value at
least $C_i$. Thus a no-real completion would supply the required
component rank automatically. Acquiring a favorable completion or
an eligible smaller component at a useful rate remains unproved.

The result is a fully paid extra relative exponent direction with
honest private seeds. It is not a recurrence reducing the complete
factoring exponent and does not establish polynomial expected
factoring. Source generation, CRT height, cost and probability claims
here are ordinary mathematics. The finite interpolation identities and
the [cross-coprimality and computed-inverse identities](supported-cross-coprimality-formalization.md)
have their explicitly linked Lean scopes.

## 7. The acquired completion event can be enlarged

The [closed interval algorithm](no-real-completion-interval.md)
now includes every nonnegative completion, rather than only the
strict no-real family. Its endpoints and singletons also have eligible
components: each factor with a real embedding occurs with even
multiplicity. The exact congruent interval and its count retain the
same polynomial expanded cost.

The [critical-component extension](critical-component-completion.md)
acquires every integer parameter where the completion has a repeated
factor, then tests all its actual components. It includes sign-changing
polynomials outside that interval and costs polynomial work for the
whole bounded triple family. The enlarged admission event is a proper
factor, a nonempty acquired nonnegative family, or an eligible full-root
component at one of those critical parameters.

The [clustered-source exclusion](two-supported-nonnegative-obstruction.md)
now removes the entire nonnegative search inside $0\le b\le s+1$
for $s\ge12$, uniformly in both exceptional increments. Thus the
nonnegative alternative in the preceding union is empty throughout
that range. It does not by itself settle the critical search or shifts
outside the range.
The [square obstruction](two-supported-square-obstruction.md)
excludes whole perfect squares at $s\ge6$, for every integer common
shift. The later [component-degree theorem](two-supported-component-degree.md)
proves that every irreducible factor has degree at least $s$.
Consequently every actual completion is squarefree, and the critical
family is empty.

The same theorem supplies a different finite operation: high
coefficients of an actual affine norm remainder determine at most one
rational parameter for reducibility. With even $s\ge6$, its only two
exceptional exponent patterns are proved irreducible for every
parameter, so the selector exhausts every reducible integer completion.
It tests the acquired parameter's integrality, source congruence and
actual components in polynomial expanded work. This replaces the
empty critical branch by a noncritical search. The useful fixed-input
admission rate of this finite search remains to be proved.

The [sparse-pattern theorem](sparse-exponent-irreducibility.md)
now excludes every reducible completion whenever
$s\ge25+4\max(0,-b,b-s-1)$ and $s$ is even. This includes
the entire natural shift range for even $s\ge26$ and every
positive CRT offset. The [offset selector](free-offset-reducibility-selector.md)
remains a paid enlargement outside this band when its compatibility
equations are nonzero. It leaves the public residue obstruction
unchanged. A denser exponent pattern requires a new acquired
certificate, such as the [block compiler](dense-block-exponent-source.md).
