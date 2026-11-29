# The canonical supported source has no no-real completion in its central shift range

The [adaptive supported-exponent source](adaptive-supported-exponent-source.md)
acquires honest private square-root fibers and the integral relative
pattern $(1,0,\ldots,0)$. Its common shifts are inexpensive. For the
specific canonical lifts used there, however, none of the shifts

$$
                         (b+1,b,\ldots,b),\qquad 0\le b\le s+1,
$$

has a no-real-root completion once $s\ge11$. This note proves the
exclusion, including the central shifts left by the earlier necessary
condition. The proof uses explicit polynomial identities and inequalities;
it does not use numerical observations.

This excludes one whole-polynomial signature target for one actual source
and shift range. It does not exclude usable irreducible factors, different
integer lifts, more than one exceptional exponent, or shifts outside the
displayed range. In particular, component extraction can still succeed
when the whole polynomial has real roots. This is not a lower bound for
factoring or for all versions of the integral-exponent construction.

## 1. The exact source and completion under consideration

Let $N\ge35$ and $s\ge11$ be integers. For $2\le i\le s$, take
integers $1\le\delta_i\le N-1$ and put

$$
 a_i=\delta_i+(i-1)N,\qquad
 D=\prod_{i=2}^s a_i,\qquad
 1\le\theta<N,\qquad C=D\theta.
$$

Set $C_1=C$, $C_i=C+a_i$ for $i>1$, and

$$
 k_i(Y)=Y^2+C_iY-1,\qquad
 G(Y)=\prod_{i=2}^s k_i(Y),\qquad H(Y)=k_1(Y)G(Y).
$$

These are precisely the numerical shapes of the source's canonical
positive lifts. The theorem does not need the additional modular unit
conditions used to acquire them; it therefore applies on every successful
source call. In that application $N$ is a distinct odd semiprime after
the factor-three preprocessing, so $N\ge35$.

For each integer $b$ in $[0,s+1]$, let $P_b^*\in\mathbb Z[Y]$ be
the acquired polynomial of degree at most $2s$ with

$$
 P_b^*(0)=1,\qquad
 P_b^*\equiv Y^{2(b+1)}\pmod{k_1},\qquad
 P_b^*\equiv Y^{2b}\pmod{k_i}\quad(i>1).
$$

These conditions determine it uniquely over $\mathbb Q$, and the
supported-source construction proves its integrality. For an arbitrary
integer completion parameter $u$, define

$$
                    F_u(Y)=(Y+u)YH(Y)+P_b^*(Y).
$$

It is monic of degree $2s+2$ and has constant term one. The claimed
conclusion is that $F_u$ always has a real root. No restriction on
$u$ modulo $N$ is required for this exclusion.

## 2. Reduction to the finitely many central offsets

The central-shift lemma in the
[source note](adaptive-supported-exponent-source.md#6-only-central-common-shifts-can-meet-this-whole-signature-target)
already proves that a no-real completion in $0\le b\le s+1$
must satisfy

$$
                              s-3<2b<s+5.
$$

Its hypotheses hold because $C_i\ge C\ge N^{s-1}\ge s$.
For clarity, the lower-end proof writes $F-Y^{2b}=GQ$, where $Q$
is a monic quartic when $2b\le s-3$. At $Y=-C_i$, the signs of
$G$ alternate and

$$
 |G(-C_i)|\ge(C_i-1)^{s-2}
       \ge C_i^{s-3}(C_i-s+2)>C_i^{2b}.
$$

Positivity of $F$ would force weakly alternating signs of the integer
$Q(-C_i)$. The $s-2$ intervening closed intervals then require at
least $(s-2)/2>4$ distinct zeros of a quartic. The upper-end argument
applies this result to $Y^{2s+2}F(-1/Y)$, whose exponents are
$s+1-e_i$. That reciprocal step is a signature argument only; it does
not preserve the modular evaluation at one.

It remains to treat the central offsets. Put

$$
                              r=2b-s+2.
$$

For even $s$ the possibilities are $r=0,2,4,6$, and for odd $s$
they are $r=1,3,5$. Also $b\ge1$ and $2b<2s+1$ throughout this
remaining range.

## 3. The actual quartic quotient at the negative test points

In $\mathbb Z[y]/(y^2+Cy-1)$ write $y^r=A-By$. The needed
coefficients follow by multiplying by $y$ and using $y^2=1-Cy$:

| $r$ | $A$ | $B$ |
|---|---|---|
| $0$ | $1$ | $0$ |
| $1$ | $0$ | $-1$ |
| $2$ | $1$ | $C$ |
| $3$ | $-C$ | $-(1+C^2)$ |
| $4$ | $1+C^2$ | $2C+C^3$ |
| $5$ | $-(2C+C^3)$ | $-(1+3C^2+C^4)$ |
| $6$ | $1+3C^2+C^4$ | $3C+4C^3+C^5$ |

Since $G(y)=Dy^{s-1}$ at a root of $k_1$, the polynomial
$Y^{2b}+G(-\theta A+\theta BY)$ has the desired quadratic
remainders. Adjusting its value at zero gives the exact formula

$$
 \begin{split}
 c&=(-1)^s-\theta A,\\
 P_b^*&=Y^{2b}+G(-\theta A+\theta BY+c k_1),\\
 F_u&=Y^{2b}+G Q_u,\\
 Q_u(Y)&=k_1(Y)(Y^2+uY+c)-\theta A+\theta BY.
 \end{split}
$$

For example, the base-component correction is
$-D\theta y^{s-1+r}=-Cy^{2b+1}$, so its sum with $y^{2b}$
is $y^{2b+2}$. The constant term after the displayed adjustment is
one. Degrees are below the required interpolation bound, proving
the formula for the actual $P_b^*$ by uniqueness.

For $i>1$ set $t_i=C+a_i=C_i$ and $K_i=t_i a_i-1>0$. Direct
substitution into this literal quartic gives

$$
 \begin{split}
 Q_u(-t_i)&=t_iK_i(v_i-u),\\
 v_i&=t_i+\frac{(-1)^s}{t_i}
                      -\theta\frac{Aa_i+B}{t_i a_i-1},\\
 \varepsilon_i&=\frac{t_i^{2b-1}}{K_i|G(-t_i)|}>0.
 \end{split}
$$

The sign of $G(-t_i)$ is $(-1)^{s-i+1}$. If $F_u$ had no real
roots, monicity and even degree would make it strictly positive
everywhere. At these test points that would require

$$
 \begin{cases}
 u>v_i-\varepsilon_i,&G(-t_i)<0,\\
 u<v_i+\varepsilon_i,&G(-t_i)>0.
 \end{cases}
$$

We show that one adjacent pair of these bounds is inconsistent.

## 4. Uniform error bounds from the canonical spacing

The source has

$$
 N<a_i<sN,\qquad a_{i+1}-a_i\ge2.
$$

Nonadjacent offsets differ by at least $N$. Thus, with
$E_i=\prod_{j>1,\,j\ne i}|a_i-a_j|$,

$$
                              E_i\ge4N^{s-4}.
$$

An interior index has at most two adjacent neighbors, each contributing
at least two, and at least $s-4$ nonadjacent neighbors. An endpoint
has only one adjacent neighbor and gives the stronger bound
$2N^{s-3}\ge4N^{s-4}$.

Also

$$
             C\ge N^{s-1}>16s^2N^2,\qquad C<t_i<2C.
$$

The strict inequality follows from $N^{s-3}>16s^2$. At $s=11$,
$N^8\ge35^8>2^{40}>16\cdot11^2$; increasing $s$ multiplies
the left side by at least $35$ and the square factor by less than
$(12/11)^2$.

Each nonself factor in $G(-t_i)$ has magnitude
$|t_i(a_i-a_j)-1|\ge t_i|a_i-a_j|/2$, and
$K_i\ge t_i a_i/2$. There are $s-2$ nonself factors. Therefore

$$
              \varepsilon_i
                  \le\frac{2^{s-1}t_i^{r-2}}{a_iE_i}.
$$

For $r\le2$ this gives

$$
                        \varepsilon_i\le(2/N)^{s-3}.
$$

For $3\le r\le6$, using $t_i<2C$ gives

$$
                   \varepsilon_i
                       \le\frac{2^{s+r-5}C^{r-2}}{N^{s-3}}.
$$

These inequalities hold for every relevant index, uniformly in the
source residues and in $\theta$.

## 5. The neighboring critical centers are farther apart

For real $a\in[a_2,a_s]$, put $t=C+a$ and define

$$
             v(a)=t+\frac{(-1)^s}{t}
                         -\theta\frac{Aa+B}{ta-1}.
$$

Differentiation of this specific rational function gives

$$
 v'(a)=1-\frac{(-1)^s}{t^2}
           +\theta\frac{A(a^2+1)+B(t+a)}{(ta-1)^2}.
$$

For even $s$ and $r=0,2$, both $A,B$ are nonnegative, so
$v'(a)>1/2$. For odd $s$ and $r=1$, $A=0,B=-1$ and

$$
        v'(a)\ge1-\frac{8\theta}{ta^2}
                       \ge1-\frac8{a^2}>\frac12.
$$

Here $ta-1\ge ta/2$, $t+a\le2t$, and $\theta\le C\le t$.
Thus these three cases are strictly increasing.

For even $s$ and $r=4,6$, the table gives $B\ge C^{r-1}$.
Since $(ta-1)^2\le t^2a^2$, the positive last term implies

$$
                      v'(a)\ge
                            \frac{\theta C^{r-2}}{2s^2N^2}.
$$

For odd $s$ and $r=3,5$, both $A,B$ are negative and
$|B|\ge C^{r-1}$. In this case

$$
 \begin{split}
 v'(a)&\le2-\frac{\theta C^{r-2}}{2s^2N^2}\\
       &\le-\frac{\theta C^{r-2}}{4s^2N^2}.
 \end{split}
$$

The last inequality uses $C>16s^2N^2$, $\theta\ge1$ and
$r\ge3$. Thus these two cases are strictly decreasing.

In an increasing case, use indices $s-1,s$. Their signs are respectively
positive and negative, so positivity requires

$$
                      v_s-\varepsilon_s<u
                              <v_{s-1}+\varepsilon_{s-1}.
$$

In a decreasing case, use indices $s-2,s-1$, whose signs are
negative and positive. Then positivity requires

$$
                   v_{s-2}-\varepsilon_{s-2}<u
                              <v_{s-1}+\varepsilon_{s-1}.
$$

For the low cases $r\le2$, the selected neighboring $v$ values
differ by more than one, while their error sum is at most
$2(2/N)^{s-3}<1$. These requirements contradict each other.

For the high cases $3\le r\le6$, the selected gap has magnitude
at least $\theta C^{r-2}/(2s^2N^2)$, because adjacent offsets
differ by at least two. The ratio of the error sum to this gap is
at most

$$
 \frac{2^{s+r-3}s^2}{\theta N^{s-5}}
        \le\frac{2^{s+3}s^2}{N^{s-5}}<1.
$$

For the final strict inequality, at $s=11$ its numerator is less
than $2^{21}$ and its denominator is greater than $2^{30}$.
Increasing $s$ multiplies the ratio by
$2((s+1)/s)^2/N<3/35$. It therefore stays below one for all
the stated inputs. The required lower bound on $u$ is again larger
than its required upper bound.

Every central case is impossible. Together with Section 2, this proves
that no integer completion parameter works for any $0\le b\le s+1$
in this canonical relative-pattern source.

## 6. Consequence for the arithmetic route

The source still proves useful positive acquisition statements: genuine
private-root fibers, polynomial-bit coefficient lifts, integral supported
directions and common shifts, and an automatically non-torsion coordinate
helper. None of those statements is revoked by this signature result.

What fails is the specific strategy of obtaining a no-real polynomial
from these canonical lifts and this bounded range of common shifts.
Its exact signature-conditioned family is empty, rather than merely
having an unproved admission rate. Repeating that strategy or reducing
its local computation cost cannot supply a whole-algorithm bootstrap.

A next constructor must change at least one condition used here, or
acquire an eligible smaller component instead. Concrete possibilities
include a different lift geometry, more than one exceptional exponent,
or a shift outside the analyzed range. This note does not prove that
any of them has useful admission. In particular the actual component
criterion $d_j+r_j\le2s+2$ with the one non-torsion helper can still
hold even though the whole polynomial has real roots. The obstruction
does not test or rule out that component route.

All conclusions here are ordinary proofs. No new finite formalization,
source probability lower bound, or complete factoring bound is claimed.
