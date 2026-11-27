# Completing a flat quadratic space before it is stable

Flatness can be used before the quadratic worklist reaches a fixed point.
The construction below computes its exact remaining saturation using a
quotient of dimension at most \(V+1\). Its conservative coefficient-bit
bound is \(\widetilde O(V^6)\) after input-basis acquisition, rather than
the general \(\widetilde O(V^9)\) worklist bound. This does not prove that
multiplication acquires flatness. The weaker small projected-rank route
can succeed without flatness.

The [implementation](../code/flat_quotient_completion.py) is a bounded
algebraic prototype, separate from the arithmetic worklists. Its
[Lean module](../formalization/Wimmelbilder/FlatQuotientDescent.lean)
checks operator descent under explicit intertwining and defect-killing
hypotheses. The Boolean normal-form construction, exact leastness theorem
and complexity analysis here are ordinary proofs.

## 1. Start from a flat space, without assuming stability

Work in the Boolean polynomial ring over \(\mathbb F_2\). Let
\(R\subseteq F_2\), let \(A=R\cap F_1\), and suppose
\[
 \dim(F_2/R)=\dim(F_1/A)=d\le V+1.                         \tag{1}
\]
The natural injection identifies these two quotients. Write
\(\nu:F_2\to U=F_2/R\), and choose a linear section
\(s:U\to F_1\) with \(\nu s=I\). No condition \(s\nu(1)=1\) is
needed. Define linear operators
\[
                      T_i u=\nu(x_i s(u)).                \tag{2}
\]
They are well-defined because the section is chosen, but they need not
yet describe multiplication independent of the affine representative.
Nor need they commute or be idempotent.

Let \(W_0\) be the span in \(U\) of
\[
 \nu(x_i a)\ (a\in A),\qquad
 (T_i^2-T_i)u,\qquad (T_iT_j-T_jT_i)u.                    \tag{3}
\]
Bases of \(A\) and \(U\) suffice in this list. Let \(W\) be the least
subspace containing \(W_0\) and invariant under every \(T_i\). A linear
worklist queues each independent vector once and inserts all its images;
at most \(d\) vectors are queued. This is a quotient-vector calculation,
not the original cubic monomial worklist.

## 2. Every defect is a legitimate low consequence

Let \(R_\infty\) be the least \(L\)-stable enlargement of \(R\).
Alias defects \(\nu(x_i a)\) come from \(L(R)\), since \(a\) is
affine. For \(u\in U\), put
\[
 f=s(u),\quad a_i=s(T_i u),\quad r_i=x_if-a_i\in R.
\]
The identities
\[
 x_i a_i-a_i=r_i-x_i r_i,\qquad
 x_i a_j-x_j a_i=x_jr_i-x_ir_j
\]
have quadratic left sides and right sides in \(T(R)\). Their normal
forms are exactly the idempotence and commutator defects in (3).
Consequently \(W_0\subseteq\nu(L(R))\).

The space \(\nu(R_\infty)\) is \(T_i\)-invariant. Indeed, for
\(r\in R_\infty\), the difference \(r-s\nu(r)\) belongs to
\(\ker\nu=R\). Thus the affine representative \(s\nu(r)\) is itself
in \(R_\infty\). Multiplication by \(x_i\) keeps this particular
product quadratic, and stability places it in \(R_\infty\). Therefore
\[
                           W\subseteq\nu(R_\infty).       \tag{4}
\]

## 3. Killing the defects gives an exact Boolean representation

Let \(Q=U/W\), with quotient map \(\pi\). Invariance descends the
operators to \(\overline T_i\) on \(Q\). Equations (3) imply
\[
 \overline T_i^2=\overline T_i,\qquad
 \overline T_i\overline T_j=\overline T_j\overline T_i.     \tag{5}
\]
These are the abstract implications checked by
`flat_quotient_idempotent` and `flat_quotient_commutes`.

For every affine \(f\), the difference \(s\nu(f)-f\) lies in \(A\).
The alias defects therefore give
\[
 \overline T_i\pi\nu(f)=\pi\nu(x_if).                     \tag{6}
\]
In particular, if \(e=\pi\nu(1)\), then
\(\overline T_i e=\pi\nu(x_i)\), including when the chosen section
does not fix the literal constant. Applying (6) to \(x_j\) shows
\[
                     f(\overline T)e=\pi\nu(f)
                          \quad(f\in F_2).               \tag{7}
\]
By (5), \(f\mapsto f(\overline T)e\) extends to the whole Boolean
ring. Its kernel is invariant under multiplication by every coordinate.
Thus its low kernel
\[
                  R^*:=\nu^{-1}(W)=R+s(W)\subseteq F_2
\]
is \(L\)-stable. It contains \(R\), so leastness gives
\(R_\infty\subseteq R^*\). Conversely (4), together with
\(\ker\nu=R\subseteq R_\infty\), gives \(R^*\subseteq R_\infty\).
Hence
\[
                     \boxed{R+s(W)=R_\infty}.            \tag{8}
\]
No supplied solution points or arithmetic factors enter this construction.
Choice of section can change the operators and intermediate work but not
the completed subspace in (8).

Alias defects cannot be omitted merely because the chosen operators
already commute and are idempotent. For example, take
\[
 R=\operatorname{span}\{x,y,xy+z,xz,yz\}
\]
in three variables. It is flat with affine quotient basis \(1,z\).
The natural section gives \(T_x=T_y=0\) and
\(T_z(1)=T_z(z)=z\), already commuting idempotents. But
\(\nu(yx)=\nu(z)\ne0\) is an alias defect from \(x\in A\).
Removing it leaves the correct one-point solution space. The original
system is nonempty, so this issue is not limited to contradiction detection.

## 4. Consequence for solution readout and cost

The final space remains flat, because it is obtained by adding affine
relations to \(R\). It is now stable as well. The
[flatness theorem](boundary-moments-and-flatness.md) therefore applies:
\[
                         \dim Q=|Z(R)|.                  \tag{9}
\]
Here \(Z(R)\) is the Boolean zero set of the supplied equations. If
\(R\) contains the original arithmetic equations and is sound on all
their solutions, this is exactly their solution set. Joint eigenspace
splitting of the commuting idempotents acquires these solutions in
polynomial linear algebra, with final original-equation verification.
The prototype returns the completed row space; it does not yet implement
this general eigenspace readout.

For an input basis of at most \(C_2=O(V^2)\) rows, elementary Gaussian
normal forms cost \(O(C_2^3)=O(V^6)\) coefficient-bit operations. With
\(d\le V+1\), constructing all commutator images and inserting their
columns costs at most \(O(V^2d^3)\); invariant closure costs at most
\(O(Vd^3)\). Forming the final row basis fits the \(O(V^6)\) bound.
Explicit indices introduce logarithmic factors. An arbitrary longer
initial list requires its separately charged basis acquisition and input
reading. Storage, source acquisition, sections, operator construction,
derivation records and output remain charged.

Thus **acquiring any sound flat quadratic space is already sufficient**
for polynomial completion and readout; stability need not be acquired
first by the original worklist. This weakens the acquisition premise of
the earlier flatness criterion. It remains stronger than acquiring only
an \(O(\log n)\)-rank factor projection.

For a fixed chart define the flatness defect
\[
 \delta(R)=\dim(F_2/R)-\dim(F_1/(R\cap F_1))\ge0.
\]
If \(R\subseteq S\), then
\(\dim(S\cap F_1)-\dim(R\cap F_1)\le\dim S-\dim R\),
so \(\delta(S)\le\delta(R)\). Reaching zero is a public rank test.
This monotonicity does not bound when arithmetic inference reaches zero.

## 5. Bounded exact comparisons

The [saved controls](../code/results/flat-quotient-completion-checks.json)
contain 4,405 completed comparisons with the frozen independent repeated
\(L\) implementation and literal Boolean solution counts:

* 256 cases covering all sixteen affine subspaces in two variables,
  all eight affine images of the quadratic monomial, and two section rules;
* all 4,096 affine normal-form tables for the three pair monomials in
  three variables;
* 48 fixed generated systems in four through six variables;
* four zero- and one-variable edge cases.
* the nonempty alias-necessity example above.

In 4,262 cases the quotient requires a nonzero repair space. In 189 cases
the selected representative of the unit is not the literal constant.
There are 1,549 empty Boolean zero sets. Every final quotient dimension
equals the literal point count, every completed low space equals the
independent saturation, and all recorded quotient-row dependencies use
earlier IDs. A nonflat input is rejected explicitly instead of silently
assuming a normal-form section exists.

These are bounded algebraic controls. They do not estimate the probability
that a semiprime input produces flatness. No new large factorization or
matrix allocation is performed. Run them with:

```sh
python3 code/flat_quotient_completion.py --output code/results/flat-quotient-completion-replay.local.json
```
