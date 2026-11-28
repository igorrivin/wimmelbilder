# Divided Boolean Frobenius as a precision-aware consequence

A coefficient reduction modulo two can discard useful information from a
valid higher-precision equation. The divided Boolean Frobenius operation
below recovers a sound next parity constraint. It has an exact recursive
precision certificate and reproduces the direct full-adder equations in
a small case. Its cost includes degree and support growth; it does not
supply a general polynomial-size low-degree representation of all carry
precision or a factoring acquisition law.

The pointwise identities and divisibility certificates are checked in
[ValuationFrobenius.lean](../formalization/Wimmelbilder/ValuationFrobenius.lean).
[ValuationPacket.lean](../formalization/Wimmelbilder/ValuationPacket.lean)
checks the exact finite packet equivalence and every initial subpacket,
given a sequence with the divided-defect certificates.
The polynomial compiler, degree bounds and the proposed use in inference
remain ordinary mathematics. No new Python inference backend or numerical
factor experiment is introduced here.

## 1. An explicit integer polynomial after Boolean reduction

Let
\[
 q(x)=\sum_{m\in\mathcal M}a_m m(x)
 \quad\text{in }\mathbb Z[x_1,\ldots,x_V]/(x_i^2-x_i),
\]
where the \(m\) are distinct squarefree monomials, including the constant
if present. Fix any ordering of its finite support. Since \(m^2=m\),
\[
 \mathcal F(q):=\frac{q^2-q}{2}
   =\sum_m\binom{a_m}{2}m
      +\sum_{m<n}a_ma_n mn.                                      \tag{1}
\]
Every displayed coefficient is an integer, including for negative
\(a_m\); this is an exact coefficient identity in the Boolean quotient.
The products \(mn\) are Boolean-reduced by taking the union of their
variable supports. Coincident outputs are combined with their integer
coefficients, not merely by parity at the wrong precision.

For every Boolean assignment, (1) evaluates to the ordinary integer
\(q(x)(q(x)-1)/2\). The certificate construction can also be organized
recursively using
\[
 \mathcal F(a+b)=\mathcal F(a)+\mathcal F(b)+ab,
 \qquad
 \mathcal F(am)=\binom a2 m\quad(m^2=m).                           \tag{2}
\]
`valuation_frobenius_add` and `valuation_frobenius_boolean_term` check
these pointwise integer certificate identities. Existence of the
coefficient halves in (1) uses the elementary fact that consecutive
integers have even product.

## 2. Soundness, representative independence, and an exact converse

If \(q(x)=0\pmod{2^e}\), \(e\ge1\), then
\[
                 \mathcal F(q)(x)=0\pmod{2^{e-1}}.                 \tag{3}
\]
Indeed \(q=2^e t\) gives
\(\mathcal F(q)=2^{e-1}t(q-1)\). This is integer divisibility, not
cancellation of a nonunit at unchanged residue precision.

The operation is well-defined at the reduced precision. If
\(q'=q+2^e h\), then
\[
 \mathcal F(q')-\mathcal F(q)
            =2^{e-1}h\bigl(q'+q-1\bigr),                         \tag{4}
\]
so its value is independent modulo \(2^{e-1}\) of the chosen integer
coefficient lifts. The same formula holds as an integer polynomial
identity. `valuation_frobenius_sound` and
`valuation_frobenius_lift_independent` check (3) and the divisibility in
(4), given the exact divided-defect certificates.

There is also an exact converse with the first parity bit retained:
\[
 \boxed{q=0\pmod{2^e}\ \Longleftrightarrow\
       q=0\pmod2\ \text{ and }\
       \mathcal F(q)=0\pmod{2^{e-1}}.}                            \tag{5}
\]
For the reverse implication, write \(q=2t\). Then
\(\mathcal F(q)=t(2t-1)\), whose odd factor cannot provide a missing
power of two. Thus \(2^{e-1}\mid t\). This cancellation is proved from
explicit integer witnesses in `valuation_odd_factor_cancel`, and (5)
is `valuation_frobenius_iff`. The case \(e=1\) has a vacuous congruence
modulo one on its right, so the base is exactly ordinary parity.

Consequently, set \(q_0=q\), \(q_{j+1}=\mathcal F(q_j)\). The packet
\[
                q_j(x)=0\pmod2\quad(0\le j<e)                    \tag{6}
\]
is equivalent to the original congruence modulo \(2^e\).
`valuation_packet_iff` checks this iteration of (5), without assuming the
packet coordinates are independent.
Beyond the first steps, the individual \(q_j\bmod2\) need not be the
literal \(j\)-th bit of the original integer; the joint zero condition
is the assertion being used.

The module also checks ordinary content cancellation:
\[
 q=2^a h,\quad 2^{a+k}\mid q\quad\Longrightarrow\quad2^k\mid h.
                                                                    \tag{7}
\]
A primitive divided row can therefore expose a constraint erased by direct
coefficient reduction, as in \(2x=0\pmod4\Rightarrow x=0\pmod2\).
It belongs to the correctly reduced precision. Keeping it as an equation
at the original precision requires additional justification.

## 3. A strict small consequence and the direct-adder connection

For Boolean \(x,y,z\), take \(q=x+y+2z\) modulo four. Direct reduction
sees only \(x+y=0\). Equation (1) gives the additional constraint
\[
                     \mathcal F(q)=xy+z\pmod2.                    \tag{8}
\]
Together they say \(x=y=z\), exactly the two solutions of the original
congruence. The assignment \((0,0,1)\) satisfies direct reduction but
violates (8). This is a concrete strict gain over that reduced equation.
For this affine \(q\), the undivided row \(q(q-1)=2\mathcal F(q)\)
already lies in the plain quadratic prolongation; its primitive parity
readout uses the additional division operation.

For a full adder, use Boolean inputs and outputs \(a,b,c,s,t\) and
\[
                       q=a+b+c-s-2t.
\]
Its parity row is \(P=s+a+b+c\). Direct coefficient expansion gives
\[
 \mathcal F(q)=s+t+ab+ac+bc+s(a+b+c)\pmod2.                       \tag{9}
\]
In the Boolean quotient,
\[
                    \mathcal F(q)+sP=t+ab+ac+bc.                  \tag{10}
\]
Thus the parity equation and divided defect are precisely equivalent to
\[
                    s+a+b+c=0,\qquad t+ab+ac+bc=0,
\]
the existing direct quadratic full-adder presentation.
`valuation_full_adder_defect` checks (9) against the integer divided error,
including negative errors. `valuation_full_adder_equations` checks the
exact equivalence to the existing Boolean gate equations. This connects
the precision-aware rule to a known valid gate representation; it is not
a new arithmetic completeness theorem.

## 4. Degree, support, and evaluation cost

If \(q\) has degree at most \(d\) and \(T\) terms, (1) has degree
at most \(2d\) and emits at most \(T(T+1)/2\) contributions before
merging. For coefficients with at most \(\ell\) magnitude bits, merged
coefficients have \(O(\ell+\log(T+1))\) bits, with an explicit bound
of \(2\ell+2\lceil\log_2(T+1)\rceil+O(1)\). Emitting products,
Boolean-reducing their masks, deterministically sorting, combining and
reducing coefficients is polynomial in this explicit input size and the
number of emitted contributions.

One round on a quadratic carry row can therefore produce degree-four
constraints. Repeating the exact packet can raise the formal degree to
\(2^j d\), capped by the number of Boolean variables, while support can
square at each step. A coefficient modulus with \(e=O(\log n)\) bits
of precision does not make the expanded packet a constant-degree or
polynomial-size Boolean row family.

There is a separate succinct **evaluation** bound. Once the integer value
\(q(x)\) at a supplied assignment is known, (6) uses \(O(e)\) arithmetic
steps of subtraction, multiplication and exact halving. If the initial
magnitude has at most \(H\ge1\) bits, the unreduced intermediate
magnitudes have \(O(2^e(H+1))\) bits. Schoolbook arithmetic gives a
polynomial evaluation bound when \(e=O(\log n)\) and \(H\) is polynomial.
Equation (4) also permits reduction to the remaining modulus after each
step, keeping value widths smaller. These are evaluations at supplied
assignments; they do not acquire all Boolean coefficients, count satisfying
assignments or prove a useful low-degree consequence rate. Exact halving
is not inversion of two in a characteristic-two arithmetic circuit.

## 5. Literal column bits can have large Boolean degree

A compact carry column contains \(m\) disjoint partial products
\(z_i=x_i y_i\), after relabeling the column variables. For ordinary
Boolean \(z_i\), the \(j\)-th bit of \(\sum_i z_i\) has the unique
algebraic normal form
\[
                 e_{2^j}(z_1,\ldots,z_m)
                   =\sum_{|S|=2^j}\prod_{i\in S}z_i.              \tag{11}
\]
To prove this, the coefficient of \(t^{2^j}\) in
\(\prod_i(1+z_it)\) is the displayed symmetric polynomial. On an
assignment with \(s\) ones, that product is \((1+t)^s\). Over
\(\mathbb F_2\), writing \(s\) in binary factors it as
\(\prod_{h:s_h=1}(1+t^{2^h})\). Its \(t^{2^j}\) coefficient is
exactly \(s_j\): the sum of all smaller binary powers is less than
\(2^j\), and no larger power can occur. This proves (11) pointwise,
hence as the unique multilinear Boolean polynomial.

When \(2^j\le m\), substituting the disjoint products makes every
monomial in (11) have degree \(2^{j+1}\) in the original \(x,y\) bits.
Distinct subsets give distinct supports, so none cancel. This exact degree
statement concerns the literal bit function in those original variables.
It does not exclude lower-degree equations with auxiliaries, simplification
under additional constraints, a different representation, or another
factoring algorithm. It illustrates why compact integer evaluation alone
does not supply cheap explicit Boolean closure.

The constructive next question is whether selected divided defects, with
their real degree and precision tracked, yield sufficiently useful boundary
information on the actual public multiplication family. No uniform theorem
or numerical evidence for that acquisition step is supplied by these
certificates alone.
