# A strictly stronger cubic rule without degree-four columns

The [incremental quadratic worklist](incremental-quadratic-saturation.md)
multiplies only rows of degree at most two. A different sound rule can also
multiply a cubic row by a variable when Boolean reduction leaves degree
at most three. This rule is strictly stronger, even on a four-variable
one-generator system already saturated by the earlier operator.

The strict example is checked in
[CubicDegreeDrop.lean](../formalization/Wimmelbilder/CubicDegreeDrop.lean).
The general eligibility test and algorithmic bounds below are ordinary
proofs. No implementation, multiplication experiment, useful-rank theorem
or factoring rate is supplied for this stronger rule.

## 1. Exact eligibility without allocating degree four

Work in the squarefree Boolean algebra and let \(F_d\) be its degree
filtration. Fix coordinate \(x_i\). Define
\[
 K_i=F_2+\operatorname{span}\{x_ix_jx_k:j,k\ne i,\ j<k\}
       \subseteq F_3.                                      \tag{1}
\]
For every \(f\in F_3\),
\[
                 x_if\in F_3\quad\Longleftrightarrow\quad f\in K_i.
                                                               \tag{2}
\]
Indeed, a cubic monomial containing \(i\) stays cubic after multiplication
by \(x_i\). A cubic monomial not containing \(i\) gives a quartic with
support \(T\cup\{i\}\). Different such cubic supports \(T\) give different
quartics, so none can cancel another. Lower-degree terms cannot contribute
to quartic coefficients. Thus (2) is exactly the vanishing of a specified
subset of the existing cubic coordinates; no quartic matrix is necessary.

Given a persistent row space \(S\subseteq F_3\), its eligible rows are
\(S\cap K_i\). They are not necessarily individual rows in an arbitrary
basis of \(S\). To acquire their full span, eliminate with forbidden
cubic columns above all columns of \(K_i\), and take the rows whose pivots
are in \(K_i\). Merely testing the old basis vectors individually can
miss eligible combinations.

The stronger operator is
\[
             P(S)=S+\sum_i x_i(S\cap K_i)\subseteq F_3.     \tag{3}
\]
It is monotone, inflationary and sound on the same original solution set.
It differs from both \(L(R)\) and an unrestricted rule allowing products
with degree-four intermediates. The words "degree-three inference" must
specify which of these multiplication rules is intended.

## 2. A strict four-variable certificate

Let
\[
 g=y+z+w+yz+xw+yw+zw,
 \qquad R=\langle g\rangle.                               \tag{4}
\]
The squarefree products are
\[
\begin{aligned}
 xg&=xy+xz+xyz+xyw+xzw,\\
 yg&=y+xyw+yzw,\\
 zg&=z+xzw+yzw,\\
 wg&=w+xw+yzw.
\end{aligned}                                            \tag{5}
\]
Their cubic coefficient rows, in column order \(xyz,xyw,xzw,yzw\), are
\[
 \begin{pmatrix}
 1&1&1&0\\
 0&1&0&1\\
 0&0&1&1\\
 0&0&0&1
 \end{pmatrix}.                                          \tag{6}
\]
This matrix has zero kernel. In particular no nonzero combination of the
four products cancels every cubic coefficient. Consequently
\[
 (R+xR+yR+zR+wR)\cap F_2=R,
 \qquad L(R)=R.                                          \tag{7}
\]
The earlier low-row worklist is already at its fixed point.

Nevertheless the cubic row
\[
 r=(x+y+z)g=y+z+xy+xz+xyz                                 \tag{8}
\]
belongs to its persistent cubic space. Its only cubic monomial contains
\(x\), so it is eligible under (2). Boolean multiplication gives
\[
 xr=xyz,
 \qquad r+xr=y+z+xy+xz=(1+x)(y+z)=:q.                    \tag{9}
\]
Thus (3) acquires a new quadratic. It is not a constant multiple of
\(g\): at \((x,y,z,w)=(0,0,0,1)\), \(g=1,q=0\), forcing that constant
to zero, while at \((0,1,0,0)\), \(q=1\). Soundness follows either by
(8)–(9) or direct substitution on the genuine solutions of \(g=0\).

The Lean module checks all four pointwise normal forms (5), the explicit
coefficient-map kernel in (6), both successive identities (8)–(9),
soundness, and the strict span test. Interpreting these squarefree
coefficient rows as the filtered row-space statement (7) is an ordinary
linear-algebra argument; no Gaussian implementation is formalized.
The example was selected by a bounded algebra scout, then reduced to
these exact identities. It is not an arithmetic success-frequency model.

## 3. An explicit polynomial algorithm for the stronger rule

An incremental implementation of (3) can avoid rebuilding every
intersection, at a higher polynomial cost than the low-row worklist.
Maintain:

- one immutable-pivot global echelon basis of \(S\) in the \(C_3\) columns;
- for each variable \(i\), an auxiliary echelon basis of the same space,
  ordered with forbidden cubic columns first;
- a queue of pairs \((i,f)\), appended whenever the \(i\)-th auxiliary
  basis inserts a new row with pivot in \(K_i\).

Feed every newly independent global row into every auxiliary basis.
Each auxiliary basis has permanent distinct pivots. Its allowed-pivot
rows always span \(S\cap K_i\), by the same leading-pivot argument used
for the quadratic worklist. Process each queued pair once: form \(x_if\)
and insert it globally, propagating a new global pivot to the auxiliary
bases. Stop only after all these products have been processed.

At that point \(x_i(S\cap K_i)\subseteq S\), so \(P(S)=S\).
Every inserted row lies in every \(P\)-stable extension of the initial
space: an eligible combination in the current space remains eligible in
any containing space. Induction therefore proves that the result is the
least fixed point of (3). A resource stop is a partial sound space, not a
fixed-point certificate.

For \(V\ge1\),
\[
 \dim K_i=C_2+\binom{V-1}{2}.
\]
Hence there are at most
\[
 V\left(C_2+\binom{V-1}{2}\right)=O(V^3)                 \tag{10}
\]
queued products, and at most \(VC_3\) auxiliary row insertions. Elementary
dense elimination therefore gives a conservative bound
\[
 O\!\left(\left[I+V(C_2+\tbinom{V-1}{2})+VC_3\right]C_3^2\right)
                                                               \tag{11}
\]
coefficient-bit work for \(I\) supplied source rows. After initial basis
compression this is \(O(V^{10})\), with monomial construction and index
work adding logarithmic or smaller polynomial overhead. The \(V\)
auxiliary coefficient bases use \(O(VC_3^2)=O(V^7)\) bits. Input
acquisition, explicit traces and expanded original-generator certificates
remain separately charged. No fast matrix-multiplication assumption is
used, and there is no allocation of the full degree-four monomial space.

## 4. The arithmetic target is unchanged

The strict certificate shows why a low-row fixed point need not settle
all bounded-degree alternatives. It does not show that the stronger rule
reaches small first-factor rank on public multiplication systems.
The currently declared arithmetic worklist uses the earlier rule; its
results must not be attributed to (3). Broader arithmetic families,
completed versus capped queues, projected readout and full costs are the
next evidence needed for that existing implementation.

Rule (3) is an explicit unimplemented alternative if the earlier rule
stalls. A general theorem still needs useful projected rank, or a
sufficient conditional cost/success ratio, on every promised input.
Neither the finite strict example nor a polynomial fixed-point bound
supplies that acquisition premise.

## 5. Subsequent shared-basis improvement

The [implementation plan](eligible-cubic-implementation-plan.md) improves
the full auxiliary-basis construction in Section 3 by sharing one
globally reduced basis. Each variable then needs only a restricted
kernel with at most $V^2-V+2$ rows. Exact systematic-basis updates give
$\widetilde O(IC_3^2+V^9)$ work and
$\widetilde O(IC_3+V^6)$ coefficient/provenance storage. The dynamic
primitive has bounded exact checks; the full arithmetic engine is still
a proposed implementation. A separately acquired
[arithmetic cubic witness](higher-boundary-completion.md) demonstrates a
strict new quadratic consequence of eligible multiplication, without
constituting a complete run of this engine.
