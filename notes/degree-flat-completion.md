# Exact flat completion at fixed Boolean degree

This extends [quadratic flat completion](flat-quotient-completion.md) to
every fixed degree. The algebra below is an ordinary proof. The abstract
operator descent and worklist invariants already have Lean proofs in
[FlatQuotientDescent](../formalization/Wimmelbilder/FlatQuotientDescent.lean)
and [QuadraticWorklist](../formalization/Wimmelbilder/QuadraticWorklist.lean);
those modules do not formalize the Boolean degree interpretation, the
whole completion theorem, or its implementation.

## 1. Flatness and the exact repair

Work in the Boolean ring
\(B=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i)\). Write \(F_D\) for its
degree-at-most-\(D\) piece and
\(C_D(V)=\sum_{j=0}^{\min(D,V)}\binom Vj\). For \(D\ge1\), put
\[
 L_D(R)=\left(R+\sum_i x_iR\right)\cap F_D.
\]
Let \(R_\infty\) be the least fixed point containing \(R\subseteq F_D\).
Assume the publicly testable condition
\[
 F_D=R+F_{D-1}.
\]
With \(A=R\cap F_{D-1}\), \(U=F_D/R\), quotient map \(\nu\), and
a linear section \(s:U\to F_{D-1}\), define
\[
 T_i u=\nu(x_i s(u)),\qquad d=\dim U\le C_{D-1}(V).
\]
Let \(W_0\) span the vectors \(\nu(x_i a)\), \(a\in A\), and the
images of \(T_i^2-T_i\) and \(T_iT_j-T_jT_i\). Let \(W\) be the
least subspace containing \(W_0\) and invariant under every \(T_i\).
Then
\[
 \boxed{R_\infty=\nu^{-1}(W)=R+s(W).}                 \tag{1}
\]

**Proof of the first inclusion.** For \(f=s(u)\), set
\(a_i=s(T_i u)\) and \(r_i=x_i f-a_i\in R\). In the Boolean ring,
\[
 x_i a_i-a_i=r_i-x_i r_i,\qquad
 x_i a_j-x_j a_i=x_jr_i-x_ir_j.
\]
The left sides have degree at most \(D\), even though the displayed
right sides may have terms of degree \(D+1\). Their normal forms give
the idempotence and commutator defects. Alias defects also come from
\(L_D(R)\). If \(r\in R_\infty\), then \(s\nu(r)-r\in R\), so
\(s\nu(r)\in R_\infty\cap F_{D-1}\) and its variable multiples belong
to \(R_\infty\). Hence \(\nu(R_\infty)\) is invariant and contains
\(W\). This proves \(R+s(W)\subseteq R_\infty\).

**Proof of the reverse inclusion.** On \(Q=U/W\), the descended
operators \(\overline T_i\) commute and are idempotent. Alias defects
give, for every \(f\in F_{D-1}\),
\[
 \overline T_i\pi\nu(f)=\pi\nu(x_i f).
\]
Put \(e=\pi\nu(1)\). Induction on a squarefree monomial's degree now
gives
\[
 f(\overline T)e=\pi\nu(f)\qquad(f\in F_D).          \tag{2}
\]
This induction, rather than just the linear monomials, is needed at
higher degree. Since \(F_{D-1}\) surjects onto \(Q\), \(e\) is cyclic.
The map \(B\to Q\), \(f\mapsto f(\overline T)e\), therefore has a
multiplication-invariant kernel. Its intersection with \(F_D\) is
\(\nu^{-1}(W)\) by (2). This intersection is \(L_D\)-stable, proving
the reverse inclusion by leastness. No requirement \(s\nu(1)=1\) was
used.

## 2. Exact point readout and costs

Commuting idempotents split \(Q\) into their joint zero/one eigenspaces.
Each nonzero component has dimension one because \(e\) is cyclic.
Consequently these components correspond bijectively to the Boolean
zeros of \(R_\infty\), which are exactly the zeros of \(R\): every
step of \(L_D\) preserves that zero set. Thus
\[
 |Z(R)|=\dim Q\le C_{D-1}(V).
\]
Successive kernels of \(\overline T_i\) and \(\overline T_i-I\)
recover the points by linear algebra without listing \(2^V\) assignments.
The empty zero set is allowed and gives \(Q=0\).

After acquisition of an input basis, precomputing normal forms of all
\(C_D\) monomials and producing the final row basis costs \(O(C_D^3)\)
coefficient-bit operations. Alias and operator construction, all
commutator columns, invariant closure, and spectral splitting fit
\[
 O\!\left(C_D^3+V^2C_{D-1}^3+VC_{D-1}^3\right).
\]
The queue for \(W\) contains at most \(d\) independent vectors. Explicit
indices add logarithmic factors, yielding a conservative
\(\widetilde O(V^{3D})\) bound for fixed \(D\) and \(V\ge1\).
Reading the input, acquiring its basis, and verifying arithmetic
candidates are additional charged tasks. The exponent depends on \(D\);
this is not a polynomial bound when \(D\) grows without control.

Without flatness, a persistent \(F_{D+1}\) worklist stores at most
\(C_{D+1}\) independent rows and multiplies at most \(C_D\) independent
low rows by each variable. With \(I\) supplied rows, dense elimination
costs \(O((I+VC_D)C_{D+1}^2)\), plus input reading and index handling.
After input-basis acquisition this is conservatively
\(\widetilde O(V^{3D+3})\). Polynomial termination for fixed degree
still supplies no useful arithmetic rank or flatness guarantee.

## 3. Acquiring a richer boundary space

Let \(S\subseteq F_3(x)\) be the full sound space retained by a
quadratic worklist, including its cubic rows. For affine factor-bit
forms \(f_i(x)\), substitute \(y_i\mapsto f_i\) and acquire
\[
 R_B^{(3)}=\{g\in F_3(y):g(f_1,\ldots,f_\alpha)\in S\}.
\]
This kernel uses all of \(S\), not only \(S\cap F_2\). Cubic image
coordinates absent from the stored source table remain independent
residual coordinates; deleting them would create false kernel relations.
If some original quadratic generators were not inserted before a source
cap, they must be added explicitly and charged before interpreting the
source as containing them.

Boundary \(L_3\) inference is sound and lifts into the global least
degree-three closure of a containing source, by the same filtered
substitution argument as the quadratic projection theorem. It need not
lie in the old global \(L_2\) closure. Flatness at degree three gives at
most \(C_2(\alpha)\) candidates, a different sufficient condition from
the former degree-two bound \(\alpha+1\).

Simply raising the closure degree of previously acquired quadratic
boundary equations preserves every Boolean zero of those equations.
The full cubic source is therefore a specific way to seek additional
information, before doing the higher-degree completion.

## 4. Bounded implementation checks

[degree_flat_completion.py](../code/degree_flat_completion.py) implements
the degree worklist, repair, and spectral readout with declared caps.
Its [independent checker](../code/check_degree_flat_completion.py) compares
the resulting spans with repeated degree closure and literal zero sets.
The [saved checks](../code/results/degree-flat-completion-checks.json)
contain 236 cases: 234 flat and two nonflat. They include 217 nontrivial
repairs, 73 nonliteral representatives of the unit, 4,117 replayed row
certificates, and sixteen separate resource exits. The degree-three,
nine-variable zero-high-monomial model has 46 points: a sixteen-candidate
limit rejects it, whereas its declared flat-readout limit accepts it.

The controls also record exact dimensions at 1,024 and 2,048 observed
bits, without allocating those matrices. Degree-four column counts are
45,723,987,201 and 732,293,847,553 respectively. Polynomial dimension at a
fixed degree is distinct from feasible dense storage at those sizes.

The implementation's selected bit-work and logical array bounds are not
full Python running-time or allocator-memory measurements. Certificates,
source acquisition, and separate phase ledgers remain explicit. These
bounded controls prove neither arithmetic completeness nor a success
probability. Reproduce the controls with:

```sh
python3 code/check_degree_flat_completion.py --output code/results/degree-flat-completion-replay.local.json
```
