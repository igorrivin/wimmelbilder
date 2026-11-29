# Reading the full sign support of an acquired order fiber

For the actual generated order in the
[order-fiber reader](order-fiber-square-readout.md), every residue fiber
over the public root is a split reduced algebra. Its points form a
subset of the $2^k$ sign assignments to the supplied global square
roots. An algorithm can inspect the entire occupied prefix tree using
at most $O(kd)$ exact quotient-index tests, where $d$ is the field degree.
It need not enumerate all $2^k$ assignments.

The resulting factor test has an exact failure law. If the two fixed
prime supports are not translates of one another, it always factors.
If they are translates, its conditional failure probability is

$$
                  \frac{|\mathrm{Stab}(S)|}{2^k}
       \le \min\left\{1,2^{v_2(a_0)-k}\right\},
$$

where $a_0=|S|$ is the acquired common initial fiber dimension.
In particular $a_0<2^k$ suffices for factor probability at least
one half. This strengthens the earlier single-path sufficient
condition $2^k\ge2a_0$. It supplies a new readout for the same input
package; it does not acquire the global roots or prove that a source
produces a nonfull fiber at a useful rate.

## 1. The actual generated order has split reduced fibers

Use the input and the complete public-conditioning convention of the
[order-fiber construction](order-fiber-square-readout.md#1-actual-input-and-the-private-root-law).
Thus $N=pq$ for distinct odd primes, $F$ is monic irreducible of
degree $d$, $F(1)\equiv0\pmod N$, and

$$
 K=\mathbb Q(\alpha),\qquad
 \beta_i^2=A_i(\alpha),\qquad A_i(1)\equiv R_i\pmod N.
$$

The $R_i$ are units, and saved roots $X_i^2=R_i\bmod N$ have
independent uniform sign vectors at the two primes, conditional on
all public preparation. Assume $k\ge1$. All roots, their rational
coordinates and the coordinate ordering are acquired publicly before
the saved signs are used.

Construct exactly

$$
 \mathcal O=\mathbb Z[\alpha,\beta_1,\ldots,\beta_k],
 \qquad I_0=N\mathcal O+(\alpha-1)\mathcal O.
$$

The polynomial-time lattice construction in the preceding note
acquires this order and its multiplication table. The qualifier
“exactly” matters: the following generation assertion is not being
made for an arbitrary larger order.

For $\ell=p$ or $q$, the algebra

$$
                    \mathcal R_\ell=\mathcal O/(\ell,\alpha-1)
$$

is generated over $\mathbb F_\ell$ by the $\beta_i$ images. Therefore
it is a quotient of

$$
 \mathbb F_\ell[T_1,\ldots,T_k]/
                 (T_i^2-R_i:1\le i\le k).
$$

Choose a reference root $r_{i,\ell}$ of each $R_i$ in $\mathbb F_\ell$
for the proof only. Since $\ell$ is odd and $R_i\ne0$, the two roots
are distinct. Repeated polynomial CRT identifies the displayed
algebra with $\mathbb F_\ell^{\,2^k}$. Every ideal of a finite product
of fields is obtained by deleting some factors. Consequently there
is a uniquely determined support $S_\ell\subseteq\mathbb F_2^k$,
relative to the reference roots, such that

$$
             \mathcal R_\ell\simeq\mathbb F_\ell^{\,S_\ell},
 \qquad \beta_i(s)=(-1)^{s_i}r_{i,\ell}.
$$

Both supports are nonempty: multiplication by $\alpha-1$ on an
order basis has determinant $(-1)^dF(1)$, which is zero modulo
each prime. Thus its cokernel is nonzero. Their sizes are the
additive fiber dimensions, and satisfy

$$
                         1\le |S_\ell|\le\min(d,2^k).
$$

The initial HNF-index operation either returns a proper factor
from unequal dimensions or acquires

$$
                         |S_p|=|S_q|=a_0.
$$

Everything in this initial step is public and independent of the
saved signs. Reducedness here is a consequence of the actual
generators; it is not a premise about $F\bmod\ell$ or a claim that
the power order is locally maximal.

## 2. The complete occupied prefix tree is acquired in polynomial work

Write the saved roots relative to the proof-only references as

$$
                X_i=(-1)^{U_{\ell,i}}r_{i,\ell}
                    \quad\text{in }\mathbb F_\ell.
$$

Conditional on the complete public transcript, $U_p,U_q$ are
independent uniform vectors in $\mathbb F_2^k$. The supports in
coordinates normalized by the saved roots are

$$
                         T_\ell=S_\ell+U_\ell.
$$

For a binary prefix $v=(v_1,\ldots,v_j)$, define the actual ideal

$$
 I_v=I_0+
       \sum_{i=1}^j(\beta_i-(-1)^{v_i}X_i)\mathcal O.
$$

Its $\ell$-fiber has dimension

$$
             a_\ell(v)=|\{s\in T_\ell:s_1=v_1,\ldots,s_j=v_j\}|.
$$

These equalities follow from the split algebra, but the algorithm
does not acquire its prime-field decomposition or the reference
roots. It acquires $I_v$ by integer HNF, computes its index
$p^{a_p(v)}q^{a_q(v)}$, and applies the existing exact
dimension-or-factor operation.

Start with the empty prefix. At each level, split every retained
prefix into its two children.

- Unequal child dimensions give a proper factor, and the algorithm stops.
- A common zero dimension discards that child.
- A common positive dimension retains that child, its ideal and its prefix.

The two child ideals are comaximal in the parent quotient because
$2X_i$ is a unit and
$(\beta_i-X_i)(\beta_i+X_i)=0$ there. Their dimensions sum to the
parent dimension. Unlike the single-path operation, this algorithm
retains both occupied children; it needs no zero-child fallback.

On every history before a factor is found, the occupied prefixes
partition each initial support into disjoint nonempty sets.
There are therefore at most $a_0\le d$ retained prefixes at each
level. At most $2ka_0$ child ideals are tested. At depth $k$, every
retained leaf has common dimension one.

Each ideal contains $N\mathcal O$. To compute a child, preserve an
integer basis of the parent ideal and append the multiplication
columns for its new generator. Only the newly appended columns may
be reduced modulo $N$; reducing the whole ideal basis would lose the
necessary $N\mathcal O$ lattice. HNF and determinant calculations
have polynomial binary cost in the acquired order table, $n$, and
$d$. Prefix storage has at most $O(kd)$ entries. Thus the whole
tree costs polynomial work in the expanded input, including the
supplied global-root coordinates. No scan of $2^k$ signs, field
factorization modulo the unknown primes, or new square-root
acquisition is hidden in this statement.

## 3. Exact failure and the stabilizer bound

If $T_p=T_q$, every prefix has the same count at both primes,
so no test in the tree factors $N$. Conversely, if $T_p\ne T_q$,
some complete sign vector belongs to exactly one support. Its
prefix path cannot have been discarded at a common zero child.
Either an earlier prefix already has unequal dimensions, or its
depth-$k$ leaf does. The algorithm therefore returns a proper
factor. Hence

$$
       \{\text{tree fails}\}=\{S_p+U_p=S_q+U_q\}.
$$

The relative vector $U_p+U_q$ is uniform on $\mathbb F_2^k$.
If $S_q$ is not a translate of $S_p$, the failure probability is
zero. Otherwise the translations carrying $S_p$ onto $S_q$
form one coset of

$$
           \mathrm{Stab}(S_p)=
           \{u\in\mathbb F_2^k:S_p+u=S_p\}.
$$

This is a binary linear subspace. If its dimension is $r$, the
exact conditional failure probability is $2^{r-k}$.

A nonempty set stable under this subspace is a disjoint union of
its cosets. Therefore $2^r$ divides $a_0$, and

$$
 \Pr(\text{failure}\mid\text{complete public data})
       \le \min\left\{1,2^{v_2(a_0)-k}\right\}
       \le \min\left\{1,\frac{a_0}{2^k}\right\}.
$$

If $a_0<2^k$, the stabilizer cannot be the whole space. Thus
failure is at most $1/2$ without requiring $a_0\le2^{k-1}$.
If $a_0$ is odd, the stabilizer is trivial, giving failure at
most $2^{-k}$. The zero probability in the nontranslate case
and the exact stabilizer probability in the translate case
are both included in these bounds.

The proof conditions on the public order, roots and source data
before any private readout. It then counts the original full
joint sign law once. It never treats different branches, subset
products or reused coordinates as independent fresh trials.

On a failure transcript, the algorithm has acquired the common
normalized support as a list of $a_0$ leaves. Its stabilizer can
also be acquired in polynomial work: fix one leaf, test the at
most $a_0$ translations carrying it to another leaf against the
whole list, and perform binary linear algebra on the successful
translations. This is a description of the already observed
failure geometry, not an extra chance of factoring that batch.

## 4. What further parity queries cannot add

For a parity row $e\in\mathbb F_2^k$, the normalized root product
$\prod_i(\beta_i/X_i)^{e_i}$ evaluates at a support point $s$ as
$(-1)^{e\cdot s}$. Thus every sequence of parity-value constraints
cuts the supports by the same affine binary equations.

If the full tree failed, the two normalized supports are equal.
Every further parity restriction then has equal counts at the
two primes. This remains true if the parity rows are selected
adaptively from the recorded prefix data, or are nonlinear choices
of rows followed by linear parity tests. Reusing subset products
cannot repair this failure within the same quotient-dimension
test interface. This is an exact statement about these tests,
not a lower bound for arbitrary factoring algorithms.

The final dimension-one quotients do give scalar retractions,
but they were selected using the saved roots. At leaf $v$, the
image of $\beta_i$ is exactly $(-1)^{v_i}X_i$. Comparing that
image with the same $X_i$ gives a global sign and no additional
factor chance. It must not be called a newly acquired public
root independent of the private batch.

At the limiting case $a_0=2^k$, both supports are the whole cube.
The tree fails for every private sign assignment, and every
parity restriction has matching dimensions. The quotient is then
the full split quadratic tensor at both primes. A general
procedure that supplied an independent public scalar retraction
even for one quadratic algebra
$(\mathbb Z/N\mathbb Z)[T]/(T^2-R)$ would supply a square root of
an arbitrary given quadratic residue $R$. Comparing that root
with a previously hidden uniform root of $R$ factors $N$ with
probability one half. This reduction explains why such a
retraction is a substantive arithmetic operation, not a free
consequence of splitness. It is not an impossibility theorem.

## 5. Whole-proposal cost and the remaining source event

The initial quotient and the test $a_0<2^k$ are acquired in
polynomial work. The latter can be compared using the binary
representation of $a_0$ and $k$; its statement does not require
an exponential enumeration. A proposal that fails this gate may
restart. Any initial unequal-dimension factor exit is retained.

Suppose every fresh complete public proposal, conditional on the
preceding history, has expected charged work at most $\mu$,
including all failed source attempts, global-square acquisition,
order construction, the initial index and the entire occupied
tree when run. Suppose the probability that it reaches a
nonfull equal fiber is at least $\rho>0$. The private-root law
must remain valid conditional on that public event. The tree
then contributes factor probability at least $\rho/2$; earlier
proper-factor exits only help. Conditional-cost summation gives

$$
                       \mathbb E[\text{total work}]
                                      \le\frac{2\mu}{\rho}.
$$

No independence between a proposal's work and its success is
required. The necessary history-uniform proposal bounds are
explicit. More detailed source information can use the actual
stabilizer failure law or the acquired $v_2(a_0)$ bound instead.

The unresolved arithmetic acquisition is now stated precisely:
supply the global roots with independent original seed parities
and a nonfull generated-order fiber at a proved paid rate.
The dimension bound $a_0\le d$ guarantees nonfullness whenever
$2^k>d$, but the actual test can pass below that sufficient
root count. Neither splitness nor the number of formally written
subset products proves the source event.
