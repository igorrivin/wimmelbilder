# Pooling square certificates from different quadratic fields

Independently acquired quadratic blocks can be combined without forcing
them into one number field. Each block first supplies its norm-kernel
rows. A gcd-tested integral normalization then turns each such row into
an actual public square root twisted by an integer rational squareclass.
One rational squareclass calculation pools these twists and the public
discriminant roots of every block. It acquires all certificates in this
pooled family in polynomial work in the written inputs.

The exact dimension is

$$
 w+\dim D-\dim A,
$$

where $w$ is the total norm-kernel dimension, $D$ is the span of the
discriminant classes, and $A$ is the span of those classes together with
the acquired twists. In particular, a new helper discriminant in
$A\setminus D$ gives one new parity in the existing saved seeds. This
is a concrete, verifiable rank gain; no rate of acquiring that helper
is asserted. All blocks and unsuccessful acquisitions remain paid.

## 1. Acquired block data and the first pass

Let $N=pq$ be a product of distinct odd primes. The algebraic
construction below only needs an odd modulus; the semiprime hypothesis
is used for the final probability statement. Supply finitely many
blocks, indexed by $b$. Block $b$ consists of

$$
 K_b=\mathbb Q[\lambda_b],\qquad
 f_b(X)=X^2-\tau_bX+\nu_b,\qquad
 \Delta_b=\tau_b^2-4\nu_b\notin\mathbb Q^2,
$$

with $\tau_b,\nu_b\in\mathbb Z$, together with a public residue
$L_b$ satisfying $f_b(L_b)=0\pmod N$. Require

$$
 \delta_b=2L_b-\tau_b\text{ to be a unit modulo }N.
$$

Thus $\delta_b^2=\Delta_b\pmod N$, and $\Delta_b$ is also a
unit modulo $N$. These are actual tests. A proper gcd is a factor
exit; a full gcd supplies no inverse and is outside this branch.

Each original row in the block is a supplied nonzero element with an
actual legal expression

$$
 r_{b,i}=\frac{P_{b,i}(\lambda_b)}{S_{b,i}(\lambda_b)},
 \qquad P_{b,i},S_{b,i}\in\mathbb Z[X],
 \qquad \gcd(S_{b,i}(L_b),N)=1.
$$

Require its image $R_{b,i}=P_{b,i}(L_b)/S_{b,i}(L_b)$ to be a
unit. The field coordinates and the displayed expression are checked
to agree. No unit condition on the rational norm of the denominator
is required.

Compute the exact rational squareclass kernel of
$\mathrm{Nm}_{K_b/\mathbb Q}(r_{b,i})$ using the
[gcd-free algorithm](quadratic-squareclass-kernel.md#2-rational-squareclasses-without-integer-factorization).
Let $B_b$ be a binary basis matrix, with $w_b$ columns. Its actual
products are

$$
 \gamma_{b,j}=\prod_i r_{b,i}^{(B_b)_{ij}},
 \qquad \mathrm{Nm}(\gamma_{b,j})\in\mathbb Q^{\times2}.
$$

The block diagonal matrix $B$ formed from the $B_b$ has $w=\sum_b w_b$
independent columns in the total original row space. This first pass is
performed separately in each field. It is not claimed to find every
possible relation in a compositum of the fields.

For the private readout, assume the saved roots of all original
$R_{b,i}$, conditional on the complete public transcript, are independent
and uniform on their complete fibers. Independent block sources with
public-only subsequent tests retain this law. Publishing an extra root
or making a choice from a saved root must be included in that source-law
audit; the algorithm does not manufacture fresh independent fibers.

## 2. An integer unit twist for every norm-kernel row

Fix one $\gamma=\gamma_{b,j}$, and omit the block index. Multiplying
its original supplied expressions gives

$$
 \gamma=P(\lambda)/S(\lambda),\qquad
 S(L)\text{ a unit},\qquad \gamma(L)\text{ a unit}.
$$

Put

$$
 \alpha=\gamma S(\lambda)^2=P(\lambda)S(\lambda)
     \in\mathbb Z[\lambda].
$$

Its norm is an integer and a nonzero rational square:

$$
 \mathrm{Nm}(\alpha)
     =\mathrm{Nm}(\gamma)\mathrm{Nm}(S(\lambda))^2=s^2.
$$

A rational square that is an integer has an integer square root.
An exact integer square test therefore acquires $s\in\mathbb Z_{>0}$.
Also acquire the integer $t=\mathrm{Tr}(\alpha)$. The quadratic
characteristic identity gives

$$
 \alpha^2-t\alpha+s^2=0,
 \qquad
 \alpha(t\pm2s)=(\alpha\pm s)^2.
$$

Set $\kappa_+=t+2s$ and $\kappa_-=t-2s$. At any prime
$\ell\mid N$, these two integers cannot both vanish. If they did,
oddness of $\ell$ would give $t=s=0\pmod\ell$, and the displayed
equation would force $\alpha(L)^2=0\pmod\ell$. But
$\alpha(L)=\gamma(L)S(L)^2$ is a unit.

Consequently one gcd test suffices to choose a sign or factor:

1. If $\gcd(\kappa_+,N)$ is proper, return that factor.
2. If it is one, choose $\kappa=\kappa_+$ and $\rho=\alpha+s$.
3. If it is $N$, choose $\kappa=\kappa_-$ and $\rho=\alpha-s$.
   The argument at every prime divisor proves this $\kappa$ is a unit.

This also handles $\kappa_+=0$ literally. There is no division by
a zero trace expression. On the nonfactor branch $\kappa$ is a
nonzero integer unit, and the explicitly acquired public residue

$$
 a=\rho(L)/S(L)
 \quad\text{satisfies}\quad
 a^2=\gamma(L)\kappa\pmod N.
$$

Every division here uses the original unit denominator $S(L)$.
In particular $a$ is a unit. This normalization avoids specializing
the possibly illegal rational denominators in a different formula
for a field square root. It needs neither a maximal order nor a
local root computation. Even the discriminant inverse is unnecessary
for this step; that gate is used for the pooled discriminant columns.

Perform this construction for all $w$ rows. Write the resulting
integer twists and public twisted roots as $\kappa_j,a_j$, so that

$$
 a_j^2=G_j\kappa_j\pmod N,
 \qquad G_j=\prod_{b,i}R_{b,i}^{B_{(b,i),j}}.
$$

## 3. One rational calculation across all fields

Apply the rational squareclass algorithm to the complete list

$$
 \kappa_1,\ldots,\kappa_w,\Delta_1,\ldots,\Delta_m.
$$

Here $m$ is the number of supplied blocks; a block may be used only
as a discriminant helper. Negative integers retain the sign row.
Pairwise-coprime nonsquare bases need not be factored or made squarefree.

For each returned binary relation $(e,f)$, acquire the positive integer
$q_{e,f}$ by the exact square test

$$
 q_{e,f}^2=
       \prod_{j=1}^{w}\kappa_j^{e_j}
       \prod_{b=1}^{m}\Delta_b^{f_b}.
$$

The product on the right is a nonzero integer and a unit modulo $N$.
Hence $q_{e,f}$ is also a unit. The public residue

$$
 \widetilde d_{e,f}
      =\frac{\prod_j a_j^{e_j}\prod_b\delta_b^{f_b}}{q_{e,f}}
       \pmod N
$$

therefore satisfies

$$
               \widetilde d_{e,f}^{2}=\prod_jG_j^{e_j}.
$$

All factors in this identity have already been acquired. No map from
the compositum of the $K_b$ is required. Indeed, different supplied
specializations need not agree on an abstract intersection of their
fields; the displayed modular identity is valid regardless.

Return to the original binary parities exactly. For each original
coordinate $i$, let

$$
 z_i=\sum_j B_{ij}e_j,\qquad
 b_i=z_i\bmod2,\qquad c_i=\lfloor z_i/2\rfloor.
$$

Then

$$
 d_{e,f}=\widetilde d_{e,f}\big/\prod_iR_i^{c_i},
 \qquad d_{e,f}^2=\prod_iR_i^{b_i}\pmod N.
$$

The last denominator is a unit. Verify this final equation by exact
modular arithmetic. Gaussian elimination on the projected kernel
generators selects a basis of the original binary parities, retaining
their actual witnesses $(e,f)$ and roots. A basis can be selected
from the projected generating list, so this step needs no search over
combinations or subsets.

Relations with $e=0$ are helper-only identities. They contribute no
saved-seed direction. They may produce an additional factor by a
public gcd comparison, but no automatic probability is attached to
that public comparison.

## 4. Exact rank and a verifiable local gain

Let $\mathcal Q=\mathbb Q^\times/\mathbb Q^{\times2}$, viewed as
an $\mathbb F_2$ vector space. Define the actual map

$$
 T:\mathbb F_2^w\oplus\mathbb F_2^m\longrightarrow\mathcal Q,
 \qquad T(e,f)=\sum_j e_j[\kappa_j]+\sum_bf_b[\Delta_b].
$$

Let $D$ be the span of the discriminant classes and $A=\mathrm{im}(T)$.
The algorithm above acquires both ranks by its finite rational matrix.
Put

$$
 U=\{e: \sum_j e_j[\kappa_j]\in D\}.
$$

Projection of $\ker T$ onto the first summand has image $U$ and
vertical kernel of dimension $m-\dim D$. Rank-nullity consequently
gives the exact equality

$$
 \dim U=(w+m-\dim A)-(m-\dim D)
            =w+\dim D-\dim A.
$$

The first-pass matrix $B$ is injective on $\mathbb F_2^w$, so the
returned original-parity space has this same dimension. The theorem
is exact for the certificate family just defined. It is not a claim
that every globally square product in an unconstructed compositum
has passed the separate blockwise norm tests.

For a more general supplied seed-incidence map $\Pi$ on the original
row space, replace this dimension by

$$
 \dim\Pi(BU)=\dim U-\dim(U\cap\ker(\Pi B)).
$$

This is also acquired by binary elimination. Helper-only or copied
directions are charged by this last kernel; they are not counted as
new independent saved seeds. The independent-block source of Section 1
has identity incidence and hence no such loss.

Now acquire one more discriminant helper with class $d_{\mathrm{new}}$,
but use none of its private rows. The existing $w$ is unchanged. The
increment in the acquired parity dimension is

$$
 \bigl(\dim(D+\langle d_{\mathrm{new}}\rangle)-\dim D\bigr)
 -\bigl(\dim(A+\langle d_{\mathrm{new}}\rangle)-\dim A\bigr).
$$

Since $D\subseteq A$, this is either zero or one. It is exactly one
if and only if

$$
                    d_{\mathrm{new}}\in A\setminus D.
$$

The membership tests are executable, and the same kernel calculation
acquires the new root. It is a new direction in the old independent
saved seeds, not a private root copied from the helper. Under a
noninjective seed-incidence map the gain must instead be tested after
that projection.

More generally, suppose a new block contributes $u$ first-pass rows.
If the discriminant span grows by $\epsilon\in\{0,1\}$ and the
augmented span grows by $a$, then

$$
                  \dim U_{\mathrm{new}}-\dim U=u+\epsilon-a\ge0,
$$

because $a\le u+\epsilon$. The original certificates are preserved.
Thus independently acquired blocks can be pooled monotonically;
they need not be discarded because their quadratic fields differ.

## 5. Every operation and private comparison is paid

Include $N$, the field polynomials, all rational coordinates, all
expanded integer expressions $P_i,S_i$, and their list lengths in
the written input size. The first norm computations, rational
squareclass matrices, exact integer square roots, and Gaussian
elimination are polynomial in that size.

For each first-pass row, $P,S$ are products of at most the original
number of factors. Their degrees and coefficient lengths are
polynomially bounded by the expanded input. Reduction modulo the
monic quadratic uses integer arithmetic and adds at most a linear
number of field-coefficient lengths. Thus $\alpha$, its trace and
norm, $s$, and the selected integer $\kappa$ all have polynomial
binary length. Gcd sign selection and every modular evaluation have
polynomial bit cost.

If $W$ is the total written length of the final integer list of
$\kappa_j,\Delta_b$, its gcd refinement has at most $W$ splits,
at most $W$ list entries, and a conservative $O((1+W)^6)$ elementary
bit bound, as in the complete single-field algorithm. Here $W$ is
itself polynomial in the original input. Every output product uses
at most $w+m$ list entries. Its integer square root, modular inverse,
and original-coordinate correction also have polynomial length and
work. At most $w$ independent private-parity certificates are output.

All these choices depend only on public data. Under the full
conditional saved-root law, acquiring $r$ independent useful parity
roots before the first private comparison gives success
$1-2^{-r}$. In particular, a nonzero output gives a proper factor
with probability at least one half. This is the usual relative-sign
calculation; it does not make helper-only comparisons random.

The result supplies a polynomial-cost way to combine actual blocks
and an exact test for a successful helper move. It proves no lower
bound on the probability of $d_{\mathrm{new}}\in A\setminus D$, or
of any other positive rank increment. The next arithmetic acquisition
target can now be this specific rational squareclass alignment,
rather than the stronger demand that independently sampled blocks
share a number field. Every helper proposal, failed gate, and original
block acquisition must be charged in any complete runtime bound.

The [checked finite companions](pooled-quadratic-formalization.md)
derive the actual projected-rank formulas, both descent identities and
their local nonvanishing condition, and the pooled root with its literal
original-parity correction. Integer normalization, gcd acquisition,
rational matrix implementation, bit costs and source laws remain the
ordinary proofs above; the finite statements assert no useful-helper rate.
