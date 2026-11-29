# Acquiring the point pair before planting two values

The [two-value coefficient sampler](planted-two-smooth-values.md)
has an additional arithmetic input: two rationally eligible points
whose determinant has a prescribed smooth part. This note isolates
that input in the actual internal-parent source. Its integer fibers
are explicit and inexpensive. The required joint smoothness count
does not follow from the existing one-point counts.

The [divisor-block kernel](divisor-block-modular-kernel.md) already
acquires a reversible rational-point transition and proves that small
multiplicative refreshes cannot move between distinct eligible points.
We do not claim a new mixing theorem. The extra condition here is a
known smooth determinant suitable for simultaneous coefficient
conditioning.

## 1. The actual internal-parent domain

Fix a rational environment $g=(r,Q)$ and an admissible active parent
$(\ell,s)$ in one of the retained source boxes. Write

$$
 \frac{3M}{4}<Q\le M,\qquad \frac M2<r\le\frac{3M}{4},
 \qquad B\le y<\ell\le Y,\qquad V=Y^6,
$$

where $Q,\ell$ are primes, $\ell\nmid NQ$, and
$r-Qs\not\equiv0\pmod\ell$. Use the actual finite guards
$V\ge4$ and $3V/4<Q$. A point in the rationally eligible set
$\mathcal A=\mathcal A_{\ell,s}(g)$ satisfies

$$
 \frac V2<b\le\frac{3V}{4},\qquad
 t=rb-Qa\in[MV/16,MV/8]\cap\mathcal S_B,
$$

$$
 P^-(b)>B,\qquad a\equiv sb\pmod\ell.
$$

Here $\mathcal S_B$ is the set of positive $B$-smooth integers.
The usual checks give $0<a<b$, $a\le2V/3$,
$\gcd(a,b)=1$ and $\ell\nmid b$. For example,
$\gcd(t,b)=1$ follows from smoothness and roughness; since
$b<Q$, it implies primitivity. The admissible parent congruence
then implies $\ell\nmid b$. The complete factorizations of
accepted $t$ are retained.

All statements below concern this actual set, not arbitrary uniform
integer points. Its count and paid acquisition are those of source
Proposition B.1, as used in the
[rational modular-window analysis](smooth-value-modular-window.md).

For two points put

$$
 D=a_1b_2-a_2b_1,\qquad \Delta=|D|.
$$

Their common root congruence gives $\ell\mid\Delta$.
The internal two-value sampler accepts the determinant input

$$
               \Delta=\ell\delta,\qquad
               \delta\in\mathcal S_y\cap(2\mathbb Z+1).
$$

Because $\ell>y$, this also gives $v_\ell(\Delta)=1$.
It is precisely the condition making its planted values
$F(P_i)=\Delta z_i$ have $F(P_i)/\ell=\delta z_i$
$y$-smooth. No assertion that the full values are smooth is made.

## 2. One determinant gives at most one second point

Fix $P_1=(a_1,b_1)\in\mathcal A$ and an oriented nonzero
determinant $D$. Since $\gcd(a_1,b_1)=1$, acquire the residue

$$
              b_2\equiv a_1^{-1}D\pmod{b_1}.
$$

For every representative in that class, the only possible point and
rational numerator are

$$
 a_2=\frac{a_1b_2-D}{b_1},\qquad
 t_2=\frac{t_1b_2+QD}{b_1},\qquad t_1=rb_1-Qa_1.
$$

Both divisions are exact. Conversely these equations give precisely
all integer points with determinant $D$. If $\ell\mid D$, the
parent-root congruence for $P_2$ follows from that of $P_1$, since
$b_1$ is a unit modulo $\ell$.

The source denominator interval has length $V/4<b_1$.
It therefore contains at most one such representative. It can be
found by one modular reduction and an endpoint check. In particular,
set $L=\lfloor V/2\rfloor+1$, let $z$ be the computed residue,
and put

$$
                  b_2=L+((z-L)\bmod b_1).
$$

Discard it if $b_2>\lfloor3V/4\rfloor$. The remaining geometric
conditions are exact linear inequalities in $b_2$, including

$$
       b_1MV/16\le t_1b_2+QD\le b_1MV/8.
$$

The separation condition is the integer comparison
$128\Delta\ge b_1b_2$. Rational eligibility still requires that
the resulting $t_2$ be $B$-smooth and that $b_2$ be $B$-rough.
These are genuine additional tests. A sampled smooth $\delta$
does not settle them.

Thus the fixed-point determinant fiber has multiplicity zero or one,
with a polynomial-time geometric decoder. If different boxes are
used, the same formula gives a finite arithmetic progression of
denominators; its linear bounds and cardinality can still be computed
exactly. That observation supplies no conditional smoothness estimate.

## 3. A restriction on shared numerator factors

Suppose both decoded points are eligible and $\Delta=\ell\delta$.
Let $c=\gcd(t_1,t_2)$, and write $t_1=cu$, $t_2=cv$.
The literal identity

$$
                    QD=t_2b_1-t_1b_2
$$

shows that $c\mid Q\ell\delta$. Every prime of $c$ is at most
$B$, whereas $Q,\ell>B$. Therefore

$$
                              c\mid\delta.
$$

Since $a_i\le2V/3$ and $b_i\le3V/4$, one has
$\Delta\le V^2/2$. Consequently

$$
 c\le\frac{V^2}{2\ell},\qquad
               u,v\ge\frac{M\ell}{8V}.
$$

This is a restriction on actual eligible pairs, not a runtime lower
bound. It explains why copying one smooth numerator, or altering it
by only small reduced factors, cannot provide these separated pairs.
The earlier modular-window proof gives the stronger related statement
$\max(u,v)\ge4Q\ell/(3V)$ for every distinct eligible pair.
Large divisor-block moves remain possible; their arithmetic acceptance
or mixing has not been proved faster by this observation.

## 4. The determinant is numerically smaller, but its law matters

The required separation and the denominator bounds imply

$$
 \frac{V^2}{512\ell}<\delta\le\frac{V^2}{2\ell}.
$$

Thus candidate determinants lie in an explicitly bounded-ratio interval.
The retained cutoff recurrence is

$$
 e_{i+1}=\max\left\{e_B,
          \left\lceil\frac{e_i+2dm_b}{q_*}\right\rceil\right\},
 \qquad q_*=4097,\qquad Y=2^{e_i},\quad y=2^{e_{i+1}}.
$$

It gives $\log Y/\log y\le q_*$ exactly, including the bottom
transition. In particular

$$
                \frac{\log\delta}{\log y}\le12q_*.
$$

Hence the smoothness parameter of an unrestricted integer in this
interval is bounded independently of the input length. The usual
fixed-parameter smooth-number estimate gives a positive constant
marginal density, also after requiring oddness. This is a statement
about unweighted integers. It is not a statement about determinants
of eligible point pairs.

If only a candidate smooth $\delta$ is required, the existing
[factored-integer construction](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf)
can be sampled in the full interval up to its upper endpoint and
rejected outside the stated interval or unless odd and $y$-smooth.
The bounded endpoint ratio and fixed smoothness parameter give
polynomial expected bit work for this marginal for all sufficiently
large retained inputs; excluded small operands remain subject to the
existing finite backup. It supplies its
factorization, but leaves the tests in Section 2.

Alternatively, after acquiring two eligible points, their quotient
$\delta=\Delta/\ell$ is an explicit smaller integer. Its bit length
is $O(\log V)=O(\log N/d)$ at every retained level. The existing
complete factorer therefore tests and factors it in

$$
 \exp\!\left(O\bigl((\log N)^{2/9}
                              (\log\log N)^{7/9}\bigr)\right)
                         =\exp(o(\Lambda))
$$

expected work, where
$\Lambda=(\log N)^{1/3}(\log\log N)^{2/3}$.
This is a charged recursive computation on a smaller operand;
no polynomial-time general factorization algorithm is assumed.
A proper gcd with $N$ remains a successful factor exit.

## 5. The missing count is a specific weighted determinant count

Define the actual finite count

$$
 J(g,\ell,s)=
 \sum_{P_1,P_2\in\mathcal A}
 \mathbf1_{\{128\Delta\ge b_1b_2\}}
 \mathbf1_{\{\Delta/\ell\in\mathcal S_y\cap(2\mathbb Z+1)\}}.
$$

Pairs with zero determinant contribute zero. When $\mathcal A$ is
nonempty, independent exact uniform draws from it, followed by the paid determinant
test, succeed with probability exactly $J/|\mathcal A|^2$.
This identity makes no independence assertion about the numerator,
denominator and determinant predicates. A useful lower bound for
this ratio must be proved for the reached public environment and
label, or for a fully specified averaged proposal law with its
complete costs. The constant marginal density in Section 4 does
not establish such a bound.

For example, a uniform inverse-polynomial lower bound on this ratio
would retain the old rational-eligibility exponential scale: two
eligible-point draws cost the sum of their expected costs, and the
additional determinant factorization is subleading. This is a
precise unproved arithmetic criterion, not a newly acquired rate.
The source's interval-cell estimates control location and thin
determinant strips, but not this smooth-determinant indicator.

Known linear-forms results do not directly fill this gap.
[Lachand, Theorem 1.1](https://arxiv.org/pdf/1609.08872)
has fixed coefficient bounds and bounded smoothness parameters.
[Matthiesen--Wang, Theorem 1.3](https://arxiv.org/pdf/2211.16892)
requires a density at least the reciprocal of an iterated logarithm
for its linear-system counting application and has fixed-system
asymptotic errors. Here the two rational numerators have a growing
$B$-smoothness parameter of order $d$, and coefficients such as
$Q,r$ grow with the input. Fixing $P_1$ makes the determinant linear
but retains those changing coefficients and the lattice restriction;
averaging both points leaves a bilinear determinant. These scope
differences prevent a direct substitution of either theorem. They
are not an impossibility theorem for another estimate or sampler.

All the decoders and tests above use public points, public factor
lists and fresh public coins. If point acquisition depends on saved
private roots only through their square images, these operations
preserve their full conditional fibers. No private-root freshness,
point-pair density, new common-pool law or complete complexity
improvement is inferred.
