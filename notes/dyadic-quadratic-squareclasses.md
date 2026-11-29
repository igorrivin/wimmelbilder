# Dyadic square classes of the normalized quadratic units

In the Eisenstein completion at two, the local square class of
$q_C(\alpha)/(\alpha+N)^2$, for even $C$, depends only on $C\bmod4$.
Thus products of two such units with congruent coefficients are
local squares. With no helpers, the converse also holds for these
pair products.

These are actual local implications, proved below by a convergent
Newton construction. They do not acquire a global square root or
prove that a square belongs to the actually generated unit group
used by the [catalogue square-correction reader](catalogue-square-correction.md).
The proof does not require the old canonical $2N$ coefficient blocks.

## 1. The actual local field and its units

Use the normalized anchored family

$$
 \begin{gathered}
 q_C(Y)=Y^2+CY-1,\qquad L_0(Y)=Y+N,\\
 H(Y)=\prod_{i=1}^s q_{C_i}(Y),\qquad
 J(Y)=\prod_{j=1}^h\bigl(Y+N(2j+1)\bigr),\\
 F(Y)=2+L_0(Y)^2J(Y)H(Y)(Y+t),\qquad d=2s+h+3,
 \end{gathered}
$$

where $s\ge1$, $h\ge0$, $N,t$ are odd and every $C_i$ is even.
For the source application, the integer choices also satisfy its
public modular-root condition and unit-image guards.
Neither positive coefficient lifts nor their canonical size
intervals are needed for the local theorem.

After $Y=X-N$, the polynomial is monic of degree $d$, reduces
to $X^d$ modulo two, and has constant term exactly two.
It is Eisenstein at two. Consequently

$$
                     L=\mathbb Q_2[\alpha],\qquad
                     \pi=\alpha+N
$$

is a totally ramified degree-$d$ extension, with residue field
$\mathbb F_2$. Normalize its valuation by
$v(\pi)=1$, so $v(2)=d$. The field is complete. In particular,
$\alpha=\pi-N$ is a unit.

Put $A=J(\alpha)H(\alpha)(\alpha+t)$. The actual root equation is
$\pi^2A=-2$, giving $v(A)=d-2$. For every even integer $C$, define

$$
 D_C=\frac{q_C(\alpha)-\pi^2}{2},\qquad
 U_C=1-D_CA=\frac{q_C(\alpha)}{\pi^2}.
$$

The polynomial defining $D_C$ has integer coefficients, so
$v(D_C)\ge0$. Therefore

$$
                         v(U_C-1)\ge d-2,\qquad v(U_C)=0.
$$

This holds locally for every even $C$, whether or not it is in
the global norm catalogue. Original seed units and acquired
catalogue units are particular instances. No maximal-order
algorithm is needed for these identities or valuation bounds.

For any integer $a$, the element

$$
                         V_a=1+\frac{2a}{\pi}
$$

is also a local unit, since $v(2a/\pi)\ge d-1$.
The original helpers satisfy $W_j=V_{Nj}$.

## 2. The precise local square criterion used here

If a unit $u$ satisfies

$$
                              v(u-1)>2d,
$$

then it is a square in $L$. Here is a direct proof.
Start with $x_0=1$ and define

$$
                 x_{n+1}=x_n-\frac{x_n^2-u}{2x_n}.
$$

Writing $e_n=x_n^2-u$ and $m_n=v(e_n)$, induction gives
$v(x_n)=0$ and

$$
 e_{n+1}=\frac{e_n^2}{4x_n^2},\qquad
 m_{n+1}=2m_n-2d,\qquad
 v(x_{n+1}-x_n)=m_n-d.
$$

Indeed $m_0>2d$, so the correction has positive valuation and
preserves the unit condition. Explicitly,
$m_n=2d+2^n(m_0-2d)$ tends to infinity.
The sequence is Cauchy and converges to a unit $x$ with $x^2=u$.
If any error is zero, the construction has already finished.

We will also use the converse obstruction at odd depth:
if $v(u-1)$ is odd and strictly less than $2d$, then $u$ is
not a square. If $u=x^2$ were a square unit, the residue field
$\mathbb F_2$ would give $x=1+z$ with $v(z)=r\ge1$.
For $r<d$,

$$
                         v(2z+z^2)=2r,
$$

which is even. For $r>d$ the valuation is $d+r>2d$,
and for $r=d$ it is at least $2d$. None gives the stated
odd valuation. The case $z=0$ gives $u=1$ and is separate.

These arguments concern existence in the complete local field.
They are not a promise of an exact square root in the global
number field or in a specified finitely generated subgroup.

## 3. Period four for the quadratic classes

Let $C'=C+4k$, with $C$ even and $k\in\mathbb Z$. Then

$$
               \frac{U_{C'}}{U_C}
                 =1+\frac{4k\alpha}{\pi^2U_C}.
$$

Compare this with the square of the actual local unit
$v_k=1+2k/\pi$. Their difference is exactly

$$
 \frac{U_{C'}}{U_C}-v_k^2
   =\frac4{\pi^2}
       \left[k\left(\frac{\alpha}{U_C}-\pi-1\right)
                       +k-k^2\right].
$$

Since $U_C-1$ has valuation at least $d-2$,

$$
 \frac{\alpha}{U_C}-\pi-1
       =\left(\frac{\alpha}{U_C}-\alpha\right)-(N+1)
$$

also has valuation at least $d-2$. Moreover $k-k^2$ is even.
The bracket therefore has valuation at least $d-2$, and

$$
                v\left(\frac{U_{C'}}{U_C}-v_k^2\right)
                           \ge3d-4>2d
$$

because $d\ge5$. Division by the square unit $v_k^2$ does not
change this lower bound. Section 2 gives a square root of the
resulting quotient, and multiplication by $v_k$ proves

$$
              C'\equiv C\pmod4
              \quad\Longrightarrow\quad
              U_{C'}/U_C\in L^{\times2}.
$$

It follows also that $U_{C'}U_C$ is a local square.
There are at most two quadratic local square classes, represented
by $C=0$ and $C=2$.

If $d$ is odd, these two classes are distinct. For
$C'=C+2k$ with odd $k$,

$$
            \frac{U_{C'}}{U_C}
                 =1+\frac{2k\alpha}{\pi^2U_C}
$$

differs from one at exact valuation $d-2$, an odd number
less than $2d$. Section 2 excludes a local square.
In particular, when $h=0$ and hence $d=2s+3$ is odd,

$$
                   U_CU_{C'}\in L^{\times2}
                     \quad\Longleftrightarrow\quad
                   C\equiv C'\pmod4.
$$

This equivalence concerns pair products, not the square class
of an individual unit.

The cleared square-approximation identity, its error bracket and
the Newton residual are [checked in Lean](normalized-square-candidates-formalization.md).
The valuation estimates, completeness and local square-class conclusions
remain ordinary proofs.

## 4. Helper classes and the limited local obstruction

For integers $a,b$ with $a\equiv b\pmod4$,

$$
                    \frac{V_a}{V_b}
                       =1+\frac{2(a-b)}{\pi+2b}.
$$

The denominator has valuation one. The difference from one
has valuation at least $3d-1>2d$, so this ratio is a local
square. Thus helper classes depend only on $j\bmod4$.
Also, whenever $ab$ is even,

$$
                   \frac{V_aV_b}{V_{a+b}}
                       =1+\frac{4ab}{\pi^2V_{a+b}}
$$

is a local square, by its valuation at least $3d-2$.

There is an exact connection to the quadratic class $U_0$:

$$
 U_0=V_{-(N+1)/2}V_{-(N-1)/2}.
$$

The two indices are consecutive, so their product is even.
Consequently $[U_0]=[V_{-N}]$ in $L^\times/L^{\times2}$.
Period four and the preceding product identity give

$$
                         [U_0]=[W_1W_2]
$$

whenever these two helpers are supplied.
Thus, for $h\ge2$, the images of all seed units in

$$
                L^\times/
                \bigl(L^{\times2}\langle W_1,\ldots,W_h\rangle\bigr)
$$

span at most one binary direction. The kernel from the $s$
seed parity coordinates has dimension at least $s-1$.
This is a limitation of the ambient local obstruction; it is
not a positive lower bound for the global square-correction
space $\mathcal V$.

When $h\ge2$ is even, $d$ is odd. The possible nonzero local
direction is exactly the parity of the number of selected
$C_i\equiv2\pmod4$. To see that helpers cannot kill this
direction, each helper product differs from one at valuation
at least $d-1$, whereas $U_2/U_0$ differs at exact odd
valuation $d-2$. Multiplying by a helper product preserves
that leading valuation, so Section 2 still excludes a square.

## 5. Paid residue control and the remaining global question

All local implications above are certified by literal identities
and integer residue tests. Their application has polynomial bit
cost in the supplied source; it requires no enumeration of a
local unit group and no numerical approximation to an embedding.
The convergent Newton argument proves local existence, without
adding an ambient square-root oracle to the global algorithm.

The original public images can be preserved while forcing this
local pair test to pass. For each exposed unit square $R_i$,
acquire the unique multiple $c_i$ of four in $[0,4N)$ satisfying
$c_i\equiv R_i\pmod N$, and set

$$
                             C_i=c_i+4N(i-1).
$$

The CRT acquisition is polynomial and uses $\gcd(4,N)=1$,
without factoring $N$. Every $C_i$ is positive, is divisible
by four, and adjacent coefficients differ by at least eight.
Their bit lengths are $O(\log N+\log(s+1))$.
The same public formula for the odd completion parameter $t$
preserves $F(1)\equiv0\pmod N$; the shifted Eisenstein proof
and all literal normalized-unit inverses remain valid.
All choices use public images only, so the saved original
square roots retain their complete conditional fibers.

Every pair product in this modified source passes the dyadic
square test deterministically. This does not establish a global
square or membership in the square of the acquired group $G$.
Real signs, global square existence, a legal specialization of
an acquired global root, and any resulting useful relation or
factor probability remain separate questions. In particular,
no canonical independence or signature theorem is transferred
to these changed lifts without its own proof.
