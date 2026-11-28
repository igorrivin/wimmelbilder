# Scale acquisition from moments of bounded dyadic valuation

The [odd-moment catalogue](odd-mass-moment-scale-catalogue.md) extends to
nonzero moments with bounded powers of two. A valuation-$t$ moment leaves
exactly $2^t$ candidate scales. Enumerating these candidates acquires every
scale whose actual overlap graph has a component moment of valuation at
most the supplied cutoff. This includes some domains in which every mask
has even cardinality.

This is an ordinary acquisition theorem for each supplied partition. It
does not assert useful target readout, implement a new counter, or change
any numerical protocol.

## 1. The exact lifts

Let $K=2^n$, $n\ge1$, and let $G$ be the odd physical residues in
$\{1,\ldots,K-1\}$. Write

$$
 s(A)=\left(\sum_{x\in A}x\right)\bmod K,
 \qquad \nu(s)=
 \begin{cases}
 v_2(s),&s\ne0,\\
 n,&s=0.
 \end{cases}
$$

Thus moments are canonical residues and $0\le\nu(s)\le n$. Fix a cutoff
$0\le h<n$. If an odd scale satisfies $\gamma A=B$, then

$$
 |A|=|B|,\qquad \gamma s(A)\equiv s(B)\pmod K,
 \qquad \nu(s(A))=\nu(s(B)).
$$

Suppose the common valuation is $t<n$. Set

$$
 M=2^{n-t},\qquad a=s(A)/2^t,\qquad b=s(B)/2^t.
$$

The integers $a,b$ are odd and lie in $[1,M)$. Cancellation of the common
power of two gives

$$
 \gamma s(A)\equiv s(B)\pmod K
 \quad\Longleftrightarrow\quad
 \gamma a\equiv b\pmod M
 \quad\Longleftrightarrow\quad
 \gamma\equiv\gamma_0:=ba^{-1}\pmod M.
$$

Take $\gamma_0$ in $[0,M)$. It is odd, since $M$ is even. The complete
list of canonical solutions modulo $K$ is

$$
 \gamma_j=\gamma_0+jM,\qquad 0\le j<2^t.
$$

Every listed residue is odd and less than $K$; distinct indices give
distinct residues. Conversely, division by $M$ gives this form for every
canonical solution. There are therefore exactly $2^t$ odd lifts, including
the endpoint case $t=n-1$. This is a list of moment-compatible candidates,
not a claim that any candidate maps $A$ to $B$.

Unequal cardinalities or unequal valuations can be rejected before lifting.
For equal cardinalities, an acquired overlap count verifies a proposed
alignment by

$$
             |\gamma A\cap B|=|A|\quad\Longleftrightarrow\quad\gamma A=B.
$$

The $t=n$ case is excluded: both moments are zero and their congruence
places no restriction on any odd scale. Treating it as an invertible
reduced congruence would be invalid.

## 2. Enumeration and exact coverage

Use the same full partition into $E$ realized Boolean atoms
$A_1,\ldots,A_E$ as in the odd-moment note. Acquire their cardinalities
and first physical moments by the existing fixed-dimensional counts; the
extra coordinate $0\le v\le2u$ still gives dimension $k+2$. No additional
moment acquisition is needed for this extension.

For each atom union $A_I$, acquire its cardinality, moment and valuation
from the retained atom data. Let

$$
 b_t=\#\{I\subseteq\{1,\ldots,E\}:\nu(s(A_I))=t\}.
$$

For each ordered pair of unions with the same $t\le h$, enumerate the
explicit lifts above. Equal cardinalities may additionally be required.
The number of candidate occurrences is at most

$$
 L_h=\sum_{t=0}^{h}2^t b_t^2
       \le 2^h\left(\sum_{t=0}^{h}b_t\right)^2
       \le 2^h4^E.
$$

The number of distinct candidate scales is at most
$\min(K/2,L_h)$. Normalization, inverses, candidate construction,
deduplication and writing are paid. Swapping the two unions reverses the
congruence, so the resulting scale set is inverse-closed. Do not discard
an acquired scale merely because its generating pair fails the exact
alignment test: its full component menu is still valid.

For a scale $\gamma$, let $C_1,\ldots,C_d$ be the actual left component
unions in its bipartite overlap graph. They are disjoint, cover $G$, and
form the indicator basis of

$$
 D_\gamma=\{f\in U:T_\gamma f\in U\},
$$

where $U$ is the atom-constant binary function space. Define

$$
                  \mu(\gamma)=\min_j\nu(s(C_j)).
$$

Every aligned atom-union mask is a disjoint union of these components.
If every component moment is divisible by $2^r$, every such union moment
is divisible by $2^r$ as well. A component attaining the minimum is itself
an allowed union. Hence the exact identity is

$$
 \min_{f\in D_\gamma}\nu(s(\mathrm{supp}(f)))=\mu(\gamma).
$$

Cancellation can raise a union's valuation; it cannot lower the minimum
component valuation. This argument uses disjoint component indicators. It
does not assert that physical moment is an $\mathbb F_2$-linear map.

If $\mu(\gamma)\le h$, choose a minimizing component $C_j$ and its image
$\gamma C_j$. Both are atom unions of equal mass and common valuation.
Their enumerated lift list contains $\gamma$. Thus every scale with
$\mu(\gamma)\le h$ is acquired. After constructing each candidate's full
overlap graph, summing the acquired atom moments over its components gives
an exact flag for this condition. The flagged subcatalogue is exactly

$$
                    \{\gamma\in G:\mu(\gamma)\le h\}.
$$

The unfiltered catalogue may additionally include scales with larger
$\mu$. Scales with $\mu>h$, including $\mu=n$, are the only ones not
guaranteed to occur. High valuation or zero moment does not imply that a
domain is zero or its alignment rows are uninformative.
If every original atom moment is divisible by $2^{h+1}$, every union
moment is too and the cutoff catalogue is empty. This is an acquisition
limitation, not a proof that the corresponding complete alignment menu
cannot read the targets.

## 3. A strict extension beyond odd cardinality

For every $n\ge3$, let $P=K/2$ and take one base interval $0\le u<P$ with
the single permitted modular predicate

$$
                         F(u)=[(2u\bmod P)=0].
$$

This has atoms $A=\{1,1+P\}$ in physical coordinates and $G\setminus A$.
Both cardinalities are even. The nonidentity scale $\beta=1+P$ translates
each odd physical residue by $P$ modulo $K$, so it preserves each atom.
Its overlap graph has exactly these two left component unions.

Now $s(A)=2+P$ has valuation one. The full physical sum is
$\sum_{x\in G}x=P^2\equiv0\pmod K$, so the complementary moment has
valuation one too. Therefore $\mu(\beta)=1$. The odd-moment catalogue is
empty for this partition, whereas cutoff $h=1$ acquires $\beta$; the
self-pair $(A,A)$ already supplies the two lifts $1$ and $1+P$.
This establishes strict catalogue coverage on a scalable, fixed-overlay
family. It makes no claim of a new factor-prefix relation on that family.

## 4. Valued acquisition, cost and the next arithmetic question

For each retained candidate, the existing dimension-$2k+2$ overlap counts
acquire its entire component domain. Its diagonal values use at most four
roots of $\gamma x^2=N\pmod K$ and component membership; same-scale polars
have value zero. Acquire the baseline, point corrections and requested
query coordinates as in the fixed-overlay interface. No arbitrary
cross-scale polar is declared known. The original safe queries retain
their original coefficients and are not added as known equations.

Streaming valued elimination can keep at most $E^2$ independent original
rows, with provenance relative to that selected family. With the same
fixed-$k$ counting theorem, the whole paid acquisition has the bound

$$
 (2^E+L_h)\,\mathrm{poly}_k(n,e,E,q)
 \le 2\cdot4^E2^h\,\mathrm{poly}_k(n,e,E,q).
$$

The $2^E$ term pays for union records even when $L_h=0$. This includes
moment preparation, all candidate/graph construction,
root and membership work, coefficient elimination and output. It is
polynomial when $k$ is fixed and both $E,h=O(\log n)$. It need not be
polynomial for unrestricted $E$ or $h$.

For a fixed $N$ and an actual visited family of partitions, the useful
expected-cost quantity is the joint paid sum

$$
 \mathbb E\!\left[\sum_{v\ \mathrm{visited}}
 (2^{E_v}+L_{h_v})\mathrm{poly}_k(n,e_v,E_v,q_v)\right].
$$

The coarser $4^{E_v}2^{h_v}$ envelope is available inside this same sum.
No product of marginal means or assumption of independent profile size,
cutoff, and progress is used. On one unchanged partition, increasing the
cutoff can reuse moments and cache graphs under the full partition and
scale key. A new partition needs its own acquisition or an explicit paid
transport certificate. All retries and previously unsuccessful cutoffs
remain charged.

There is a concrete critical-tail sufficient condition for this paid
acquisition. Suppose $k$ is fixed and public polynomial bounds on $e,E,q$
give a uniform polynomial $p(n)$ such that trial $v$ costs at most
$p(n)2^{Z_v}$, where $Z_v=2E_v+h_v\le D(n)$ and $D$ is polynomial.
Let $I_v$ mark the trials actually entered, including failed trials, and set

$$
 J=\sum_v I_v,\qquad H_d=\sum_v I_v[Z_v\ge d].
$$

The finite-exponent histogram identity gives

$$
 \sum_v I_v2^{Z_v}=J+\sum_{d=1}^{D}2^{d-1}H_d.
$$

It follows that $\mathbb E J\le A(n)$ and
$2^d\mathbb E H_d\le B(n)$ for every $1\le d\le D$ imply

$$
 \mathbb E[\text{total catalogue acquisition work}]
 \le p(n)\left(A(n)+\frac{D(n)B(n)}2\right).
$$

Finite stopped prefixes satisfy the identity directly; nonnegative limits
give the whole-path statement. This is the
[visited histogram calculation](rank-deficit-profile-tail.md) applied to
an actual catalogue cost, not an assumption that individual profiles are
uniformly small. Multiplicity of every visited prefix and failed trial is
already included, so no extra query-count factor is appended. Costs outside
these catalogue trials remain separate. The arithmetic tail law and useful
progress or verified completion are still unproved.

The next arithmetic checkpoint is whether useful original relations are
available at low component-moment valuation under the actual partition
law, relative to this joint acquisition cost. This note proves coverage
at a supplied cutoff, not such a progress law. The moment-derived scales
still depend on overlay endpoints, so this construction does not insert
them into the endpoint-seed compiler that requires its scale coefficients
to be fixed before those endpoints vary.

## 5. Checked arithmetic scope

[MomentScaleLifts.lean](../formalization/Wimmelbilder/MomentScaleLifts.lean)
checks the actual finite lift set, exact cardinality, canonical bound and
remainder characterization, oddness, common-factor cancellation and exact
solution-set equivalence for a supplied reduced solution and coprimality
certificate. Its dyadic specialization has exactly $2^t$ lifts and modulus
$2^n$ when $t\le n$. See the
[ten-statement scope](moment-scale-lifts-formalization.md).

The separate [first-moment core](odd-moment-scale-catalogue-formalization.md)
checks actual finite-mask transport, the odd-cardinality unit construction
and the extra-coordinate moment count. Valuation extraction, inverse
acquisition for a reduced moment, component coverage, the strict extension
example, catalogue enumeration and all costs and probability laws in this
note remain ordinary arguments.
