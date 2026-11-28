# Whole-mask readout from reflection-invariant symmetrized weights

A supplied family of inverse rectangles can sometimes be reduced before
acquiring any Cartesian endpoint grid. After exact half-domain splitting,
symmetrize its weighted two-variable function. If that symmetrization is
preserved by lower-half reflection, its parity is determined by at most
eight square roots and evaluations of the supplied weights. A shared
one-dimensional mask basis tests this condition while preserving every
output coordinate. A stable two-dimensional mask span is a useful simpler
sufficient case.

This is an ordinary exact shortcut and proposed algorithm, not a new
implementation or numerical result. Its identities follow from the
[negation-augmented menu](negation-orbit-sparse-readout.md); the advantage
is avoiding that menu's full Cartesian-grid acquisition for this family.
The two lower-width obligations in the decomposition remain charged.

## 1. Exact half-domain decomposition

Fix odd $N$, $M=2^k=2H$, and $k\ge2$. Write the masks as disjoint
half-domain pieces

$$
 A=A_0\sqcup(A_1+H),\qquad
 B=B_0\sqcup(B_1+H),
$$

where all $A_i,B_i$ are sets of odd residues in $[0,H)$. Addition of
$H$ preserves oddness because $H$ is even. All counts below are in
$\mathbb F_2$. Put $U=A_0\mathbin\triangle A_1$ and
$V=B_0\mathbin\triangle B_1$. Then

$$
 K_M(N;A,B)=K_M(N;U,V)
       +K_H(N;A_0,B_1)+K_H(N;A_1,B_0).
$$

Indeed, expanding the four half rectangles gives base-phase counts on
the two same-sheet pieces and opposite-phase counts on the two crossed
pieces. Expanding $K_M(N;U,V)$ gives all four base-phase counts.
The sum of the two phases on each crossed piece is its full lower count
by complementary lifting. Each lower mask projects injectively, so no
fiber multiplicity is omitted. At width one, use the sole odd-residue
value directly instead of this half-domain formula.

## 2. Reflection acts on mask indicators

Now assume $k\ge3$ and set $\tau(a)=H-a$ on the odd points of
$[0,H)$. It is a fixed-point-free involution: its possible fixed point
$H/2$ is even. For odd $a,b$,

$$
                    (H-a)(H-b)\equiv ab\pmod M.
$$

Thus simultaneous reflection preserves the product kernel. Regard masks
as vectors of their indicators over $\mathbb F_2$, and let
$\mathcal U=\langle U,V\rangle$. Test whether
$\tau\mathcal U=\mathcal U$.

If $U,V$ are linearly dependent, either one is empty or they are equal.
The upper count is respectively zero or the ordinary diagonal root count
in that mask. This rank-at-most-one shortcut needs no stability test.
If its nonzero one-dimensional span is stable, reflection also makes
that diagonal count even, but using the ordinary root readout is sufficient.

Suppose instead $U,V$ are independent and their span is stable. The
restriction of $\tau$ is an invertible $2\times2$ binary matrix whose
square is the identity. In the supplied basis $U,V$ there are exactly
four possibilities: the identity, exchange, and the two elementary
shears. The other two matrices in $\mathrm{GL}_2(\mathbb F_2)$ have
order three, so cannot occur.

For a mask $W\subset[0,H)$ define

$$
 R_t(W)=\#\{w\in W:w^2\equiv t\pmod M\}\pmod2.
$$

The upper readout is:

| Reflection on the supplied masks | $K_M(N;U,V)$ |
|---|---|
| $\tau U=U$, $\tau V=V$ | $0$ |
| $\tau U=V$, $\tau V=U$ | $R_{H-N}(U)$ |
| $\tau U=U$, $\tau V=V\triangle U$ | $R_N(V)+R_{H-N}(V)$ |
| $\tau U=U\triangle V$, $\tau V=V$ | $R_N(U)+R_{H-N}(U)$ |

For the identity case, simultaneously reflecting both coordinates acts
freely on the solution pairs, so their number is even. This step uses
$k\ge3$; at width two the lower odd point is fixed by reflection, and
the zero conclusion would be false.

For the exchange case, $V=(H-1)U$ modulo $M$. The masked involution
identity therefore gives the target $(H-1)N\equiv H-N$.
For the first shear, $U=V\triangle\tau V$, so bilinearity and
transposition give

$$
 K_M(N;U,V)=K_M(N;V,V)+K_M(N;\tau V,V)
                         =R_N(V)+R_{H-N}(V).
$$

The second shear is the same argument on the other axis. This derives
the four readouts from actual mask identities, rather than assuming a
low matrix dimension is enough to evaluate a count.

## 3. Acquire the stable-span certificate without a Cartesian grid

From the supplied interval unions acquire $A_0,A_1,B_0,B_1$, their XORs
$U,V$, and the reflected masks $\tau U,\tau V$. Half splitting, XOR and
reflection introduce only a constant-factor increase in the number of
endpoints. Include the domain endpoints and merge the resulting sorted
endpoint lists. On each atom record the four membership bits

$$
                   (1_U,1_V,1_{\tau U},1_{\tau V}).
$$

There are $O(E+1)$ atoms for $E$ supplied endpoints. A four-column
binary calculation tests dependence of $U,V$ and whether each reflected
column belongs to their span. In the independent case it also gives the
unique two-by-two action matrix. Equivalently, test its finitely many
possible column combinations during the same sweep. Values on all atoms,
including gaps, are retained, so a relation is pointwise on the whole
lower odd domain rather than only on the support of one mask.

This uses $O(E+1)$ cell visits, not an $E^2$ Cartesian table. Endpoint
construction, sorting and comparisons use polynomial bit work; with
$O(k)$-bit endpoints a conservative bound is
$O((E+1)(k+1)\log(E+2))$ for this acquisition stage and
$O((E+1)(k+1))$ stored bits. Already sorted lists permit a linear merge.
The constant-size binary column work adds only $O(E+1)$ operations.

Each resulting $R_t(W)$ is acquired by lifting at most four roots modulo
$2^k$ and testing them in the retained mask. A conservative additional
schoolbook bound is $O((k+1)^3+(k+1)\log(E+2))$ bit work. The targets
are $N$ and $H-N$ for the displayed base phase; for the opposite phase
they become $N+H$ and $-N$. A shared signed root tower may be reused
with an explicit acquisition ledger. No inverse-permutation enumeration
or factor information is needed.

If the independent span is not stable, this particular shortcut returns
no readout certificate; it does not declare the inverse count ambiguous
or require the full Cartesian grid as the only alternative.

## 4. A large shear family with unequal mask cardinalities

For any $W\subset[0,H)$, set

$$
                    U=W\triangle\tau W,\qquad V=W.
$$

Then $\tau U=U$ and $\tau V=V\triangle U$. The shear formula applies
whenever the two masks are independent; its displayed bilinear derivation
also remains valid in degenerate cases. In particular, take $k\ge4$,
$W$ the first physical quarter's odd points, and $U$ the entire lower
half's odd points. Here $U=W\sqcup\tau W$, so $|U|=2|V|$ and no unit
scale can align the whole two masks. Nonetheless the readout is

$$
 K_M(N;U,V)=[N\equiv1\pmod8]+[N\equiv7\pmod8].
$$

The two root targets have one root in the first quarter exactly in the
two indicated cases. These masks have constant-size interval descriptions
and exponentially many points as $k$ grows. The identity is symbolic;
no new test run is reported here.

## 5. The weighted theorem and its finite cancellation proof

Retain $k\ge3$, the lower odd domain $D$, and $\tau(a)=H-a$.
Let $Q:D\times D\to\mathbb F_2$ be an arbitrary supplied weight, and put

$$
 S(a,b)=Q(a,b)+Q(b,a).
$$

Suppose only that $S(\tau a,\tau b)=S(a,b)$ everywhere. The weight $Q$
itself need not be reflection invariant. Then

$$
 \sum_{a,b\in D}[ab\equiv N\pmod M]Q(a,b)
 =\sum_{\substack{a\in D\\a^2\equiv N\pmod M}}Q(a,a)
 +\sum_{\substack{a\in F\\a^2\equiv H-N\pmod M}}S(a,\tau a),
$$

where $F$ is the odd part of the first physical quarter $[0,H/2)$.
Thus $D=F\sqcup\tau F$ with no overlap.

One proof splits ordered diagonal pairs from unordered off-diagonal
pairs. An off-diagonal pair has weight $S(a,b)$. Reflection pairs these
unordered pairs, preserving both the product kernel and that weight.
All two-element orbits cancel. Its fixed unordered pairs are exactly
$\{a,\tau a\}$, with one representative in $F$; their product is
$a(H-a)\equiv H-a^2\pmod M$. This gives the displayed second sum.

An equivalent proof avoids unordered-pair notation. Splitting both
coordinates into $F\sqcup\tau F$ gives two sums on $F^2$, with weights

$$
 d(a,b)=Q(a,b)+Q(\tau a,\tau b),\qquad
 e(a,b)=Q(a,\tau b)+Q(\tau a,b).
$$

The hypothesis makes both $d$ and $e$ symmetric: for $e$, apply it at
$(a,\tau b)$. Their kernels are respectively $[ab=N]$ and
$[a\tau b=N]$, also symmetric. Transposition therefore cancels every
off-diagonal summand. The surviving diagonals are $a^2=N$ with weight
$d(a,a)$ and $a^2=H-N$ with weight $e(a,a)=S(a,\tau a)$.
The first diagonal sum is exactly the first sum in the theorem, since
simultaneous reflection preserves squares and partitions its roots.

Each odd target has at most four roots modulo $2^k$. Hence at most eight
root candidates suffice before domain/mask filtering. This is a bound
on root evaluations after the invariance certificate is acquired, not
a bound on acquisition of an arbitrary input weight.

For $Q(a,b)=1_U(a)1_V(b)$, the symmetrization is the binary exterior
product of the two mask columns. A stable independent two-dimensional
span preserves it: every invertible binary two-by-two matrix has
determinant one. Equivalently, the four cases in Section 2 check this
directly. Dependent columns give $S=0$ without any stability premise.
The weighted criterion is stronger than testing each rectangle
separately: noninvariant symmetrizations of different terms can cancel.

## 6. Test an entire output family on one shared mask basis

Suppose the supplied family has $R$ rectangle terms and $q$ output
coordinates, with

$$
 Q_o(a,b)=\sum_{i=1}^R\alpha_{o,i}1_{U_i}(a)1_{V_i}(b),
 \qquad \alpha_{o,i}\in\mathbb F_2.
$$

Output coordinates remain separate throughout. There is no XOR of
different requested prefix answers. Terms of the opposite numerator
phase can first be converted to the common phase using the exact
complementary-lift identity; its lower-width terms, as well as both
lower terms of Section 1, remain in the charged family.

Acquire the common one-dimensional atoms of all $4R$ columns
$U_i,V_i,\tau U_i,\tau V_i$, including gaps and the whole lower odd
domain. Write $E$ for their number. Build a full-column-rank basis
$B\in\mathbb F_2^{E\times d}$, where $d\le\min(E,4R)$, retaining
coordinate vectors $u_i,v_i,\bar u_i,\bar v_i$ for the four columns.
For each output form

$$
 C_o=\sum_i\alpha_{o,i}
 \big(u_iv_i^T+v_iu_i^T+
       \bar u_i\bar v_i^T+\bar v_i\bar u_i^T\big).
$$

The matrix of $S_o+S_o\circ(\tau,\tau)$ on pairs of atoms is
$BC_oB^T$. Since $B$ has a left inverse, this matrix vanishes if and
only if $C_o=0$. Thus each zero $C_o$ is an exact readout certificate;
outputs with nonzero $C_o$ stay unresolved by this shortcut. No
$E\times E$ table is needed. It is enough to retain the basis reduction
and coordinate records, so the condition is checked on the actual
supplied columns rather than on formal labels that may be dependent.

Using ordinary binary vector operations, a conservative acquisition
bound is

$$
 O(E R d+qR d^2)
$$

binary field operations. Each of the $4R$ input columns reduces against
at most $d$ basis columns of length $E$, and each output adds at most
$4R$ outer products of length-$d$ vectors. Endpoint construction,
sorting, root acquisition, and integer index/address bit work are
additional. For example, storing the shared basis, column coordinates,
all output matrices and coefficients, and $O(k)$-bit atom endpoints
uses

$$
 O(Ed+Rd+qd^2+qR+Ek)
$$

payload bits, plus indexing metadata. One output matrix at a time can
replace the $qd^2$ scratch by $d^2$ when the complete matrices are not
retained as certificates. The at-most-eight root points are shared
across all outputs: acquire their mask memberships once and evaluate
the supplied coefficient vectors at those points. Input construction,
large unreduced coefficients/endpoints and any serialization remain
separately charged; the field-operation count is not a full machine-bit
runtime claim.

## 7. Scope of the improvement

The primitive resolves the upper residual in Section 1 for a publicly
acquired family that includes more than exact whole-mask scale alignments.
It can share a one-dimensional endpoint sweep across the relevant mask
relations and avoid constructing a quadratic-size grid. Its algebraic
information is already derivable from the fully negation-augmented menu.

The original rectangle still has its two exact lower-width obligations.
Repeated branching, changing masks, unsuccessful stability tests, root
acquisition and all requested output coordinates remain charged. A bound
on total reached work, or a first-moment bound with the separately stated
bounded-input work premises, is still required for a full prefix evaluator.
No such growth law follows solely from this local readout.

The finite weighted cancellation and actual two-sheet symmetric-kernel
identity are now checked in
[`WeightedSymmetricReadout.lean`](../formalization/Wimmelbilder/WeightedSymmetricReadout.lean).
Its [scope note](weighted-symmetric-readout-formalization.md) separates
these supplied finite identities from the ordinary quarter-domain and
modular-kernel instantiation. The stable-span classification, shared
basis acquisition, arithmetic root bounds and cost statements above
remain ordinary proofs. No implementation or numerical call is reported.
