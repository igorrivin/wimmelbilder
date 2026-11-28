# Factor descent from two cofactor moments

Let $N=pq$ for distinct odd primes $p<q$, and work in $R=\mathbb Z/N\mathbb Z$. This note gives an exact public reduction from a separating progression product to smaller progression products. It requests two cofactor moments rather than a complete norm or coefficient array. The complete recursion has polynomially many nodes in the input bit length. The moments have an elementary three-coordinate product update, but acquiring them at polynomial cost remains unproved. No numerical computation or factoring algorithm with that cost is asserted. A first-subresultant alternative is recorded briefly at the end.

## 1. Normalize to one offset and a length

For a unit step $D$, put $a=rD^{-1}$ and

$$
Q_L(a)=\prod_{j=0}^{L-1}(a+j),\qquad
P_{r,D}(L)=D^LQ_L(a).
$$

The unit factor does not change a gcd with $N$. Thus a factor-only procedure needs states $(a,L)$ with step one. The odd-prefix input is $a=2^{-1}$ and $L=b$; the [even thin-band theorem](binomial-signed-query-halving.md) supplies a public cutoff with $b<p$ and $\gcd(Q_b(2^{-1}),N)=p$.

Call a state **separating** when $L<p$ and the canonical residue of $Q_L(a)$ has a proper gcd with $N$. This is an analysis property, not data supplied to the procedure. On such a state, exactly one factor $a+i$ vanishes modulo the dividing prime, and none vanishes modulo the other. Indeed, two indices with the same residue modulo either prime would differ by at least $p$, whereas their difference is less than $L<p$.

For $L\ge16$, choose the largest power of two $d\le\sqrt L$ and write

$$
L=dm+t,\qquad 0\le t<d.
$$

The public polynomials for the rectangle are

$$
A_{a,d}(X)=\prod_{s=0}^{d-1}\left(X-\frac{a+s}{d}\right),\qquad
Q_m(X)=\prod_{j=0}^{m-1}(X+j).
$$

The division by $d$ is legal since $d$ is a power of two. These formulas specify the moment-acquisition request by $O(n)$-bit parameters; they do not supply either coefficient array for free.

## 2. The cofactor pair retains the unique vanishing branch

The potential common roots are $\alpha_s=(a+s)/d$ for $A$ and $-j$ for $Q_m$. Their equality modulo a prime is precisely

$$
a+s+dj=0.
$$

The map $(s,j)\mapsto s+dj$ is a bijection onto $\{0,\ldots,dm-1\}$. On a separating state, $d,m<L<p$, so both polynomials have distinct roots modulo each prime. If the unique vanishing factor lies in the rectangle, their gcd has degree one modulo the dividing prime and degree zero modulo the other. If it lies in the tail, that tail is itself separating and must be retained regardless of the rectangle's outcome.

Define actual branch values and cofactor moments by

$$
v_s=Q_m(\alpha_s),\qquad
u=\sum_{s=0}^{d-1}\prod_{h\ne s}v_h,\qquad
w=\sum_{s=0}^{d-1}\alpha_s\prod_{h\ne s}v_h.
$$

No branch value is divided out. On a separating rectangle, exactly one $v_{s_*}$ is zero modulo the dividing prime. Every cofactor product except the one indexed by $s_*$ then vanishes, while that remaining product is nonzero. Hence

$$
u\ne0,\qquad w=\alpha_{s_*}u
\quad\text{modulo the dividing prime}.
$$

If the canonical $\gcd(u,N)$ is proper, it is already a verified factor. Otherwise $u$ is a unit, and

$$
z=wu^{-1}
$$

is a common root of $A$ and $Q_m$ modulo the dividing prime. They cannot both vanish at $z$ modulo the other prime, since their gcd there is one. This proof uses the actual finite cofactor sums; no subresultant theorem or assumed root oracle is needed.

## 3. Three explicit smaller requests preserve a factor

There is no need to evaluate $A(z)$ or $Q_m(z)$ at this node. The identities

$$
A_{a,d}(z)=(-d^{-1})^dQ_d(a-dz),\qquad
Q_m(z)=Q_m(z)
$$

give the following public child states:

$$
\boxed{\qquad
(a-dz,d),\qquad (z,m),\qquad (a+dm,t).
\qquad}
$$

The last child is the actual remaining progression tail. The first multiplier is a unit, so it does not change the gcd. On a separating rectangle, both of the first two products vanish modulo the dividing prime, but at least one is nonzero modulo the other; that child is separating. If the factor was in the tail instead, the third child is separating. All lengths remain below the parent length, hence below $p$ on this proof path.

The public procedure is exact:

1. At $L<16$, test the at most fifteen factors $a+j$ by gcd and return only a verified proper divisor; otherwise report failure for this leaf.
2. At $L\ge16$, retain the tail child even before the moment request. Acquire the actual pair $(u,w)$, or accept a verified proper factor returned during that acquisition.
3. If $\gcd(u,N)$ is proper, return it. If $u=0$ in $R$, skip only the two rectangle children. If $u$ is a unit, compute $z$ and generate those children.
4. Search the generated children and report failure only if none returns a factor.

Every reported factor is independently checked. On a separating rectangle, $u=0$ in $R$ is impossible, so that branch cannot discard the successful path. Off-promise siblings may fail, but their work is still charged. No test asks whether the parent is separating or knows either prime.

## 4. The complete tree has polynomially many nodes

At an internal node,

$$
d\le\sqrt L,\qquad m<2\sqrt L,\qquad t<\sqrt L.
$$

For $L\ge16$ define $x(L)=\log_2L-2\ge2$. Every nonleaf child of length $L'$ satisfies

$$
x(L')<\tfrac12x(L).
$$

Thus the depth is $O(\log\log(L+2))$. At most three children are generated at each node, giving

$$
\#\text{nodes}=O\!\left((\log(L+2))^{\log_2 3}\right).
$$

This bound holds for all generated states, not merely the successful path. All offsets are reduced modulo $N$, lengths decrease, and each descriptor has $O(n)$ bits when the root length is at most $N$. Apart from moment acquisition, choosing the split, arithmetic, gcds, inverses, scheduling and leaf tests take polynomial bit work per node.

Starting from the public even-cutoff pool and $a=2^{-1}$ therefore gives a deterministic polynomial-query reduction to this two-moment acquisition problem. At least one root state is separating. The other roots and siblings are included in the query and work counts; the proof does not charge only the branch containing the hidden prime.

## 5. An actual three-coordinate update and its paid baseline

For a set of processed branches retain $(C,U,W)$, where $C$ is their product and $U,W$ are their two cofactor moments. Start with $(1,0,0)$. Inserting a branch with acquired value $v$ and known root $\alpha$ gives

$$
(C,U,W)\longmapsto(Cv,\ Uv+C,\ Wv+\alpha C).
$$

Two disjoint processed sets merge by

$$
(C_1,U_1,W_1)\star(C_2,U_2,W_2)
=(C_1C_2,\ U_1C_2+C_1U_2,\ W_1C_2+C_1W_2).
$$

These are exact polynomial identities over $R$, including zero and nonunit branch values. Equivalently,

$$
\prod_s(v_s+\epsilon+\eta\alpha_s)
=C+\epsilon u+\eta w
\quad\text{in }R[\epsilon,\eta]/(\epsilon^2,\epsilon\eta,\eta^2).
$$

This is a correlated norm in a three-dimensional coefficient algebra. Acquiring $Q_m$ and its values at all $\alpha_s$ by the existing monic product/remainder trees, then performing these updates, costs $\widetilde O(m+d)$ ring operations, plus public scalar work. No inversion of $v_s$ or root difference is used. A proper gcd encountered during acquisition can stop the computation. On a separating rectangle, an acquired full product $C$ itself already supplies the factor, so this baseline update does not improve the classical block bound merely by having three coordinates.

The remaining target is to acquire the pair $(u,w)$, or a proper factor, directly from the public parameters without paying for every branch value or a large polynomial array. Both requested residues have $O(n)$ bits. The short update above does not supply the initial branch values or make its $d$ insertions free.

These moments are not ordinary derivatives with respect to the progression parameters. For the linear factors of $P_{r,D}(L)$, those derivatives instead satisfy

$$
r\,\partial_rP_{r,D}(L)+D\,\partial_DP_{r,D}(L)=L P_{r,D}(L).
$$

When $L$ is a unit modulo $N$, that pair reconstructs the original norm. Replacing the present block-value perturbations by parameter derivatives introduces $Q_m'(\alpha_s)$ weights and requires a new proof; it is not the cofactor update just established.

## 6. Bounded passes and the exact remaining acquisition obligation

A proved polynomial bound for every moment request would combine directly with the node bound. A weaker, promise-only mean bound can also suffice, provided every other request is capped and charged rather than omitted. Here is the precise reduction; its acquisition hypothesis remains to be proved.

A **rectangle-hit state** is a separating state whose unique vanishing factor lies in the rectangle. Suppose the proposed public job, on every such state fixed before its fresh internal draws, completes with the exact pair or a verified proper factor, with conditional mean total work at most a public bound $T(n)\ge1$. This includes internal retries, output and verification. The capped variant needs neither correctness nor a finite completion mean on other states. An arbitrary bounded pair there can generate the same two public shorter children; the node-size bound still applies. Only proper divisors verified against $N$ are ever accepted as final answers.

Choose public bounds $h\ge1$ on path length and $M$ on the total nodes of the whole forest, including its $K=O(n)$ public even-cutoff roots. For example, take $h=\lceil\log_2(n+1)\rceil+2$ and $M=K\sum_{j=0}^{h}3^j=O(n3^h)$. Run a complete pass with each moment job capped at $\lceil2hT(n)\rceil$ charged bit operations. Queue the tail before invoking the job, and explore it even when that job fails or times out. Skip only the rectangle children for an absent or malformed pair. Require two canonical $n$-bit residues, or a bounded factor output, and keep parsing and gcd/unit processing inside the charged interface. A partial or malformed output cannot remove the tail or other queued siblings.

Fix one separating root for the proof, and at each successful transfer choose a separating child. A tail step needs no successful rectangle job. At most $h$ rectangle-hit jobs are necessary along this proof path. Conditional Markov bounds each required timeout by $1/(2h)$, regardless of cost correlations with other jobs. The union bound therefore gives probability at least $1/2$ that no required call is lost. Then a separating leaf, or an earlier proper-gcd exit, supplies a verified factor. The choice of this path is used only in the proof; the public pass explores the generated tree.

Every pass, including failures and all nonseparating siblings, costs

$$
O\bigl(MhT(n)+M\,\mathrm{poly}(n)\bigr).
$$

Fresh whole-pass restarts have success probability at least $1/2$ and expected at most two passes. Thus a proved polynomial rectangle-hit bound would close this reduction without asserting cheap off-promise jobs. The cap must preserve genuine computation prefixes and charge initialization, state access, random draws, timeout handling and all emitted data. An uncharged oracle or an off-promise job that aborts the entire pass would invalidate the argument.

No polynomial $T(n)$ has been established here. The exact merge and classical batch baseline do not imply it. This is the remaining arithmetic acquisition obligation, not an assumption allowed to remain in the final factoring theorem.

[ProgressionCofactorChildren.lean](../formalization/Wimmelbilder/ProgressionCofactorChildren.lean) checks the actual finite cofactor selection, unit-scaled grid evaluation, root-index equality and nonzero-parent transfer in a domain. Its [scope note](progression-cofactor-children-formalization.md) separates those eight statements from the ordinary short-progression uniqueness, CRT readout, tree size, acquisition and capped-pass arguments here.

## 7. Other proved projective pairs can use the same descent

More generally, a publicly acquired pair $(u,v)$ with $u\ne0$ at the dividing prime and $u\xi+v=0$ at the unique common root $\xi$ suffices. A proper gcd of $u$ stops; otherwise a unit $u$ gives $z=-v/u$ and the same children. Any alternative normalization must prove those properties; formal cancellation of an unacquired coefficient factor or a rational ratio with uncharged integer height does not acquire such a pair.

The first subresultant is another exact option. If $\mathrm{Sres}_1(A,Q_m)=c_1X+c_0$, then $(c_1,c_0)$ has this property on a separating rectangle. The coefficient determinants and first-nonzero-subresultant/gcd statement in [D’Andrea, Krick and Szanto, §2, printed pp. 4–5](https://mate.dm.uba.ar/~krick/DaKrSz05.pdf) justify it, including equal input degrees. Monicity preserves degrees under both prime reductions, and determinant specialization is exact. The elementary unweighted cofactor route above needs neither that theorem nor a subresultant coefficient array.
