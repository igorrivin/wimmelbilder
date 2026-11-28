# Safe batches: movement tests and admissible alignment endpoints

This is an ordinary prospective construction for the actual retained-source
interface. It changes no frozen source or current experiment. It gives an
exact inexpensive fixation test and compiles a supplied aligned-mask packet
into admissible source cuts. Finding packets that reduce the candidate mass
remains a separate task.

## 1. The majority hub restricts movement

Use the distinct odd-semiprime geometry of the
[outer-hub note](outer-hub-triangle-obstruction.md). Put

$$
 K=2^n>N,\qquad P=K/2,\qquad S=\lfloor\sqrt N\rfloor,
 \qquad a=\left\lfloor\frac{N+1}{4}\right\rfloor.
$$

In odd indices the unchanged outer cell is $H=[a,P)$ and its complement
is $J=[0,a)$. Every retained source refinement leaves this same final
cell. For $N\le K-3$, $H$ is a strict majority and is fixed in every
scale's overlap graph. At $N=K-1$ the following statements instead require
that the acquired graph fixes $H$.

Let $I$ be any full cell and let $\beta$ be an odd unit modulo $K$.
If both $\beta I$ and $\beta^{-1}I$ meet $H$, the left copy of $I$
connects to the right hub, and the right copy of $I$ connects to the
left hub. Hub fixation puts all four vertices in one component. Hence

$$
 L_\beta(I)\ne R_\beta(I)
 \quad\Longrightarrow\quad
       \beta I\subseteq J\ \text{or}\ \beta^{-1}I\subseteq J.
$$

The two containments are alternatives, not a claim that either one
implies movement. Other graph paths can still fix $I$.

Write $I=[u,u+\ell)$ in odd indices, with $\ell\ge2$. Physical
multiplication by the canonical odd representative $0<\beta<K$ is

$$
 f_\beta(v)=\beta v+c_\beta\pmod P,
 \qquad c_\beta=(\beta-1)/2.
$$

Let $t_\beta$ be the unique signed representative of $\beta\bmod P$
in $(-P/2,P/2)$. It is nonzero: $P\ge8$ and $\beta$ is odd. If
$f_\beta(I)\subseteq J$, consecutive ordinary image differences lie
in $[-(a-1),a-1]\subset(-P/2,P/2)$. Each is congruent to $\beta$
modulo $P$, so each equals this same $t_\beta$. Consequently

$$
                    (\ell-1)|t_\beta|\le a-1.
$$

The same argument applies to the actual inverse scale modulo $K$.
In particular, a moved cell of length $\ell\ge2$ must satisfy

$$
 \min(|t_\beta|,|t_{\beta^{-1}}|)
                         \le\frac{a-1}{\ell-1}.
$$

This is a necessary arithmetic condition on movement of a long cell,
not a bound on how many cells move or on the usefulness of a scale.

There is also an exact containment test without enumerating $I$. Put
$v=f_\beta(u)$, as an ordinary integer in $[0,P)$. Then

$$
 f_\beta(I)\subseteq J
 \quad\Longleftrightarrow\quad
 0\le\min(v,v+(\ell-1)t_\beta)
 \quad\text{and}\quad
 \max(v,v+(\ell-1)t_\beta)<a.
$$

Necessity is the constant-difference argument; sufficiency follows because
every intermediate ordinary value is between the two endpoints and hence
has no modular wrap. For a singleton, test just $v<a$.
The affine offset is essential. Two scales with the same residue modulo
$P$ can have different offsets and different containments.

Failure of containment gives a short actual hub witness. If $v\ge a$,
use the first point. Otherwise, for $t=t_\beta>0$ take the first index
$j=\lfloor(a-1-v)/t\rfloor+1$; for $t<0$ take
$j=\lfloor v/|t|\rfloor+1$. In the relevant failure case this index
is at most $\ell-1$. The positive crossing lies in $[a,P)$ before
wrap; the negative crossing reduces to $[P-|t|,P)$, also inside $H$.
Thus two failed containments give explicit overlap edges certifying
fixation. With a shared scale inverse, these tests and witnesses cost
$O((n+1)^2)$ schoolbook bit work per cell and use $O(n)$-bit integers.

## 2. Which boundaries can a safe source batch actually create?

The full odd-index partition already contains a public base cut set
$\mathcal C_0$, including $0,P$, all current source endpoints and all
current cofactor endpoints. An internal physical source cut $c$, with
$3\le c\le S$, splits its containing source interval $[l,r]$ into
$[l,c-1]$ and $[c,r]$ when the cut is new. It contributes at most
three new physical boundaries:

$$
             c,\qquad \left\lceil\frac N{c-1}\right\rceil,
                    \qquad \left\lfloor\frac Nc\right\rfloor+1.
$$

The two cofactor boundaries are the new lower endpoint for the left
child and the new upper endpoint plus one for the right child. The
parent's outer endpoints are retained. If $c$ is already a source
boundary, both cofactor endpoints are already present. Empty odd masks
or empty windows do not remove their endpoints.

Odd-index boundary $u$ corresponds to either physical boundary
$b=2u$ or $b=2u+1$, because a physical cut maps to $\lfloor b/2\rfloor$.
For a boundary not already in $\mathcal C_0$, there are exactly the
following ways to generate it:

1. Use a direct source cut $c\in\{2u,2u+1\}\cap[3,S]$.
2. Choose $b\in\{2u,2u+1\}$ with $b>1$ and an integer $c\in[3,S]$
   in one of the two intervals below.

The exact inverse formulas are

$$
 \left\lfloor\frac Nc\right\rfloor+1=b
 \quad\Longleftrightarrow\quad
 \left\lfloor\frac Nb\right\rfloor+1
       \le c\le\left\lfloor\frac N{b-1}\right\rfloor,
$$

and

$$
 \left\lceil\frac N{c-1}\right\rceil=b
 \quad\Longleftrightarrow\quad
 \left\lceil\frac Nb\right\rceil+1
       \le c\le\left\lceil\frac N{b-1}\right\rceil.
$$

They follow respectively from
$(b-1)c\le N<bc$ and
$(b-1)(c-1)<N\le b(c-1)$. The strict inequalities, the added one,
and the guard $b>1$ are necessary. Intersect each interval with $[3,S]$;
a nonempty intersection supplies a cut, for example its least integer.
No search over a physical domain is required.

The source endpoints $2,S+1$ and odd-domain endpoints are already base
boundaries. They create no additional interior source split and are
handled by membership in $\mathcal C_0$, not by extending the displayed
denominator formulas. The tests also correctly reject a proposed new
boundary inside the immutable outer cell.

**Exact admissibility.** A finite set $\mathcal B$ of desired odd-index
boundaries can be included by a retained source-cut refinement if and
only if every $u\in\mathcal B\setminus\mathcal C_0$ passes one of
these tests. For sufficiency, choose one witness source cut per desired
boundary and insert their union. For necessity, every boundary of the
final safe partition is either old or a source/cofactor boundary of this
displayed form. Simultaneous insertion does not invalidate another cut's
endpoints: adjacent final children still retain both endpoints associated
with every internal source cut.

If $k$ distinct desired boundaries are supplied, the construction uses
at most $k$ additional source cuts. Endpoint arithmetic costs
$O(k(n+1)^2)$ schoolbook bit work, plus sorting/deduplication
$O(k\log(k+2)(n+1))$ and input validation. The refined family has
$q'=q+O(k)$ source labels and $E'=E+O(k)$ full cells. All actual
cut and cofactor endpoints are retained, including those not in the
requested boundary set.

## 3. A supplied aligned packet compiles to an actual safe batch

Suppose a public packet supplies odd scales $\beta_j$ and finite odd-index
interval unions $U_j,V_j$, with exact certified equalities
$\beta_jU_j=V_j$ on the physical odd domain. Include the boundary support
of **every** $U_j$ and $V_j$ in $\mathcal B$; using only source-mask
boundaries is insufficient. Endpoints $0,P$ are already present.
Interval unions can first be normalized by a paid endpoint sweep.

If all $k$ distinct required boundaries pass Section 2, the resulting
safe batch represents every $U_j,V_j$ as full-cell unions. Hence its
complete alignment menu contains each actual diagonal row

$$
       \mathbf1_{U_j}\otimes\mathbf1_{V_j},
       \qquad
       \kappa_N(U_j,V_j)
          =\#\{x\in U_j:\beta_jx^2=N\pmod K\}\pmod2.
$$

For two packet pairs at the **same** scale it also contains their polar
$\mathbf1_{U_i}\otimes\mathbf1_{V_j}+
\mathbf1_{U_j}\otimes\mathbf1_{V_i}$, with value zero. No such
mixed-scale polar is inferred. The row inclusions follow from the exact
component-union characterization; their valued expressions use the same
coefficients on the actual acquired root constants. Singleton projection
is performed only afterward, with its whole-row scalar correction.

Packet equalities are obligations, not unverified declarations of a new
oracle. For supplied interval unions they can be checked by the exact
integer boundary/constant comparison in the
[sparse copy construction](sparse-copy-component-acquisition.md), keeping
the affine map $v\mapsto\beta_jv+(\beta_j-1)/2\pmod P$.
All input lengths, equality checks, inverse/root operations, partition
acquisition, elimination and certificate retention remain charged.

This is an acquired packet-to-batch theorem. It supplies neither a cheap
way to discover a useful packet nor a claim that a newly available row
hits the actual local target defect. In particular, a batch can add
aligned masks that no individual one-cut refinement represents, but
this inclusion alone does not certify candidate contraction. Packet
discovery should use the actual retained target relations or duals and
must respect the endpoint-admissibility test; arbitrary additional target
cuts would describe a different interface.

## 4. Cost and acceptance scope

A temporary batch of $k=O(n)$ cuts on a canonical accepted state with
$E,q=O(n)$ still has $E',q'=O(n)$ for that trial. Thus the prospective
[shared-moment algorithm](sparse-moment-alignment-compression.md) retains
its $\widetilde O(n^5)$ acquisition bound, plus separately paid packet
discovery and validation if those do not already fit that bound. Rejected
batch state is discarded and all its work paid in the accepted-mass
policy. Accepted batches still require a verified factor or
$M'\le2M/3$.

For the whole accepted history, if batch $t$ retains $k_t$ new source
cuts, the actual bound is

$$
                      E_t,q_t=O\!\left(n+\sum_{j<t}k_j\right).
$$

There are $O(n)$ accepted mass reductions. With at most $k$ newly
retained cuts per acceptance, every subsequent temporary trial therefore
has $E,q=O(n(k+1))$. This remains polynomial when $k$ is polynomial;
no compaction theorem is needed for that conclusion. Under the same
public inverse-polynomial useful-acceptance law and charged whole-pass
coupling, the established moment construction gives expected total
acquisition

$$
 \widetilde O\!\left(\frac n\rho
   \left[(n(k+1))^3(n+1)^2+(n(k+1))^4+
                           (n(k+1))^{2\theta}\right]\right),
 \qquad 2<\theta<5/2.
$$

For $k=O(n)$ this is
$\widetilde O((n^9+n^{4\theta+1})/\rho)$, plus preparation, final
enumeration and any additional packet acquisition or policy work. The
field degree remains $O(\log n)$ for these polynomial bounds and an
inverse-polynomial supplied $\rho$.

The sharper $\widetilde O(n^6/\rho)$ bound instead requires a global
$O(n)$ accepted-cut budget, as with constant-size batches, or a separately
proved and paid canonical compaction preserving the needed candidate
filter and certificates. Discarding boundaries of an accepted exclusion
set without such a proof is not justified.

Unlike a single readable central cut, an arbitrary packet batch does not
automatically have a balanced queried predicate. Its useful acceptance
must be measured by the actual resulting mass. A public batch law with
the required reached-history acceptance probability can use the same
capped-pass coupling with the actual dimension bound above, after its
sampling and discovery work are included.
No such probability law, example of useful actual gain, or new numerical
outcome is asserted here.

## 5. Checked endpoint arithmetic

[SafeBatchEndpointCuts](safe-batch-endpoint-cuts-formalization.md)
checks both inverse intervals using actual natural division and ceiling,
constructs their bounded least witnesses, and combines all three physical
boundary cases with the exact physical-to-odd-index conversion.
These eleven arithmetic statements are Lean-checked. The simultaneous
partition construction, movement witnesses, packet acquisition and
complexity arguments above remain ordinary.
