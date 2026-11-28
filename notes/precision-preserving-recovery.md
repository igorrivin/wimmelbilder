# What must change in precision-preserving recovery

The precision-two counting target asks for the original proper-factor
prefix count modulo four. The existing Cauchy deformation cannot supply
that value merely by truncating its retained localizing data to two
bits. A pinned network with value one has the same such data as a zero
network. This is an exact statement about that recovery interface,
not a lower bound for arithmetic tensor contraction.

There is a concrete alternative to interpolation: find a globally
compatible representation whose reduction modulo two is an affine
constraint network, and treat its even corrections by single
insertions. Section 5 specifies the resulting polynomial evaluator and
the still-missing representation theorem. Section 6 records a second
exact modulo-four evaluator through perfect matchings; its application
to the multiplication family likewise needs a new representation.

## 1. Relation to the earlier work

The earlier constant-precision central-binomial results bound a common
\(N\)-adic depth and retain a numerical coefficient index. The exact
coefficient and Boolean-support tensor results concern natural binary
flattenings of those binomial sequences. They do not apply as rank
bounds to the proper-factor multiplication predicate over
\(\mathbb Z/4\mathbb Z\).

Here the input is the parsimonious multiplication-and-prefix family
specified in [precision-two-counting-target](precision-two-counting-target.md).
Its count is in \(\{0,1,2\}\) on a distinct semiprime. That small output
range does not bound the valuations or complexity of its deformed
contractions. In particular, an identity for the original ring value is
still necessary.

## 2. The precise deformation

The primary source is the October 25
[quantitative contraction construction](https://raw.githubusercontent.com/openai/math/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-contraction.tex),
build-tree identifier
\(03fa560226ec9a7dcbdf7b08bc6fbe756c23fdf0\), source-blob identifier
\(51ba54efc29f51bbc0426f848003030da484f354\), inspected November 27, 2026.
We use its explicit Cauchy polynomials; the argument below is an
independent consequence of those formulas.

Let \(L=2^a\), \(a\ge1\), and define
\[
 S=\{-L,-L+1,\ldots,L-1\},\qquad
 C(T)=\prod_{q\in S}(T-q),\qquad \alpha=2L.
\]
For real packet slots \(0\le x,y<L\), set
\[
 W_{xy}(T)=\frac{C(T)}{C'(0)(T-(y-x))}.

\]

Equation (1).
The indicated linear factor cancels, so this is a rational polynomial.
At the original point, \(W(0)=I\).

The retained localizing centers are the nonzero \(t\in S\) with
\[
 i=v_2(t)<u,\qquad 1\le u\le a,

\]

Equation (2).
and the input to recovery consists of jets of contractions at
\(T=t+\alpha Z\). The source's recursive schedule has
\(a=2\sum_{j\le d}u_j\), in particular \(a\ge2u_d\).
Its integrality argument permits reduction of these jets modulo powers
of two. The extra Hermite precision in that algorithm is not omitted
from its stated cost.

## 3. A diagonal that disappears from every retained jet

Write \(\mathbb Z_{(2)}\) for the rationals with odd denominator.
All coefficientwise divisibilities below are in
\(\mathbb Z_{(2)}[Z]\).

**Lemma.** At a nonzero \(t\in S\), with \(i=v_2(t)\),
\[
 W_{jj}(t+\alpha Z)\in
       2^{a+1-i}\mathbb Z_{(2)}[Z],

\]

Equation (3).
and its coefficient of \(Z\) has valuation exactly \(a+1-i\).
Every \(W_{xj}(t+\alpha Z)\) is integral in
\(\mathbb Z_{(2)}[Z]\).

**Proof.** The grid \(S\) is a complete residue system modulo
\(2^{a+1}\). For every \(t\in S\), its nonzero differences from the
other grid points have the same valuation multiset. Thus
\[
 v_2(C'(t))=v_2(C'(0))
          =v_2((2L-1)!)=2L-a-2.

\]

Equation (4).
If the canceled factor in (1) is the one indexed by \(t\), all
remaining factors have coefficientwise contents whose valuations sum
to (4), proving integrality. Otherwise the product retains
\(\alpha Z\), and removal of the factor indexed by \(q=y-x\)
gives valuation at least
\[
 a+1-v_2(t-q)\ge1.

\]

Equation (5).
For the diagonal, \(q=0\); (5) proves (3). Its linear coefficient is
\[
 \frac{\alpha C'(t)}{tC'(0)},

\]

Equation (6).
which has exactly the asserted valuation by (4). \(\square\)

Now pin both packet assignments to the same one-hot vector \(e_j\).
In the contraction notation, use
\(A(Y)=[Y=e_j]\) and \(B(X)=[X=e_j]\). The resulting polynomial is
\[
 F_j(T)=W_{jj}(T)\prod_{\substack{0\le x<L\\x\ne j}}
                           (1-W_{xj}(T)).

\]

Equation (7).
Its original contraction is \(F_j(0)=1\). By integrality and (3),
every retained jet satisfies
\[
 F_j(t+\alpha Z)\equiv0\pmod {2^{a-u+2}}.

\]

Equation (8).
In particular, all its coefficients vanish modulo four.

For comparison, pin \(X=0\) and \(Y=e_j\). This gives the identically
zero deformation, whose original contraction is zero. Thus even the
**complete** retained jets, rather than just their truncated prefixes,
cannot distinguish these original values when supplied only modulo
\(2^{a-u+2}\). Neither nonlinear processing of these residues nor
additional evaluations of the same jets can recover the missing bit.

The precision threshold is sharp for this example. Take \(j=0\) and
\(t=2^{u-1}>0\). No slot \(x\ge0\) satisfies \(0-x=t\), so all
\(W_{x0}(t)\) vanish. The other factors in (7) have constant term one,
and its linear coefficient has valuation exactly \(a-u+2\).
The first precision at which this jet can reveal the difference is
therefore
\[
                         a-u+3\text{ bits}.

\]

Equation (9).
At a root step with \(a=2u\), this is \(u+3\), not a constant as
the packet parameter grows.

## 4. The scope of the obstruction

The two examples have zero-one local entries and original counts zero
and one. They are elementary pinned wire networks, not a claimed pair
of hard multiplication-prefix instances. Indeed their original values
are trivial to compute from the descriptions.

The conclusion is specifically that a universal restoration routine
using **only the specified low-precision localizing data** cannot work.
A routine that also exploits the multiplication constraints, changes
the deformation or its centers, or supplies another exact observable
is outside this conclusion. No lower bound on factoring, arbitrary
tensor orderings, or arithmetic-specific recovery follows.

Dividing a vanishing jet by a known power of two changes the acquisition
contract: the corresponding relative coefficients must first be obtained.
The residue zero at low absolute precision does not specify them.
Likewise, adding the omitted point \(T=0\) simply asks for the original
contraction unless that value has a separate evaluator.

The useful test for a proposed replacement is already visible modulo
two. Its unchanged-precision terms must reproduce the original wire
functional on relevant pinnings. A family of terms that all erase a
particular original one-hot contribution cannot restore it using even
corrections. This is a necessary test, not a sufficient closure theorem.

The bounded [diagnostic](../code/cauchy_precision_probe.py) uses rational
polynomial arithmetic, independently of the source code. Its
[saved checks](../code/results/cauchy-precision-probe-checks.json) cover
packet lengths \(2,4,8\), every pinned column, and all retained centers
for \(1\le u\le a\): 25 kernels, 283 integral local kernel expansions,
14 pinned polynomials, 316 full pinned jets, and six sharp endpoint
witnesses. The maximum polynomial degree is 120. These checks illustrate
the universal proof above; no large input or factoring experiment is
part of them.

## 5. A changed recovery with a polynomial evaluation rule

A representation can avoid the preceding data-loss mechanism by
preserving the original contraction directly. Suppose, after an
explicitly acquired, contraction-preserving change of basis, every
bounded-arity vertex has the exact table
\[
                         T_v=A_v+2B_v
                 \quad\text{over }\mathbb Z/4\mathbb Z,

\]

Equation (10).
where \(A_v\) is the zero-one indicator of an explicitly supplied
affine system over \(\mathbb F_2\). Let \(Z_A\) be the contraction of
all the \(A_v\), and let \(Z_v\) replace just \(A_v\) by \(B_v\).
Then
\[
                    Z(T)=Z_A+2\sum_v Z_v\pmod4.

\]

Equation (11).
All products involving two even corrections vanish. This is an identity
in the actual ring \(\mathbb Z/4\mathbb Z\), not in a substituted
characteristic-two dual-number algebra.

Equation (11) has an explicit polynomial evaluator. Combine the affine
constraints of all vertices into one binary linear system. If consistent
with nullity \(h\), its count is \(2^h\), giving \(Z_A\bmod4\);
otherwise its count is zero. To obtain \(Z_v\bmod2\), remove that
vertex's equations, fix each assignment to its incident bits, and use
Gaussian elimination to count extensions modulo two, weighted by the
known entry of \(B_v\bmod2\). Remove redundant local equations first;
the sum of local arities in a closed wire network is \(2w\), so each
linear system has only \(O(w)\) rows. For \(V\) vertices, \(w\) total bit
variables and maximum arity \(d\), a conservative bound is
polynomial in the input description plus
\[
                            O(V\,2^d(w+1)^3)

\]

Equation (12).
bit operations. Constant or logarithmic arity makes this polynomial.
All original bit variables remain in the linear systems, including any
that become free after removing a vertex.

The algebraic single-insertion expansion is now checked in
[SquareZeroContraction](../formalization/Wimmelbilder/SquareZeroContraction.lean).
Its assignment sums remain unevaluated in the Lean statement.
The Gaussian evaluation above and the proposed basis acquisition are
separate ordinary algorithmic claims; only the latter remains
unconstructed for the multiplication family.

This gives a specific positive representation target: find an exact
polynomial-size rewriting, possibly using local fusion or elimination
before changing edge bases, that makes **all** resulting tensors have
affine reductions modulo two. Any bases must have polynomial descriptions
and verification. A basis chosen at one end of an edge must be
matched by its inverse transpose at the other end; separate favorable
bases for individual gates do not suffice. The ordinary AND truth
table is not itself an affine support, since its valid assignments
include \(000,010,100\) but not their affine combination \(110\).

Compatibility in a fixed, unfused gate network is a separate restriction
and can fail; the polynomial evaluator does not assert that such bases
exist. The broader rewriting target must still be constructed and
verified for the arithmetic family. It changes the recovery operation
instead of asking the current localizing jets to contain information
that they have discarded.

## 6. A second exact evaluator through weighted perfect matchings

This is a working algebraic route, not a claim that a suitable matching
representation of the multiplication predicate is available.
Let \(A\) be a symmetric weighted adjacency matrix on an ordered set of
\(2m\) vertices, with zero diagonal and entries in \(\mathbb Z/4\mathbb Z\).
Write \(\mathrm{Haf}(A)\) for the sum of the weights of all perfect
matchings. Form the skew-symmetric matrix \(B\) by putting \(B_{ij}=A_{ij}\)
for \(i<j\). If \(B_{\widehat{i,j,k,l}}\) deletes those four vertices,
with the inherited order, then
\[
 \mathrm{Haf}(A)=\mathrm{Pf}(B)
 +2\sum_{i<j<k<l}
       A_{ik}A_{jl}\mathrm{Pf}(B_{\widehat{i,j,k,l}})
 \pmod4.

\]

Equation (13).
The Pfaffian of the empty matrix is one.

For a perfect matching \(P\), let \(c(P)\) be its number of crossing
edge pairs in the chosen linear order. Its Pfaffian sign is
\((-1)^{c(P)}\), and
\[
                  1-(-1)^{c(P)}=2c(P)\pmod4.
\]
Consequently the difference between the hafnian and Pfaffian is twice
the weighted sum of matchings with one marked crossing. Marking
\((i,k),(j,l)\), where \(i<j<k<l\), leaves an arbitrary perfect matching
of the other vertices. Inside the outer factor two, its hafnian may be
replaced by its Pfaffian because the two agree modulo two. This proves
(13), with no planarity hypothesis.

The formula gives a polynomial evaluator for this supplied weighted
matching representation: there are \(O(m^4)\) Pfaffian minors. Lift the
weights to integers in \(\{0,1,2,3\}\) and evaluate the integer Pfaffians
by exact skew-symmetric elimination, using rational arithmetic or
exact-division elimination, before reducing modulo four. Intermediate
sizes can be bounded by ratios of integer minors; the minor bounds have
\(O(m\log(m+1))\) bits for these fixed-size entries. Thus the bit cost is
polynomial in the explicitly supplied matrix size. This does not
require inverting an even element modulo four.

A useful next theorem would give a polynomial-size weighted matching
representation of each proper-factor prefix count, preserving that
count modulo four, or multiplying it by a publicly invertible odd
scalar. A general counting reduction with an even multiplicity is
insufficient: it can erase the distinction between the counts zero
and two. Neither (13) nor the affine evaluator supplies the required
representation. They specify two concrete contraction classes in
which precision-two recovery is already exact, so a representation
theorem would have an immediately usable evaluator. Equation (13)
and its cost argument are ordinary mathematics here, not Lean
theorems or additional numerical experiments.
