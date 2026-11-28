# Quadratic phases extend the semiprime counting route

The active construction target is a public exact representation from
which factor bits can be recovered in polynomial expected work. The
two-point parity argument needs only one- and two-bit restrictions.
The representation need not be a small table of linear syndromes.

This note proves a larger class of closed message operations. It does
not prove that their repeated use has polynomial total size on the
full multiplication network. Its local elimination identities are
checked in
[QuadraticPhaseElimination](../formalization/Wimmelbilder/QuadraticPhaseElimination.lean).
The general closure and cost arguments below are ordinary proofs.

## 1. A large syndrome rank can still have an inexpensive count

Consider an actual multiplication-column parity form on disjoint pairs,
over \(\mathbb F_2\):
\[
                   q(a,b)=\sum_{i=1}^{m}a_i b_i .
\]
Its translation difference is
\[
 q(a+u,b+v)+q(a,b)
     =\sum_i(u_i b_i+v_i a_i+u_i v_i).
\]
It vanishes identically only when \(u=v=0\). Thus any pointwise
representation \(q=\bar q\circ L\), with \(L\) linear, must have trivial
kernel and rank \(2m\). The same holds for the indicator of \(q=c\).
An explicit full syndrome table therefore has \(2^{2m}\) entries.
This is a statement about that representation, not a counting lower bound.

Let \(e_i,o_i\) count the allowed assignments of pair \((a_i,b_i)\)
with product respectively zero or one, after any prescribed unary pins.
The exact number of assignments with total parity \(c\) is
\[
 Z_c=\frac{\prod_i(e_i+o_i)+(-1)^c\prod_i(e_i-o_i)}2.       \tag{1}
\]
To prove it, write \(E,O\) for the even/odd counts accumulated so far.
Adding a pair replaces them by
\[
 E'=Ee_i+Oo_i,\qquad O'=Eo_i+Oe_i.
\]
Consequently \(E'+O'=(E+O)(e_i+o_i)\) and
\(E'-O'=(E-O)(e_i-o_i)\). Start with \((E,O)=(1,0)\).
These convolution identities are Lean-checked. The division in (1) is
exact over integers, including for no pairs or contradictory pins.

An unpinned pair has \((e_i,o_i)=(3,1)\). For \(m\ge1\),
\[
                     Z_c=2^{2m-1}+(-1)^c2^{m-1}.          \tag{2}
\]
A pair with one bit pinned to zero has counts \((2,0)\);
one bit pinned to one has \((1,1)\); two pins leave either a single
even or a single odd assignment. Thus (1) handles all required pin choices.
There are \(O(m)\) small local operations; accumulated integers have
\(O(m)\) bits. A straightforward sequential implementation takes
\(O(m^2)\) bit work using elementary arithmetic. No table of exponential
size is acquired.

This is a complete count of one parity constraint. The outgoing carry
and the other multiplication columns have not been imposed. In
particular, independently multiplying column counts would be incorrect:
the columns reuse operand bits.

## 2. Exact elimination within a quadratic phase

Write \(\chi(t)=(-1)^t\) for \(t\in\mathbb F_2\). The local kernels are
\[
 \sum_{u\in\mathbb F_2}\chi(ua)=2[a=0],                    \tag{3}
\]
\[
 \sum_{u,v\in\mathbb F_2}\chi(uv+ua+vb+c)
                            =2\chi(c+ab).                \tag{4}
\]
The four possible values of \(a,b\) prove (4), or sum first over \(u\)
using (3). The Lean module checks (3), (4), and
\(\chi(a+b)=\chi(a)\chi(b)\).

Consider a message on Boolean variables \(x\) of the form
\[
                   w\,[Ax=b]\,\chi(q(x)),                 \tag{5}
\]
where \(Ax=b\) is an affine system, \(q\) is a Boolean polynomial of
degree at most two, and \(w\) is a rational number with power-of-two
denominator. Store the affine system and quadratic coefficients
explicitly, with their bit lengths charged.

These messages have three exact polynomial-cost operations.

* **Product:** intersect the affine systems, add the quadratic phases,
  and multiply the coefficients. An inconsistent intersection gives zero.
* **Pin:** append its affine equation. This does not split a single term.
* **Sum over private variables:** write \(x=(y,z)\). Gaussian
  elimination first solves the affine system in \(z\), giving affine
  consistency conditions on \(y\) and a parametrization
  \(z=z_0(y)+Ku\). Substitute it into \(q\). If the resulting quadratic
  has an internal cross term \(u_i u_j\), (4) removes the pair,
  multiplies the coefficient by two, and adds the product of their
  affine couplings to the remaining quadratic. That product still has
  degree at most two. When an internal variable has no internal
  quadratic coupling, (3) removes it and adds an affine condition on
  the surviving variables. Iterate and normalize the remaining affine
  system and quadratic.

Hence summation returns zero or one term of form (5). This is an
algorithmic closure theorem, not only an existence of a compact output.
Elementary elimination and quadratic substitution require polynomial
bit work in the explicit descriptor length and coefficient bit lengths.
Powers of two contributed by summation add at most the number of
eliminated variables to a coefficient's bit length.

For exact merging, choose a canonical reduced affine system, its fixed
free coordinates, and the quadratic's reduced Boolean polynomial in
those coordinates. Move its constant phase into \(w\). Identical
normalized supports and phases can then have their coefficients added;
a zero coefficient removes the term. This identity test does not require
enumerating the affine support. It merges only terms whose equality is
certified by those descriptors.

## 3. The multiplication circuit enters this class as a sum

An AND gate satisfies \(z+xy=0\). A full adder satisfies
\[
                 s+x+y+z=0,\qquad c+xy+xz+yz=0
\]
over \(\mathbb F_2\). These describe its unique sum and carry bits.
COPY, fixed bits and affine restrictions are linear equations.
Usual Boolean circuits for the proper-factor comparisons can be
decomposed into the same kinds of gates. Thus a polynomial-size
parsimonious circuit for the proper ordered factor pairs has equations
\(q_1=\cdots=q_t=0\), all of degree at most two.

Each constraint has the exact integer-valued identity
\[
                      [q_j=0]=\frac{1+\chi(q_j)}2.        \tag{6}
\]
It is therefore a sum of two terms of form (5). This supplies the
initial local phase lists in polynomial work. It does not supply a
polynomial-size list after multiplying all constraints.

For example, directly expanding all selectors gives
\[
 Z=2^{-t}\sum_{\lambda\in\mathbb F_2^t}
          \sum_x\chi\!\left(\sum_j\lambda_j q_j(x)\right). \tag{7}
\]
For each \(\lambda\), the inner quadratic sum is evaluated by (3)--(4).
The outer \(2^t\) terms are still exponential. Shared variables occur
once in the inner sum, so this formulation preserves their correlations.
Fixed output constants are already included in the \(q_j\).

All division here is exact rational/integer arithmetic. To obtain \(Z\)
modulo \(2^e\) from (7), its integer numerator must be known modulo
\(2^{e+t}\). Inverting two modulo two or four would be invalid.

## 4. A concrete compiler target and its cost

Use an exact contraction tree or variable-elimination schedule. Store
each active message as an explicit sum of normalized terms (5). At a
binary join with lists of lengths \(R_1,R_2\), form their \(R_1R_2\)
products, apply the private-variable elimination above, and combine
identical resulting terms. Every input factor occurrence is used once,
and a variable is eliminated only after all its incident factors are
present. Source construction, candidate products, normalization,
coefficient arithmetic and equality-index work all count.

A sufficient condition is a polynomial bound on the total number of
term products and eliminations actually processed, together with
polynomial descriptor and coefficient bit lengths. Bounding only the
final list, or the number left after an expensive cancellation, is not
enough. Hashing reduces repeated lookup work; it does not make
\(R_1R_2\) unseen products free.

This condition should hold for the actual required one- and two-bit
queries, or for a shared representation proved to retain their responses.
A pin preserves the class of one term, but this local fact does not
show that a previously merged or eliminated unpinned list retains every
private-pin response. Pins must enter before their variables disappear.
No comparison between the sizes of the entire pinned and unpinned runs
is asserted without a further invariant.

Under that condition, the existing parity isolation readout recovers
a factor with at most \(2n-1\) queries. Alternatively, a public
randomized compiler can use declared size/work caps and return either
a certified exact readout or an inconclusive result. If one complete
attempt has mean cost \(\mu_N\) and verified-factor probability \(s_N>0\),
then independent restarts have mean cost \(\mu_N/s_N\). Polynomial
bounded attempts and inverse-polynomial \(s_N\), uniformly on each
promised input, suffice. Neither a favorable contraction order nor
this success probability is established by the local closure theorem.

The next arithmetic experiment is therefore specific: insert further
original multiplication constraints into this representation; record
term products before merging, surviving normalized terms, coefficient
bits, and the required pinned responses. Seek a proved arithmetic
identity controlling that growth. A successful one-column formula
justifies testing the representation; it is not a theorem about
arbitrarily many coupled columns.

## 5. Why a zero test alone does not finish the route

For a supplied linear-syndrome message
\(F(y,z)=\bar F(Ay+Bz)\), put
\(\delta=\dim z-\operatorname{rank}B\). Summing \(z\) produces
an integer multiple of \(2^\delta\). Adding at most \(h\) independent
affine pins leaves kernel dimension at least \(\delta-h\), so
\(\delta\ge h+e\) certifies a zero message modulo \(2^e\) without
enumerating its syndrome table. For pins on earlier eliminated variables,
this requires the structural augmented-space construction in
[syndrome-message-sharing](syndrome-message-sharing.md), rather than
pinning an already information-losing scalar message.

There is a precise limit to this shortcut. In an exact integer-valued,
factor-consuming schedule for the full promised factor network, such
an outgoing factor makes the final count divisible by \(2^\delta\).
The final count is two, so \(\delta\le1\). For an exact singleton
isolating query it is one, so \(\delta=0\). Thus blanket cancellation
of every two-pin response cannot remove a difficult live message.
For a representation valid only modulo two, the integer divisibility
argument does not apply; the guaranteed odd isolating query still
cannot pass through an identically zero factor.

The quadratic-phase operations above address nonzero sums as well.
That is the useful additional mechanism to investigate.

## 6. A concrete next block that retains integer carries

Two adjacent columns provide a second exact tractable object. Let
\[
 S_0=\sum_{i+j=k}a_i b_j,\qquad
 S_1=\sum_{i+j=k+1}a_i b_j,\qquad
 P(X,Y)=\sum_{\text{allowed }a,b}X^{S_0}Y^{S_1}.
\]
There are \(\alpha+\beta\) operand bits, and the two column lengths
are \(r_0,r_1\). Each column's edges form a matching. Their union is a
path forest: alternating between the two edge types moves the
first-operand index consistently by one, so a cycle cannot close.
The respective edge transfer matrices are
\[
       \begin{pmatrix}1&1\\1&X\end{pmatrix},\qquad
       \begin{pmatrix}1&1\\1&Y\end{pmatrix}.
\]
Unary pins give diagonal zero/one masks. A path transfer with state
\((\text{last bit},S_0,S_1)\), closing each component before starting
the next, computes the coefficient table in
\[
 O((\alpha+\beta)(r_0+1)(r_1+1))
\]
integer additions and \(O((r_0+1)(r_1+1))\) stored coefficients.
Each coefficient has at most \(\alpha+\beta+1\) bits.

For specified incoming and outgoing carries, the exact two-column count is
\[
 \sum_c [X^{\,N_k+2c-c_{\rm in}}\,
         Y^{\,N_{k+1}+2c_{\rm out}-c}]P(X,Y).             \tag{8}
\]
Only nonnegative \(c\) with the first exponent in \([0,r_0]\) need
be considered, at most \(r_0+1\) possibilities; out-of-range second
exponents contribute zero. Thus (8) retains the integer carry equations,
not just their parities. The middle carry is determined by \(S_0\)
and is counted once.

Operand bits appearing in other columns cannot be discarded when this
block is inserted into the complete network. One exact way to retain
their response is to attach a formal unary weight to each bit, giving
a multivariate generating polynomial with those bits' assignments as
monomials. The same path transfer gives an arithmetic circuit for it;
it does not expand all its monomials.

For two blocks on the same observed variables, matching those assignments
requires coefficientwise multiplication:
\[
 \left(\sum_x f(x)U^x\right)\mathbin{\odot}
 \left(\sum_x g(x)U^x\right)=\sum_x f(x)g(x)U^x.
\]
Ordinary polynomial multiplication would add exponents rather than
identify the assignments. Thus a small circuit for each separate block
does not establish a small circuit for their matched join. Controlling
these particular coefficientwise joins, or the corresponding phase
lists, is the next arithmetic closure question. The two-column
algorithm and its cost here are ordinary proofs; it has not been
implemented or numerically tested by the one-column checker.
