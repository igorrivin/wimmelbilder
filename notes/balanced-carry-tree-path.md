# A balanced tree for acquired carry messages

The new [compiler](../code/balanced_carry_tree.py) contracts a public balanced tree of carry-source constraints. It preserves all first-factor coordinates and sums a private coordinate only after consuming every leaf that mentions it. Each completed node publishes its actual affine XOR list, term count, rank profile, and a separately acquired interface bound. This makes the growth question measurable at the joins that cause it.

The implementation is deterministic. It does not assert a polynomial bound on acquired list sizes or a success probability for arbitrary semiprimes. Its profile is diagnostic: there is **no additional cap on Φ**. The [carry-prefix family](carry-prefix-amalgamation.md) has small disjoint lists and inexpensive exact sampling even though every affine XOR representation has exponential Φ.

## 1. Public interface and fixed choices

```python
contract(nvars, records, *, factor_width,
         order="ascending", source="disjoint", caps=None)
```

The accepted orders are `ascending` and `descending`; the accepted sources are `disjoint` and `overlap`. Input validation, affine preprocessing, coefficientwise witness verification, and witness transport use the existing carry compiler helpers. The existing cap names and defaults are unchanged. This module uses the frozen common-hull Gaussian normalizer, not the signature index.

Preprocessing gives a fixed affine chart on the remaining original coordinate IDs. The reconstructed first-factor bits are affine forms in the remaining first-factor coordinates: those IDs are smaller than every state ID, and the preprocessing RREF chooses the largest pivot. Every surviving factor coordinate occurs as its own reconstructed bit. The chart is therefore injective on the protected boundary. There is no subsequent global affine refresh or chart change inside this tree.

Each distinct residual polynomial uses the first transported original witness that produces it. Its `source_index` is that original record's index. The compiler acquires the old four-piece list and applies common-hull compression to it. It orders these acquired leaves by increasing `source_index`, or reverses that order for `descending`.

Thus these order names describe **source order**, not the former ascending/descending variable-elimination policies. Inside every node, assigned private variables are always eliminated in increasing original ID.

All source lists are acquired before planning the tree, unless one is already the exact zero list. No factor values enter this acquisition. The public factor driver and its declared arithmetic experiments are separate files owned by the integrating task.

## 2. Privacy from actual leaf scopes

Let the ordered leaves be numbered 0 through I−1. The scope of a leaf is the union of the variable coordinates in its **actual normalized affine terms**. A transported witness may contain variables that cancel out of its polynomial. Planning from polynomial support alone would therefore be unsound for the acquired list representation.

A node is a half-open interval [l,r). A nonsingleton interval is split at floor((l+r)/2). Its children are contiguous intervals. For a private coordinate z with at least one leaf occurrence, let first(z) and last(z) be its extreme occurrence indices. Assign z to the lowest node containing both indices. Since nodes are intervals, that node contains every occurrence of z, and no smaller node can contain all of them.

Every preprocessed private coordinate receives exactly one owner. A coordinate with no leaf occurrence is assigned to the root. Every preprocessed factor coordinate, including one absent from all leaf scopes, is protected and receives no owner.

The plan records the original union scope of each interval, its children, the increasing list of owned private IDs, all private IDs eliminated in the subtree, and the surviving boundary scope. The latter includes every protected coordinate even when the current term list does not mention it. Retaining that domain matters: an unused protected bit is still available to the final moment reader, whereas summing an unused private bit multiplies by two and makes the parity zero.

When I=0, there is one virtual identity root with interval [0,0), no source index, and no children. It starts with the rank-zero identity term. All remaining private coordinates belong to this root. Thus a purely affine input is handled correctly, including both an unconstrained private bit and a completely fixed private tuple.

## 3. Exact node semantics

Write F_j for the function represented by leaf j. For a node v, let E_v be the private coordinates owned anywhere in its subtree. Its message is

$$
 M_v(x)=\sum_{z\in\mathbb F_2^{E_v}}
               \prod_{j\in [l_v,r_v)}F_j(x,z)
                    \quad\text{in }\mathbb F_2.
$$

At an internal node the two child summation sets are disjoint. A private coordinate owned by a child has no occurrence outside that child; otherwise its owner would be a larger interval. It follows that the product of the two child messages equals the sum over their combined private coordinates of the product of all leaves in the parent. The compiler acquires this product by enumerating the child term pairs, normalizing each affine intersection, and applying exact common-hull XOR compression.

It then sums the private coordinates owned by the parent, one at a time, recompressing after each sum. These operations prove the displayed invariant inductively. Pins were consumed with the original records before preprocessing; no pin on an already summed variable can be inserted later.

At the root, E_v is exactly the whole preprocessed private domain. The output is therefore the parity boundary function on the protected chart. Under the carry source's separately proved unique auxiliary extension, this is the exact indicator of valid first-factor words in the supplied public length class. The existing first/second-moment reader can consume the completed boundary once; this module performs no factor readout itself.

An empty acquired list is the zero function. A zero subtree makes the entire product zero, so the compiler may stop without visiting its remaining ancestors or sibling. A recorded zero node may likewise stop before summing the rest of its assigned private variables. Those omitted sums preserve zero. A resource exit is different: it supplies no boundary and no count.

## 4. Profiles and interface certificates

For a nonempty affine XOR list with equation ranks r_i and R=max_i r_i, the recorded profile is

$$
                    \Phi=\sum_i 2^{R-r_i}.
$$

The zero list has Φ=0; the rank-zero identity list has Φ=1. The compiler records the rank histogram, minimum/maximum rank, spread, term count T, and exact integer Φ. Shifts and additions are charged by the represented integer lengths. No floating-point value is used for a growth ratio.

Before an internal join, let s be the intersection of the two children's actual scopes. An equation-space intersection can only involve these shared coordinates and the constant coordinate. For every left/right term equation space E_i/F_j, acquire its trace

$$
 P_i=E_i\cap H_s,\qquad Q_j=F_j\cap H_s,
$$

where H_s is the augmented coordinate space supported on s. The implementation computes kernels of the forbidden-coordinate projection with full original rows retained as dependency tags. It does not simply mask each input row, which would produce a generally incorrect trace.

Put

$$
 a=\max_i\dim P_i,\quad b=\max_j\dim Q_j,
 \quad k=\dim\left(\bigcap_iP_i\cap\bigcap_jQ_j\right).
$$

For every consistent pair, its overlap h_ij=dim(E_i∩F_j) is between k and min(a,b). Hence its overlap variation is bounded before expansion by

$$
                 \omega\le\min(a,b)-k.
$$

All trace/core acquisition is charged. During the actual product generator the compiler also records consistent-pair rank and overlap histograms. These give the observed variation and the exact raw profile without performing a second pair-expansion pass. The raw inequality

$$
        \Phi_{\rm raw}\le2^{\min(a,b)-k}\Phi_A\Phi_B
$$

is an ordinary consequence of the rank identity r_ij=r_i+r_j−h_ij. Private parity projection and the exact pair merges cannot increase Φ. The source and scope of these statements are detailed in [the rank review](tensor-amalgamation-rank-review.md) and [the profile route](tensor-amalgamation-route.md).

Every completed node's trace contains its interval, children, planned private order and boundary, child profiles, raw join histograms, pre-projection rows/profile, each executed private projection's rows/profile, and final rows/profile. The published ratio is Φ_out/(Φ_A+Φ_B), stored as numerator and denominator. The analogous T_out/(T_A+T_B) is directly available from the same three profile records. Leaves have no child ratio. Exact rows are included because the profile belongs to the representation and cannot be reconstructed from function truth alone.

On a cap, earlier completed-node records remain available. An unfinished node is not labelled complete, and its partial work counters are retained. Trace payload is charged as a logical bit proxy; this is not a measurement of total transient physical memory.

## 5. Work and what must be proved next

Let V be the number of supplied Boolean variables, I the number of residual leaves, and Q=T_A T_B at a join. With canonical affine rows, a conservative exact implementation can acquire a node in

$$
 \widetilde O\!\left((T_A+T_B)(V+1)^3
                     +(Q+1)^2(V+1)^4\right)
$$

bit work. The first term pays for the interface traces/core. The second covers all pair intersections, the quadratic-in-input-length common-hull search, and up to V private eliminations with recompression. Every raw pair is charged even if it is inconsistent or later cancels. Projection and pair compression do not increase the number of terms, so the intermediate list has at most Q terms.

This bound concerns a deterministic comparison-dictionary or exact-trie realization, including key comparisons and logarithmic index factors. The present Python helpers use dictionaries; their logical key-work proxies are not a worst-case machine-bit guarantee against adversarial hash collisions. Likewise the inherited step cap is checked after an aggregate charge, and the inherited coefficient check occurs after the small Fraction operation. Neither is described as a hard physical-allocation limit. All original cap statuses remain explicit.

Planning, source acquisition, initial preprocessing, witness transport, exact profile arithmetic and trace construction are additional charged work. The node bound is not permission to omit them. A fixed-degree preprocessing bound is polynomial but can have a large exponent; the measured ledger must say whether it, the interface calculation, pair acquisition, or private projection actually stops a run.

One sufficient deterministic theorem would bound the **actually acquired** output lists by

$$
                     T_v\le C(T_{v_L}+T_{v_R})
$$

for a constant C and bounded source sizes, under a specified public tree and normalizer. At logarithmic height H this gives T_v≤C^H times the sum of the leaf sizes, hence polynomial size. The exact node procedure above then gives polynomial total acquisition work and the final moment readout is polynomial. No minimal-representation oracle appears in that statement.

The weaker expected-work alternative is also concrete. For each fixed public N and public length class, specify a public randomized construction and require, at every reached node,

$$
 \mathbb E[T_v\mid\text{acquired children and prior history}]
                    \le C(T_{v_L}+T_{v_R}).
$$

For a nonempty residual forest, with leaf size at most L, at most m nodes, and height H, each ideal node has expected size at most M=L I C^H. Take B=ceil(2mM). A union of Markov bounds gives probability at least one half that every ideal node has size at most B; node independence is unnecessary. A trial that stops after a completed node first exceeds B can be coupled to this ideal tree. Its bounded children produce at most B² raw terms, so the stated polynomial node procedure pays even for that last completed node. This removes the need for an unproved higher moment of T. The empty residual system is the deterministic identity-root case already handled above.

For a complete factoring reduction, include all required public length classes in the same forest budget, or explicitly charge their public selection probability. The ideal completed forest must have the exact readout property, and source/preprocessing and node construction must have public polynomial bounds. Fresh capped restarts then have constant success probability under the stated mean-size premise. The current deterministic two-order experiments prove none of that premise, and their fixed numerical caps are not being identified with the theoretical B-dependent wrapper.

The immediate measurable question is where the acquired lists grow: compare children and output T, Φ, shared-coordinate trace ranks, raw consistent intersections, and the stage that spends the work. A large Φ with a small disjoint-prefix list points toward preserving that structured family, not automatically toward a cost obstruction. A large acquired T or a capped pair expansion points toward earlier legal private projection, an exact shared bundle, or a different public source schedule. A completed large message and a resource-limited unfinished message are different evidence.

## 6. Bounded local checks and formal scope

Before any public factor-driver run, the module's disclosed synthetic checks passed 148 contractions, 512 literal boundary comparisons, 112 ownership plans, and four early/late resource controls. They include empty and purely affine systems, protected unused coordinates, unused private coordinates, both source policies, and both source orders. Reproduction:

```sh
python3 -m py_compile code/balanced_carry_tree.py
python3 code/balanced_carry_tree.py --self-check
```

These are local semantic checks, not factorization experiments or a growth-rate estimate. The independent auditor reconstructs ownership from the actual source lists and can verify every completed node from its saved rows. Any declared arithmetic outcomes belong in the separate producer/audit notes.

The previously checked [AffineProfilePotential](../formalization/Wimmelbilder/AffineProfilePotential.lean) concerns supplied numeric profiles and rank identities. [BalancedProfileTree](../formalization/Wimmelbilder/BalancedProfileTree.lean) concerns an explicitly supplied annotation recurrence. Neither verifies this Python compiler, acquires its Gaussian traces, proves the arithmetic recurrence, or establishes the probabilistic conditional-mean premise. The fixed-chart scheduling and cost arguments in this note are ordinary proofs with the hypotheses stated above.
