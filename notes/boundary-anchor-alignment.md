# A linear candidate pool for exact interval-union alignment

One target boundary is enough to acquire every possible exact scale alignment of two interval unions of odd residues modulo $2^k$. For proper nonempty masks, the pool has at most $2(r_A+r_B)$ candidates before deduplication. Testing them gives a deterministic polynomial algorithm for every cardinality, with $O((r_A+r_B+1)^2(k+1)^2)$ coarse bit work and linear-size working storage in the supplied interval representation.

This specializes and improves the [general sparse collision-trie construction](boundary-collision-alignment.md). That construction remains valid for its more general sparse affine-exponent family; the alignment-specific anchor avoids building its trie. This note is an ordinary proof and reports no numerical execution.

## 1. Canonical integer boundaries and the exact criterion

Put $M=2^k$, $P=2^{k-1}$, and represent physical odd points by $2j+1$, with $j$ modulo $P$. A unit scale has a unique representation $c=2u+1$, $0\le u<P$, and acts by

$$
                       j\longmapsto(2u+1)j+u\pmod P.
$$

Given disjoint interval unions $A,B$, first compare their cardinalities. Unequal sizes cannot align. Equal empty masks or equal full masks admit all unit scales, represented compactly; these cases need no anchor. For the remaining cases both masks are proper and nonempty, so $P\ge2$.

In $\mathbb Z[X]/(X^P-1)$ let

$$
 D_A=(1-X)A(X)=\sum_a d_aX^a,
 \qquad D_B=(1-X)B(X)=\sum_b e_bX^b.
$$

**Canonicalize these boundaries first.** Each interval $[l,h)$ contributes $(l,+1)$ and $(h,-1)$ modulo $P$. Sort, combine all equal endpoints over the integers, and remove zero coefficients. Because the masks are indicators, every remaining coefficient is $+1$ or $-1$. If $a_0,b_0$ denote their numbers of cyclic runs, there are exactly $a_0$ positive and $a_0$ negative source boundaries, and $b_0$ of each target sign. In particular $a_0,b_0\ge1$, and $a_0\le r_A$, $b_0\le r_B$ for the supplied ordinary interval counts.

The sparse criterion proved in the preceding note is

$$
 F_u=(1-X^{2u+1})D_B-X^u(1-X)D_A(X^{2u+1})=0
 \quad\Longleftrightarrow\quad cA=B,
$$

under equal cardinality. Its sufficiency uses the zero-mean integer mixed-difference kernel. It would not be valid to replace this signed integer cancellation by arithmetic modulo two. The checked finite kernel and its precise ordinary application are described in [the kernel formalization note](integer-mixed-difference-formalization.md).

## 2. Anchor coverage and the explicit candidate formulas

Choose one canonical positive target boundary, say $e_b=+1$. For determinism one can choose the least such index. Its unshifted term contributes $+X^b$ to $F_u$ for every $u$.

If $F_u=0$, the coefficient at exponent $b$ must cancel. At least one negative term must therefore have exponent $b$ modulo $P$. There are only three possible sources of such a negative term:

1. A negative **unshifted** target boundary has a fixed exponent different from $b$, by canonicalization. It can never provide that collision.
2. For every positive target boundary $q$, the shifted target term is
   $-X^{2u+q+1}$. Its collision equation is

$$
                         2u\equiv b-q-1\pmod P.
$$

   If the reduced right side is odd there is no candidate. Otherwise, writing it as $2v$ with $0\le v<P/2$, the two candidates are $u=v$ and $u=v+P/2$. This also handles $P=2$: the equation has either zero or two solutions.
3. For every positive source boundary $a$, the negative transformed source term has exponent $(2a+1)u+a$. For every negative source boundary $a$, its negative transformed term has exponent $(2a+1)u+a+1$. Hence the respective candidates are

$$
 u\equiv(2a+1)^{-1}(b-a)\pmod P,
 \qquad
 u\equiv(2a+1)^{-1}(b-a-1)\pmod P.
$$

   The slope $2a+1$ is odd, so each equation has exactly one solution.

There are $b_0$ equations of the second kind, supplying at most $2b_0$ candidates, and $2a_0$ equations of the third kind, supplying one each. Thus

$$
             \#\{\text{raw candidates}\}\le2(a_0+b_0)
                              \le2(r_A+r_B).
$$

Every exact alignment appears in this pool. Extra positive collisions do not affect the argument: cancellation of the positive anchor still requires a negative collision. No assumption that terms cancel in disjoint pairs is used.

The canonicalization premise is essential. An uncombined endpoint list can contain a positive and negative constant term at the same index, which would cancel for all parameters and destroy this candidate bound. A full or empty mask has zero canonical boundary and is handled before selecting the anchor.

## 3. Verify the candidates and charge the complete procedure

Sort and deduplicate the candidate parameters. For each one, evaluate all terms of $F_u$ modulo $X^P-1$, sort their exponent residues, and sum weights within each exponent group **over the integers**. Accept it exactly when every group sum is zero. The sparse criterion proves both soundness and completeness. Return the corresponding canonical scales $c=2u+1$ in sorted order.

There are $t\le4(a_0+b_0)$ signed terms. Boundary consolidation and candidate deduplication use deterministic sorting. Candidate acquisition needs $O(r_A+r_B)$ modular inverses on $O(k)$-bit integers; precision-doubling inversion supplies the coarse $O(k^2)$ bit cost per inverse. Evaluating one candidate costs

$$
                    O\big(tk^2+tk\log(t+2)\big)
$$

bit work, including affine exponent evaluation, sorting, comparisons and signed sums. For canonical interval inputs $r_A+r_B\le2P$, so $\log(t+2)=O(k+1)$. The whole procedure therefore has the conservative bounds

$$
 O\big((r_A+r_B+1)^2(k+1)^2\big)\text{ bit work},
 \qquad O\big((r_A+r_B+1)(k+1)\big)\text{ working bits}.
$$

The memory bound retains the boundary terms, the candidate list, one candidate's sorted term list, and the accepted scales. A transcript of all candidate groupings would be a separate polynomial storage choice; it is not needed for verification, which can recompute the grouped sums from the inputs and candidate provenance. Dense indicator vectors of length $P$ are never constructed.

Empty/full cases return “all odd units modulo $2^k$” rather than enumerating an exponential set. At $P=1$ there are only empty and full masks, so no anchor or modular-inverse branch is needed. The singleton and co-singleton cases at larger widths are automatically covered by the same candidate proof; direct inversion remains an optional faster branch.

The explicit accepted list supplies its exact count, rank, unrank and uniform sampling in polynomial work. In the compact all-units case, rank $u$ corresponds directly to $2u+1$. For a nonempty proper-mask answer, uniform sampling selects an index in the acquired list; it does not repeatedly sample the whole unit group until a rare alignment appears. A bounded implementation must distinguish a resource exit from an acquired empty matching set.

## 4. An independent bound on the accepted set

The candidate-pool proof needs no subgroup classification. Nevertheless the matching set has a useful stronger structure: it is empty, all units, or a union of at most two equal-depth odd residue balls. For proper nonempty masks it has at most $2\min(r_A,r_B)$ actual scales.

To prove this, suppose one alignment $c_0A=B$ exists and let

$$
 H=\{h:hA=A\}\le(\mathbb Z/2^k\mathbb Z)^\times.
$$

All alignments are exactly $c_0H$. For $k\ge2$, put $J=H\cap\{h:h\equiv1\pmod4\}$. If $J$ is trivial set $s=k$. Otherwise choose $g\in J\setminus\{1\}$ minimizing $s=v_2(g-1)$, using canonical odd representatives, so $2\le s<k$. Repeated squaring gives

$$
                  v_2(g^{2^t}-1)=s+t:
$$

the next square multiplies by $g^{2^t}+1$, which has valuation one. Thus $g$ has exact order $2^{k-s}$ modulo $2^k$, and its powers exhaust the $2^{k-s}$ units congruent to one modulo $2^s$. Minimality of $s$ forces every member of $J$ into that same set. Hence

$$
                       J=\{h:h\equiv1\pmod{2^s}\}.
$$

Reduction modulo four shows that $H$ is either $J$ or $J\sqcup hJ$ for one $h\equiv3\pmod4$. Multiplying by $c_0$ gives one or two residue balls modulo $2^s$, the latter in different classes modulo four. At $s=2$ two such balls together are all odd units. The case $k=2$ has $J=\{1\}$ and the same conclusion directly; $k=1$ has only one unit.

Let $R=|J|=2^{k-s}$. Its orbits on physical odd residues are exactly the classes modulo $2^s$: multiplication by an odd point permutes the parameter in $1+2^s t$. Thus a $J$-invariant mask has an odd-index indicator word of period $2^{s-1}$, repeated $R$ times. For a proper nonempty mask the shorter cyclic word has at least one run, so the total number of cyclic runs is at least $R$. Consequently

$$
                         |H|\le2R\le2a_0.
$$

The target mask has the same stabilizer because the unit group is commutative, giving also $|H|\le2b_0$. This proves the sharper accepted-scale bound. Empty/full masks are explicitly excluded from that bound: their stabilizer is the entire group.

## 5. Mathematical scope

This acquires every **whole-mask** scale alignment for arbitrary supplied interval unions. It is stronger than merely testing a fixed scale, knowing that at most one scale exists, or sampling uniform scales. Its cost is polynomial in the supplied endpoint description and modulus width, regardless of mask cardinality or alignment density.

It does not ensure that a given pair aligns, nor that the retained factor-prefix expressions contain enough aligned pieces. After an alignment is acquired, a separately charged masked-root readout gives the corresponding inverse-rectangle parity. Choosing useful partial root blocks and bounding the total remaining contraction work are still separate requirements.
