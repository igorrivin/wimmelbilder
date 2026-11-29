# One exact contraction acquires the factor sum

The external half-rate integer evaluator can acquire all the information
needed for semiprime factoring in **one marked contraction**, instead of
an adaptive sequence of prefix contractions. The acquired scalar is
$\sigma_1(N)=1+p+q+N$. The total bound remains
$2^{O(n/\sqrt{\log n})}$: this is actual sharing of the readout, not a
polynomial factoring theorem or an improved exponent.

This is a new ordinary adapter to the reviewed
[integer-table evaluator](integer-factoring-half-rate-review.md).
The existing SelectedSummand and SelectedRow programs count Boolean
summands; they are not claimed to implement the marked constructor
below unchanged. No new implementation, external Lean replay or
experiment is reported here.

The [finite marking and digit identities](square-zero-marked-moment-formalization.md)
are locally Lean-checked. The source network, modified table
construction and cost argument below remain ordinary proofs.

A subsequent [direct row constructor](interpolated-top-row-acquisition.md)
removes the internal-state enumeration and grouping search used in
this first adapter. Its explicit coloring and Fourier inverse acquire
each marked row in polynomial work, preserving the same residue and
half-rate bound. The original state-loop argument below remains a
valid baseline.

## 1. A public first-moment marking of the actual source

Preprocess even inputs and perfect squares. Write $N=pq$ for distinct
odd primes $p<q$, let $n=\mathrm{bitlength}(N)$, and use the original
source's public parameters $s=sOf(n)$, digit width $L=pL(s)$ and input
width $W=L^2$. Supply the unconditioned prefix parameters

$$
                             k=W,\qquad y=0.
$$

All $W$ input bits are then free. The actual
[preOK and input weights](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/MulNet.lean)
impose no bit restrictions, and their range guard is true.
The source's
[good_pinned and mulNet_value](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring/blob/c91cc3f4947caca8977e81a5d14244f73b5ae2b1/FactoringAux/MulCount.lean)
identify exactly one good global setting for every ordered factor pair
$(d,N/d)$. There are four of them.

The chosen $s$ is the first with $n\le2^{4s+2}=W$. Consequently
$W\le\max(4,16n)$: the initial width is $4$, and every increment
multiplies it by $16$ while the preceding width was less than $n$.
All raw input numbers and digit marks therefore have $O(n)$ bits.

Use the same source clustering and top grouping as the external
constructor. Each original factor-input gate and each of its digit
coordinates belongs to exactly one top group $\gamma$. For a local
state $z_\gamma$, define $d_\gamma(z_\gamma)$ to be the sum of its
factor-input digits with their original binary place values. More
explicitly, an input gate $r$ contributes

$$
       \sum_{i'<ph(s)}u_{r,i'}\,2^{L(r+pA(s)i')}.
$$

The original digit enumeration gives each position $0,\ldots,L-1$
once. Hence, on every assembled global state $z$,

$$
                         \sum_\gamma d_\gamma(z_\gamma)=P(z).
$$

This is unique ownership of input digits, not a claim about independent
local states or about the unknown factor. Computing a local mark uses
the existing state decoder and polynomially many $O(n)$-bit operations.

## 2. An explicit integer table, without a jet oracle

Put $R=2^{n+3}$. For a top-group boundary row $\theta$, let
$b_\gamma(z,\theta)\in\{0,1\}$ be the original acquired summand: the
local state, all within-group conditions and its boundary labels pass.
Replace that row by the canonical integer

$$
\widetilde F_\gamma(\theta)=
\left[
 \sum_z b_\gamma(z,\theta)\bigl(1+R\,d_\gamma(z)\bigr)
\right]_{R^2},
$$

where $[\,\cdot\,]_{R^2}$ denotes the residue in $[0,R^2)$.
Use the original state loop and reduce the accumulator after each
addition. The resulting tables are explicitly written nonnegative
integer tables of the same vertex count and edge width as before.
No new internal state or tensor index is introduced.

Contraction is a polynomial in the table entries with integer
coefficients. Reduction modulo $R^2$ commutes with its sums and
products. The source's ordinary coarsening and clique identities
likewise hold over a commutative ring. Thus, if $V$ is the exact
integer value of the marked clique,

$$
\begin{aligned}
V
&\equiv \sum_{\text{good }z}
           \prod_\gamma\bigl(1+R\,d_\gamma(z_\gamma)\bigr)\\
&\equiv \sum_{\text{good }z}\bigl(1+R\,P(z)\bigr)
 \equiv 4+R\,\sigma_1(N)\pmod {R^2}.
\end{aligned}
$$

All terms with two marks contain $R^2$ and disappear. This is the
first-order jet identity implemented by ordinary integer tables and
one final residue, rather than by an assumed ring-generic evaluator.

Since $4<R$ and $\sigma_1(N)=1+N+p+q<4N<R$, these are actual base-$R$
digits. Compute

$$
v=[V]_{R^2},\qquad
s_1=\lfloor v/R\rfloor,\qquad h=s_1-N-1=p+q.
$$

Then $h^2-4N=(q-p)^2$. An exact integer square root recovers
$p=(h-\sqrt{h^2-4N})/2$; verify the resulting divisor. All decoding
and verification costs are polynomial in $n$. Every fine-collar
prefix query is then answered by the comparison $[p\in I]$, with no
further contraction.

## 3. The state budget and the new entry height are different

Let $P_{\mathrm{top}}=K_x(\ell)$, $\lambda$, $B_{\mathrm{state}}$
and $r=2^{\lfloor\ell/2\rfloor}$ be the original selected schedule,
row width, local-state enumeration budget and contraction parameter.
These depend on the original $n$, not on a marked number or a query
answer. The
[SelectedRow](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/SelectedRow.lean)
state loop remains bounded by $2^{B_{\mathrm{state}}}$.
The modified summand evaluates the extra mark after the same checks.
Writing all rows has the old exponential work times a polynomial
factor for marking, modular addition and bit access.

Every new table entry is less than

$$
                 R^2=2^{B_{\mathrm{entry}}},\qquad
                 B_{\mathrm{entry}}=2n+6.
$$

The external
[exists_explicit_padded_evaluator](https://github.com/1337isnot1337/integer-factoring/blob/1b331929bb774ae8dcb8f50cdd10a3243b7c649f/formal-appendix/ExplicitPad.lean)
is correct for every well-formed **integer** table, not only the
Boolean-origin table. Its sufficient evaluator pad exponent is

$$
q'=
\left\lfloor\frac{P_{\mathrm{top}}^2\lambda}{r}\right\rfloor+1+
C_0P_{\mathrm{top}}^2\,
 \mathrm{size}\bigl(P_{\mathrm{top}}(\lambda+B_{\mathrm{entry}})\bigr).
$$

This interface runs on the written marked table and returns $V$
exactly. No assumption that its internal signed recursion is
ring-generic, or that its divisions are legal in a quotient ring, is
needed.

For sufficiently large $n$, the actual schedule has
$P_{\mathrm{top}}^{40}\le n$, $r\le P_{\mathrm{top}}$ and
$P_{\mathrm{top}}^2\lambda\le6000n$. Thus

$$
q'\le O(n/r)+O(P_{\mathrm{top}}^2\log n)=O(n/r),
$$

because $rP_{\mathrm{top}}^2\log n\le n^{3/40}\log n=O(n)$.
The old constructor's paid grouping, row and state exponents satisfy

$$
3P_{\mathrm{top}}^9+
(P_{\mathrm{top}}-1)\lambda+B_{\mathrm{state}}=O(n/r).
$$

The marked constructor retains those loops and adds polynomial bit
work per summand. The encoded table length, the new pad, the exact
integer output and the finite-alphabet simulation therefore all cost
$2^{O(n/r)}$. Here $r=\Omega(\sqrt{\log n})$, giving the claimed
half-rate. Finitely many smaller input lengths can be handled by
elementary trial division and absorbed into the uniform constant.

In particular, the exact output is not a unit-cost scalar. There are
at most $2^{P_{\mathrm{top}}^2\lambda}$ boundary-label assignments,
and each product of row entries is below
$2^{P_{\mathrm{top}}B_{\mathrm{entry}}}$. Its bit length is therefore
at most $1+P_{\mathrm{top}}^2\lambda+
P_{\mathrm{top}}B_{\mathrm{entry}}=O(n+P_{\mathrm{top}}n)$,
which is polynomial and included in the foregoing charge.

It would be incorrect to replace $B_{\mathrm{state}}$ by
$B_{\mathrm{entry}}$ and then enumerate $2^{B_{\mathrm{entry}}}$
states. The marked height enters only the evaluator's logarithmic
overhead and the polynomial bit cost of each already specified state.

## 4. Critical-path effect

The construction shares one exact contraction across the entire
factor readout: it acquires the factor sum directly rather than
recomputing an environment after every prefix decision. It does not
remove the large written table or the signed recursive contraction.
It preserves the existing exponent and is not asserted to be the
best factoring algorithm.

The separate
[positive layered compiler](layered-positive-prefix-contraction.md)
supplies polynomial contraction for an explicitly acquired positive
compound-transfer word. No such polynomial-size word for this marked
arithmetic instance is established. Moreover, constant-relative-error
approximation of a large marked permanent would not recover its
residue or the integer $\sigma_1(N)$: the exact evaluator, rather
than the permanent FPRAS, is what justifies the decoding above.

The next substantive improvement must reduce the **one** marked
construction/contraction's total cost, or provide a different faithful
positive representation with a usable readout. The adaptive-query
overhead has been removed from this ordinary adapter; the central
acquisition difficulty has not.
