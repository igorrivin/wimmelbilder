# Comparator descriptors and actual carry blocks

Two concrete closure statements must be distinguished. The comparator family is closed under series/parallel amalgamation, even with a common retained parameter. Actual carry rows have a different useful closed family: guarded modular permutations with the multiplicand retained. This gives a public compact description of consecutive carry blocks, but it does not compute the final sum over the multiplicand.

## 1. A shared parameter does not break comparator closure

For Q=2^k, recall

$$
 H_a(u,w)=[u\le w][(w-u)\mathbin{\&}a=0],\qquad0\le a<Q.
$$

Over F₂, the [proved identities](comparator-chain-amalgamation.md) are

$$
 H_aH_b=H_{(a+b+1)\bmod Q},
 \qquad H_a\odot H_b=H_{a\mathbin{|}b},
$$

where the first operation sums a private shared word and the second is pointwise multiplication on the same ordered endpoints. The second identity simply combines the two difference-mask conditions.

Let x be any retained parameter, including an unknown multiplicand word, and let g(x),h(x) be publicly acquired k-bit label circuits. The same identities hold **pointwise at the same x**:

$$
 \sum_z H_{g(x)}(u,z)H_{h(x)}(z,w)
       =H_{(g(x)+h(x)+1)\bmod Q}(u,w),
$$

with the analogous OR update for a parallel join. The shared parameter is not copied into independent summation variables. A supplied directed two-terminal series-parallel decomposition with disjoint private interiors therefore builds one shared label circuit using O(k) bit work per word operation. Its circuit and index acquisition are polynomial in the supplied decomposition size. Given x and the endpoints, evaluation is polynomial as well.

This statement permits parameterized membership; it does not prove that a carry block has such membership. It also does not sum over x or preserve an arbitrary outside use of a supposedly private word. All such uses and pins must be consumed before the word is eliminated.

## 2. An exact guarded carry row

Fix a positive odd integer a, a public digit ν∈{0,1}, and retained incoming/outgoing states C,D. Consider

$$
             2D+\nu=C+\sigma a,\qquad\sigma\in\{0,1\},
             \qquad0\le C,D<a.
$$

Reducing modulo two gives the unique selector

$$
                         \sigma=(\nu+C)\bmod2.
$$

For every C in [0,a), this selector yields the integer

$$
                         D=(C+\sigma a-\nu)/2
$$

in [0,a). Nonnegativity is immediate except possibly when ν=1; if σ=0 then C is odd and at least one, while if σ=1 then C+a−1≥0. For the upper bound, C+σa−ν<2a. Thus the row has a unique outgoing state and selector for each incoming state.

Conversely, if C,D lie in this range and 2D+ν≡C modulo a, then 2D+ν−C is a multiple of a strictly greater than −a and strictly smaller than 2a. It is therefore either zero or a, giving exactly the required selector. The guarded row is consequently

$$
       [0\le C,D<a]\,[2D+\nu\equiv C\pmod a].
$$

Since a is odd, multiplication by two is invertible modulo a. Its state map is the permutation

$$
                         D\equiv2^{-1}(C-\nu)\pmod a.
$$

This is generally not an H descriptor. For example a=3,ν=0 maps incoming states (0,1,2) to outgoing states (0,2,1). A nonidentity permutation on an ordered finite set cannot have an upper-triangular permutation matrix: if every image is at least its argument, equality of the sums forces every image to equal its argument. Every H descriptor, including a restriction to an initial state range, is upper triangular. Allowing its label to depend on a does not change this pointwise obstruction.

This excludes that specific direct identification. It does not exclude a change of coordinates, a larger descriptor family, or a legal comparator cofactor obtained after consuming more constraints.

## 3. Where the range guards come from

The raw binary carry source allows every α-bit state word. The inequalities C_j<a cannot be inserted into one isolated factor without justification. The unguarded row a=3,ν=0,C=D=3,σ=1 is valid, for example, but it violates the proposed range guard.

For the full arithmetic source, the justification is public and deterministic. Its initial state is C_0=0. If 0≤C_j<a and

$$
                    2C_{j+1}+\nu_j=C_j+\sigma_j a
$$

with a positive and σ_j a bit, then C_j+σ_j a≤2a−1. The nonnegative binary outgoing state therefore satisfies C_(j+1)<a. Induction proves every range guard on every full satisfying assignment. Oddness is used for the unique selector/permutation statement, while this range induction itself only needs positivity and binary selectors.

Thus conjoining all these guards to the complete source preserves its full Boolean function. A local contraction may then consume a guarded block. Its incoming/outgoing states, common multiplicand, and any other outside variables remain retained. An internal state cannot be summed if an outside row or pin still uses it. In particular the leading-quotient-bit pin must either be consumed or retained through its reconstruction; it cannot disappear merely because the carry rows have a compact descriptor.

These obligations explain why the isolated comparator marginal from the earlier carry-prefix note is not automatically a comparator chain inside the full multiplication network. That marginal sums an accumulator which the preceding carry constraint normally still uses.

## 4. Consecutive rows have a closed modular descriptor

For r≥0 and 0≤v<2^r, define the natural zero/one relation

$$
 B_{r,v}(a;C,D)
       =[0\le C,D<a]\,[2^rD+v\equiv C\pmod a].
$$

The parameter a is shared and retained. The r public digits of v are ordered from least significant first. Each incoming C has exactly one outgoing D because 2^r is invertible modulo odd a. The intermediate row states and selector bits are then unique by Section 2. Iterating the row equations gives

$$
                     2^rD+v=C+a b,
                  \qquad 0\le b<2^r.
$$

The bound on b also follows directly: the left side minus C is a multiple of a in the interval (−a,2^r a). It must be one of 0,a,…,(2^r−1)a. Consequently the modular descriptor counts the original row block with multiplicity exactly one, over the natural numbers as well as in parity.

The exact series law, including the label order, is

$$
 \sum_{0\le E<a}B_{r,v}(a;C,E)B_{s,w}(a;E,D)
                 =B_{r+s,\,v+2^r w}(a;C,D).
$$

Indeed the first congruence is 2^rE+v≡C. Substituting the second, E≡2^sD+w, gives 2^(r+s)D+v+2^r w≡C. Conversely, given the combined relation, the second congruence specifies a unique E in [0,a), which then satisfies the first. The sum has either zero or one term. The r=0,v=0 label is the identity.

The same a occurs in both factors and the internal range. This is not a convolution over independent multiplicands. Unlike the comparator family, no general parallel closure of these descriptors is asserted: intersecting two modular-permutation graphs can introduce additional arithmetic restrictions on their shared endpoints and on a.

The descriptor is acquired from the public digit block: store r and those r digits, or share them through a concatenation tree. Label construction and its indices must be charged. For a supplied a and C, a direct row-by-row evaluation costs O(rα) elementary bit work conservatively for α-bit words, and reconstructs all states/selectors if needed. It avoids an exponential state table. It does not supply a polynomial-time count over a.

## 5. The endpoint still contains the divisor question

At the full arithmetic endpoints, r=β, C=0, D=floor(N/2^β), and v=N mod2^β. The combined equation becomes

$$
                                  N=a b.
$$

The guarded modular descriptor expresses a|N together with the outgoing-range condition ensuring b<2^β. The public class also requires a's stated bit length and b's leading bit, b≥2^(β−1), as well as proper-factor restrictions. These checks must remain; divisibility alone is not being substituted for an incorrectly enlarged class.

For each supplied a, evaluating the endpoint condition is polynomial work, just as integer division is. The target count still sums this condition over unknown allowed values of a. Compactness of the retained modular-permutation circuit therefore does not solve factor acquisition or the required first/second moments.

A useful next family would combine these publicly certified modular transitions with explicit range/prefix masks while retaining shared factor bits. Within a series block the unique intermediate state permits exact substitution of an attached mask: it becomes a mask of the same a and the reconstructed state, not an independent state sum. What remains to prove is that the acquired masks and their final sum over a stay tractable, or obey an adequate fixed-input expected-work law. A short pointwise circuit alone is not that theorem.

## 6. Fixed finite controls

[The control source](../code/check_comparator_carry_embedding.py) and [saved record](../code/results/comparator-carry-embedding-controls.json) test the declaration fixed in the source: odd a from 1 through 15, all public digit labels of lengths zero through three, and every incoming state in [0,a).

One execution passed 128 row inputs, all 16 permutation rows, 960 block inputs, 14,400 concatenated inputs and 153,000 natural-number convolution entries. Two explicit scope controls record the nontriangular a=3 transition and the valid unguarded row outside [0,a). No input is an unknown semiprime and no factor search or full arithmetic-network count is performed.

Reproduce without overwriting the frozen record:

```sh
python3 code/check_comparator_carry_embedding.py --output code/results/comparator-carry-embedding-controls.local.json
```

The identities and guard argument above are ordinary proofs. The frozen carry-step and telescope Lean modules check their previously stated local algebraic scopes; this note does not claim a newly kernel-checked modular-permutation compiler or general descriptor recognizer.
