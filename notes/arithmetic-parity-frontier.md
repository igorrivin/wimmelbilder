# The arithmetic frontier after odd-factor elimination

Oddness and the pinned product do permit exact elimination before any
tensor-basis search. They determine one factor's low bits from the other
factor's low bits. The resulting reciprocal function has a public sparse
arithmetic representation of subexponential size. Its remaining
upper-bit tests involve carries, so this representation does not yet
give a polynomial count evaluator.

This note gives ordinary proofs and explicit algorithms. It adds no
Lean theorem, numerical factoring claim, or new experiment suite. The
target count and its parsimonious circuit are those in
[precision-two-counting-target](precision-two-counting-target.md).
The fixed-layout gauge and single-fusion exclusions in
[affine-gauge-compiler](affine-gauge-compiler.md) remain local statements;
they do not exclude the eliminations considered here.

## 1. An exact reciprocal-interval form of the factor count

Let \(N\) be odd of bit length \(n\). A proper factor pair \(de=N\)
has bit lengths \(\alpha,\beta\ge2\) with
\[
                         \alpha+\beta\in\{n,n+1\}.

\]

Equation (1).
For each of these \(O(n)\) length pairs, put \(m=\alpha+\beta\).
For every odd candidate \(d\in[2^{\alpha-1},2^\alpha)\), define
\[
 Q_N(d)=[N d^{-1}]_{2^m}\in[0,2^m).
\]
Then
\[
 de=N,\quad 2^{\beta-1}\le e<2^\beta
 \quad\Longleftrightarrow\quad
             2^{\beta-1}\le Q_N(d)<2^\beta,\quad e=Q_N(d).

\]

Equation (2).
Indeed, both \(de\) and \(N\) lie strictly between zero and \(2^m\).
Their congruence modulo \(2^m\) is therefore their equality.
No final overflow test is missing from (2).

A prefix of the first factor either excludes a length class or fixes
some bits in it. Write the remaining candidates as
\[
 d=a+\sum_{j\in J}2^j x_j,\qquad x_j\in\{0,1\},

\]

Equation (3).
where \(a\) contains the fixed bits, including the low bit one and the
leading bit one. All positions in \(J\subseteq\{1,\ldots,\alpha-2\}\)
are zero in \(a\). Thus the length-class contribution to the original
prefix count is exactly
\[
 \sum_{x\in\{0,1\}^J}
 \left[
 2^{\beta-1}\le
 \left[N\left(a+\sum_{j\in J}2^j x_j\right)^{-1}\right]_{2^m}
 <2^\beta
 \right].

\]

Equation (4).
All parameters in this formula are public. Summing the length classes
counts each ordered pair once.

## 2. Triangular elimination and its actual state

For \(k\ge1\), let \(a_k,b_k\) be odd \(k\)-bit residues satisfying
\(a_kb_k\equiv N\pmod{2^k}\), and let
\[
 N_k=[N]_{2^k},\qquad
 c_k=\frac{a_kb_k-N_k}{2^k}.
\]
Here \(c_k\) is a nonnegative integer less than \(2^k\).
If the next bit of the first factor is \(x\) and the next bit of \(N\)
is \(\nu_k\), the next bit of the second factor is uniquely
\[
 y=\nu_k\mathbin\oplus x\mathbin\oplus(c_k\bmod2).

\]

Equation (5).
The exact update is
\[
 \begin{aligned}
 a_{k+1}&=a_k+2^k x,& b_{k+1}&=b_k+2^k y,\\
 c_{k+1}&=
 \frac{c_k+x b_k+y a_k-\nu_k}{2}+2^{k-1}xy.
 \end{aligned}

\]

Equation (6).
The numerator is even by (5). Expanding \(a_{k+1}b_{k+1}\)
proves (6).

Consequently the low-\(k\)-bit congruence, with no higher constraints,
has exactly \(2^{k-1}\) solutions: each odd \(a_k\) has one \(b_k\).
Semiprimality does not reduce this intermediate number. Formula (6)
also shows why retaining only \(c_k\bmod2\) is not an exact transfer
state: the next carry depends on \(a_k,b_k\) and the full carry.
This is a limitation of that proposed state, not of other elimination
representations.

Some public linear consequences can nevertheless be extracted
immediately. Put \(d_0=e_0=N_0=1\), and write \(\nu_i\) for the
remaining bits of \(N\). In \(\mathbb F_2\),
\[
 \begin{aligned}
 e_1&=\nu_1+d_1,\\
 e_2&=\nu_2+d_2,\\
 e_3&=\nu_3+d_3+(1+\nu_1+\nu_2)(d_1+d_2).
 \end{aligned}

\]

Equation (7).
These follow by the first three multiplication-column carry equations.
Thus the first four output bits, counting the fixed bit zero, are affine
functions of the first factor's bits for every odd \(N\).

This does not persist for all later bits. If \(N\equiv1\pmod{32}\),
direct geometric expansion and Boolean reduction give the arithmetic
identity
\[
 Q_N(d)\equiv
 1+10d_1+12d_2+24d_3+16d_4\pmod{32}.

\]

Equation (8).
Despite its arithmetic linearity, its fourth-indexed Boolean bit is
\[
       e_4=d_4+d_3+d_1d_2+d_1d_3+d_2d_3.

\]

Equation (9).
The nonlinear terms come from carries in the sum in (8).
For example, \(N=65\) is a distinct semiprime in this congruence
class. Equations (8)–(9) describe the entire low-bit reciprocal
function, not the already restricted pair of its proper factors.

## 3. A public weighted-degree compression of the reciprocal

Work in the actual ring \(R=\mathbb Z/2^m\mathbb Z\).
For odd \(a,N\), the function in (4) has a unique multilinear
polynomial representation
\[
 Q(x)=\sum_{S\subseteq J} c_S\prod_{j\in S}x_j.

\]

Equation (10).
Uniqueness follows from finite-difference inversion on the Boolean
cube, which is valid over any coefficient ring. Define
\(w(S)=\sum_{j\in S}j\) and \(d=|S|\). Then
\[
                 c_S\in 2^{\,w(S)+v_2(d!)}R.

\]

Equation (11).
In particular \(c_S=0\) whenever \(w(S)\ge m\).

To prove this, put \(z=\sum_{j\in J}2^j x_j\). Since \(z\) is even,
\[
 N(a+z)^{-1}
 =N a^{-1}\sum_{t=0}^{m-1}(-a^{-1}z)^t\pmod{2^m}.

\]

Equation (12).
Reduce \(x_j^r=x_j\) for positive \(r\).
A term contributing to \(c_S\) has positive multiplicities
\(r_j\), total \(t=d+h\), and multinomial coefficient
\(t!/\prod r_j!\). Its power-of-two weight is at least
\(w(S)+h\), whereas
\[
 v_2(t!/\textstyle\prod r_j!)
 \ge v_2(d!)-\sum_j(r_j-1)=v_2(d!)-h.

\]

Equation (13).
Here \(v_2(r!)\le r-1\) for \(r\ge1\), and \(t!\) is a multiple of
\(d!\). Every contributing term satisfies (11), so does their sum.

This gives a concrete compression, with explicit acquisition cost.
For any real \(t>0\),
\[
 \#\{S:w(S)<m\}
 \le e^{tm}\prod_{j\ge1}(1+e^{-tj})
 \le \exp(tm+1/t).

\]

Equation (14).
The last step uses
\(\log(1+x)\le x\) and
\(\sum_{j\ge1}e^{-tj}=1/(e^t-1)\le1/t\).
Taking \(t=m^{-1/2}\) bounds the number of terms by \(e^{2\sqrt m}\).
Every surviving degree satisfies \(d(d+1)/2<m\).

The coefficients can actually be obtained by a shared public recurrence.
Multiply (10) by \(a+\sum_j2^j x_j\), reduce \(x_j^2=x_j\), and
compare coefficients with the constant \(N\). This gives
\[
 c_\varnothing=Na^{-1},\qquad
 \left(a+\sum_{j\in S}2^j\right)c_S
       =-\sum_{j\in S}2^j c_{S\setminus\{j\}}\quad(S\ne\varnothing).

\]

Equation (15).
Every coefficient on the left is odd and hence invertible modulo
\(2^m\). Every right-hand subset has smaller weight. Computing only
the subsets of weight less than \(m\), in increasing cardinality,
therefore acquires the whole sparse table using polynomial bit work
per entry. There are no uncomputed neighboring coefficients or
unknown factor inputs. This gives a construction in
\(\mathrm{poly}(n)e^{2\sqrt{n+1}}\) bit work for each length class.

An independent coefficient formula is
\[
 c_S=\sum_{T\subseteq S}(-1)^{|S|-|T|}
      N\left(a+\sum_{j\in T}2^j\right)^{-1}\pmod{2^m}.

\]

Equation (16).
All inverses exist and use polynomial bit work in \(m\) and the input
length. Formula (15) shares these computations instead of evaluating
each full finite difference separately. Neither coefficient acquisition
nor the compact rational expression defining \(Q\) proves a comparably
fast, or polynomial, evaluator of the interval count (4).

In particular, (11) is an arithmetic valuation bound, not a bound on
the Boolean degrees of the output bits. Nor does divisibility of a
coefficient by four make its effect on an interval indicator vanish
modulo four. For example, replacing \(1+4x\) by \(1\) changes the number
of \(x\in\{0,1\}\) with value in \([4,8)\) from one to zero.
Count precision and arithmetic precision are different quantities.

## 4. An explicitly tractable reciprocal chart

Fix \(1\le t<m\) and pin the first factor modulo \(2^t\), writing
\(d=a+2^t z\) with \(0<a<2^t\) odd. If \(2t\ge m\), (12) becomes
\[
 Q_N(d)\equiv A+2^t Bz\pmod{2^m},\qquad
 A=[Na^{-1}]_{2^m},\quad
 B=[-Na^{-2}]_{2^{m-t}}.

\]

Equation (17).
Writing \(A=A_0+2^t A_1\), the reciprocal interval test is an interval
test on
\[
                  [A_1+Bz]_{2^{m-t}}.

\]

Equation (18).
The factor's length and prefix restrict \(z\) to an integer interval.
Counting an affine residue in another interval uses a constant number
of floor sums
\(\sum_{j=0}^{h-1}\lfloor(aj+b)/M\rfloor\).
Extract the integer parts of \(a/M,b/M\), then exchange the two axes
of the remaining lattice-point region; the resulting denominator
follows the Euclidean algorithm. This computes each floor sum with
\(O(\log M)\) divisions on polynomial-bit integers.
Thus a supplied chart in (17) has a polynomial exact interval-count
algorithm, including its residue modulo four.

There can be \(2^{t-1}\) odd charts. The condition \(t\ge m/2\) leaves
an exponential enumeration and can already fix the entire shorter
factor. This is an exact local evaluator, not a new polynomial
factoring bound.

For smaller \(t\), the same chart has the explicit polynomial
\[
 Q_N(a+2^t z)\equiv
 \sum_{j=0}^{\lfloor(m-1)/t\rfloor}
       N(-2^t)^j a^{-j-1}z^j\pmod{2^m}.

\]

Equation (19).
The coefficients are cheaply acquired and have a geometric form.
An exact count-preserving treatment of these particular carry/interval
constraints for \(t=O(\log n)\), with polynomial total work over the
polynomially many charts, would be a concrete extension of (17).
No such theorem is proved here. Generic low-degree polynomial
descriptions do not supply it.

## 5. A falsifiable linear-consequence target on the gate system

The original proper ordered-factor circuit on a distinct semiprime has
two satisfying assignments, including its uniquely determined internal
wires. Its global Boolean support is therefore an affine line;
prefix pins leave zero, one or two points. This existence statement
does not acquire the affine equations of that line.

There is a precise candidate acquisition procedure. Encode each AND,
XOR, COPY and pin as its polynomial equation over \(\mathbb F_2\),
with Boolean reduction \(x_i^2=x_i\). Let \(V\) be the number of
variables. For a fixed degree \(D\), form the Macaulay row space of
the generator equations times monomials up to the degree bound.
Eliminate the higher-degree columns to extract all linear equations
present in that row space. Substitute new independent linear
equations and repeat. No equation is guessed: all extracted equations
are consequences of the pinned arithmetic system.

There are at most \(V\) rounds adding independent linear constraints.
With polynomially many initial gates and fixed \(D\), each matrix
has \(V^{O(D)}\) rows and columns. Substitution into quadratic gate
equations preserves degree at most two. The total bit work is
\(V^{O(D)}\).

The unproved theorem to test is: **one fixed \(D\) makes this procedure,
on every proper-factor prefix instance of the promised family, derive
a contradiction or an affine solution space of dimension at most
one.** In that event, enumerate its at most two assignments and
check them against the original gates. Since all genuine assignments
were retained, this gives the exact prefix count, even if the derived
linear system contains an extraneous point. A contradiction gives
count zero. The count evaluator and prefix-to-factor reduction then
have polynomial work.

The low-bit identities (7) are initial public consequences to preserve,
not evidence that this constant-degree completeness theorem holds.
Allowing \(D\) to grow without a cost bound, or supplying the final
affine line from the unknown factors, would not close the argument.
The weighted reciprocal representation and the Macaulay route give
two specific places to seek the missing carry/elimination theorem;
neither currently establishes randomized or deterministic
polynomiality.
