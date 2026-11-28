# Exact mask classes on guarded carry blocks

A fixed selector prefix gives an acquired, countable family even when the multiplicand is unknown. Its allowed multiplicands form one arithmetic progression; every intermediate state is affine in the progression index. State intervals, state low-bit prefixes and arbitrary unary factor-bit pins can then be counted and unranked exactly in polynomial work. This is a prefix relaxation with supplied selector digits, not the unrestricted count of proper factors.

The broader [guarded block identity](comparator-carry-embedding.md) preserves all masks under composition. The issue here is which resulting masks have a cheaply acquired representation and count.

## 1. Selector ranges and endpoint masks

Let a>0 be odd, M=2^r, and 0≤v<M. The block equation is

$$
                     MD+v=C+ab,\qquad0\le C,D<a.
$$

The guarded transition is a permutation. The selector word is

$$
                     b=\left\lfloor\frac{MD+v}{a}\right\rfloor,
                        \qquad0\le b<M.
$$

For 0≤L≤U≤M, put

$$
 e_a(j)=\left\lceil\frac{aj-v}{M}\right\rceil
       =\left\lfloor\frac{aj+M-1-v}{M}\right\rfloor.
$$

Then the selector interval L≤b<U is exactly the outgoing interval

$$
                              e_a(L)\le D<e_a(U).
$$

No clipping is needed: e_a(0)=0, e_a(M)=a, and the endpoints are monotone. A leading-bit prefix of b is one such dyadic interval. With free incoming state its exact count is e_a(U)−e_a(L), because each D has one C and one internal trajectory.

A low selector prefix b mod2^t=c, with t≤r, instead gives

$$
                         C\equiv v-ac\pmod{2^t}.
$$

Indeed the first t rows telescope to 2^t C_t+(v mod2^t)=C+ac, and odd a makes that low selector word unique. Its free-state count is also

$$
 \left\lceil\frac{a(c+1)-(v\bmod2^t)}{2^t}\right\rceil
 -\left\lceil\frac{ac-(v\bmod2^t)}{2^t}\right\rceil.
$$

For fixed a, an incoming interval intersected with this congruence is one finite arithmetic progression. An outgoing interval, including a leading-selector-prefix interval, can be counted against it using the affine residue map D=2^(−r)(C−v) mod a. [carry_interval_counts.py](../code/carry_interval_counts.py) acquires that count through signed Euclidean floor sums. Multiple intervals on the same endpoint intersect to one interval; compatible low-prefix congruences intersect to the strongest one. All endpoints and the same a remain shared.

For free incoming state, at most two interval masks on arbitrary intermediate rows also reduce to a two-endpoint interval count: the earlier state is uniform on [0,a), and the intervening guarded block is a permutation. This is a theorem about contiguous intervals. An arbitrary interior bit pin is a periodic union of intervals, so it must not be silently treated as one interval, and an arbitrary collection of internal masks does not inherit this simple closure.

Even pulling one interval backward need not produce an ordinary interval. For a=5,r=2,v=0, D∈[0,3) pulls back to C∈{0,3,4}. General series contraction retains this mask exactly, but a representation theorem is needed before charging it as a single interval.

## 2. A genuine aggregate over unknown a with free incoming state

Suppose allowed odd multiplicands are the supplied progression a_i=A+d i, 0≤i<n. For a selector interval [L,U), summing over a and the free incoming state gives

$$
 Z=\sum_{i=0}^{n-1}\bigl(e_{a_i}(U)-e_{a_i}(L)\bigr).
$$

This is the difference of two floor sums with denominator M, slopes dU,dL and offsets AU+M−1−v, AL+M−1−v. Thus this particular unknown-a aggregate is acquired in polynomial bit work; it is not merely a pointwise evaluation circuit. The separate [prefix-pool construction](carry-prefix-pools.md) implements this family and its exact unranking.

Its distribution must be stated correctly. Uniform unranking of the joint pairs assigns multiplicand a_i probability proportional to e_(a_i)(U)−e_(a_i)(L). It does not sample distinct multiplicands uniformly. A later verified-factor event therefore has probability equal to the sum of the valid multiplicands' weights divided by Z. Neither a free initial carry nor an unpinned terminal carry may replace the full arithmetic endpoints without accounting for the changed function.

## 3. Fix the initial state and a low selector prefix

Now use the actual initial state C_0=0. Fix t≥1, odd v,c with 0<v,c<2^t, where v is the low public digit word and c is the supplied low selector word. A valid multiplicand satisfies

$$
                            ac\equiv v\pmod{2^t}.
$$

Let

$$
 q=2^t,\qquad a_0=(v c^{-1})\bmod q,\qquad a=a_0+qk.
$$

The inverse is public arithmetic on the supplied odd c. The residue a_0 is odd and lies in [1,q), and every positive solution has k≥0. There is no additional hidden positivity inequality: ac−v is a multiple of q strictly greater than −q, so it is nonnegative. Also ac−v<qa, because c<q. Hence the terminal prefix state (ac−v)/q lies in [0,a), and the original row equations reconstruct a unique guarded trajectory with selector prefix c.

For each 1≤j≤t define c_j=c mod2^j and v_j=v mod2^j. The baseline

$$
 A_j=\frac{a_0c_j-v_j}{2^j}
$$

is a nonnegative integer: the congruence descends modulo2^j, and its numerator is greater than −2^j. Every intermediate state is exactly

$$
                C_j=A_j+B_jk,\qquad B_j=2^{t-j}c_j.
$$

In particular B_j>0 and its exact two-adic valuation is t−j. The initial state C_0=0 is handled separately. These formulas reconstruct all states, rather than only counting a superset of their assignments.

The natural identity and uniqueness with a supplied baseline are checked in [FixedSelectorFiber](../formalization/Wimmelbilder/FixedSelectorFiber.lean). Acquiring a_0, the baselines and the mask intersection below is ordinary arithmetic implemented here; it is not being attributed to that Lean module.

## 4. Mask closure in the progression parameter

A public half-open multiplicand interval [P,Q) gives one integer interval of k:

$$
       \max\!\left(0,\left\lceil\frac{P-a_0}{q}\right\rceil\right)
          \le k<\left\lceil\frac{Q-a_0}{q}\right\rceil.
$$

Each state interval L≤C_j<U intersects it with

$$
              \left\lceil\frac{L-A_j}{B_j}\right\rceil
                 \le k<\left\lceil\frac{U-A_j}{B_j}\right\rceil.
$$

A dyadic leading prefix of a state is an interval of this kind. Any supplied number of these interval masks is handled by taking the maximum lower bound and minimum upper bound. A mask on C_0 is just a consistency check on zero.

For a low-prefix mask C_j≡d modulo2^u, put e=t−j. If u≤e, it is a constant check A_j≡d modulo2^u. If u>e, it is impossible unless d−A_j is divisible by2^e. Otherwise it is exactly

$$
 k\equiv\left(\frac{d-A_j}{2^e}\right)c_j^{-1}
                                      \pmod{2^{u-e}}.
$$

Every such modulus is a power of two. Two residues are compatible precisely when they agree modulo the smaller modulus; the larger then contains the whole conjunction. Thus all state low-prefix masks produce either zero or one residue k_0 modulo2^s. Intersecting it with the k interval gives

$$
                             k=k_0+2^s z,
                          \qquad z\in[Z_0,Z_1).
$$

Consequently

$$
 a=A_*+2^{t+s}z,\qquad
 A_*=a_0+2^t k_0,\qquad0<A_*<2^{t+s}.
$$

There is no carry between the fixed low word A_* and z. A unary factor-bit pin below position t+s is a constant check; a pin at or above it is the corresponding bit pin on z. This handles arbitrary supplied factor-bit positions, including all one-/two-pin readout queries for this fixed-prefix relaxation. It does not assert the same simplification for arbitrary isolated bits of intermediate states, whose affine coefficient c_j can introduce carries.

Count z in its interval with the required digits by a binary digit scan. To unrank, count the permitted words below Z_0, add the requested rank, and deposit that number's binary digits into the unpinned positions, with the fixed digits installed. Increasing this free-digit rank increases z. Thus unranking is a bijection onto the **distinct allowed multiplicands**, and each has exactly one retained trajectory.

For W-bit declared arithmetic and H supplied masks, a conservative schoolbook acquisition bound is O((H+1)W³), including the modular inverses; the digit count and one unrank need O(W²) additional bit work. Coefficient storage is O(HW+W log(W+1)) bits up to labels. The implementation meters selected operand/index proxies, not a measurement equated with this asymptotic bit bound. Precision and pin indices are checked against the declared word bound before allocating their powers of two.

## 5. Series, parallel and the remaining selector sum

Concatenating a **specified** t-digit selector prefix with a specified s-digit continuation gives c=c_left+2^t c_right, with the public digit labels concatenated in the same order. Here s denotes the continuation length, independently of the congruence exponent in Section 4. Reacquiring the longer prefix residue refines the earlier one. If a'_0=a_0+2^t b, then the old and new progression parameters satisfy k=b+2^s k′. Previously retained state masks must be transported or recomputed; they cannot be dropped. The affine-state/interval/power-of-two-congruence class survives this reparameterization.

Parallel conditions on the same trajectory must use the same a and the same states. Conflicting selector prefixes on their overlap give zero; otherwise the longer prefix and the union of mask conditions suffice. More generally several supplied C_0=0 prefix blocks with different public digit strings give residue conditions on a modulo powers of two. If compatible, choose their strongest residue and reexpress every state's affine formula in that common progression parameter. The same mask intersection then applies. There is no independent copy of the shared multiplicand.

The compiler still has no cheap unrestricted sum over all possible selector prefixes c. At t close to the factor word width, a supplied prefix can leave only a few candidates, but there can be exponentially many prefixes to try. When t is below that width, many candidate multiplicands remain. In the ordinary dyadic range where every odd residue occurs equally often, choosing a uniform odd c and then a uniform candidate from its residue class merely reproduces a uniform odd multiplicand; conditioning has not created a free factor probability gain.

The suffix also matters. Its first state is C_t, already an affine function of a, but its constraints are not among the acquired prefix masks unless they are actually supplied and checked. At the full arithmetic endpoint the count must still impose a b=N and the quotient-length restriction. Fixing the whole b would make its recovery elementary division; acquiring a useful shorter prefix or summing the unfixed suffix is the substantive missing step.

For a nonempty acquired prefix pool of Z distinct multiplicands, if k of them pass the original public divisor/class check, a fresh uniform rank succeeds with probability k/Z. This exact law uses distinct words, unlike the weighted free-incoming pool of Section 2. Neither this implementation nor the tests assert a lower bound on k/Z for actual semiprimes.

## 6. Implementation and declared controls

[carry_fixed_prefix_masks.py](../code/carry_fixed_prefix_masks.py) exposes `acquire` with t,v,c, a public positive interval, state intervals, state low prefixes, and factor bit pins; `unrank` consumes its completed descriptor. It returns exact zero for inconsistent masks and a resource result without a count for a cap. The default bounds are 4,096 declared word bits, 256 masks and two billion selected work units. These bounds were fixed before the large controls. No proper-divisor test is performed.

[The separate checker](../code/check_carry_fixed_prefix_masks.py) enumerates the original natural rows on small inputs. The predeclaration pass and final combined pass each check 1,658 models, 1,188 complete unrank lists and 96,745 literal row steps, plus 157 acquisition step-cap prefixes, 24 unrank step-cap prefixes, two other cap exits and three invalid-mask controls. The checker does not justify small counts by replaying the producer's affine-mask formulas.

The [large declaration](../code/results/carry-fixed-prefix-mask-declaration.json) was saved before execution and binds source hashes and the existing input fixture. It uses the public N fields of the actual 2,048- and 4,096-bit inputs. The multiplicand width is α=n/2 and the specified selector prefix has t=α/2 bits. The three c recipes are 1, 3, and 2^t−1; no factor data selects them. Each recipe has an unmasked control and one fixed masked control:

- C_t is in [0,2^(α−1)).
- The low three bits of C_t are zero.
- Factor bits α−2 and t+4 are zero.

All twelve declared acquisitions complete; eleven pools are nonempty. The large checker obtains its counts by a separate direct congruence modulo8·2^t and an explicit two-bit periodic count, rather than the producer's sequential state-mask intersection/digit routine. It verifies the first, middle and last available ranks and replays 23,552 original row steps on those selected words.

| Public input bits | Selector recipe | Unmasked count bit length | Masked count bit length |
| --- | --- | ---: | ---: |
| 2,048 | 1 | 512 | 507 |
| 2,048 | 3 | 512 | 507 |
| 2,048 | 2^t−1 | 512 | 1 |
| 4,096 | 1 | 1,024 | 1,019 |
| 4,096 | 3 | 1,024 | 1,019 |
| 4,096 | 2^t−1 | 1,024 | 0 (empty) |

These use only the low t public digits of N and the declared prefix constraints. They are actual-size prefix-relaxation counts, not full 2,048-/4,096-bit factor counts, and the single-candidate control is not claimed to contain a divisor. The empty control is retained. Measured acquisition time and selected work are saved in [the result](../code/results/carry-fixed-prefix-mask-checks.json); no outcome changed the declaration or caps.

A separately charged [follow-up verification](../code/results/fixed-prefix-candidate-checks.json) tested all 31 returned large unrank words against their public N values. None was a proper divisor, including the singleton-pool word. No other ranks were attempted; this follow-up does not alter the frozen prefix-control declaration or its no-divisibility-test producer scope.

Reproduce against the frozen declaration without overwriting its record:

```sh
python3 code/check_carry_fixed_prefix_masks.py --run code/results/carry-fixed-prefix-mask-declaration.json --output code/results/carry-fixed-prefix-mask-checks.local.json
```

The exact selector endpoint and supplied affine-state identities have the narrow Lean scopes recorded in [the formalization note](guarded-permutation-formalization.md). The progression acquisition, digit count, executable caps and finite comparisons are not claimed as a Lean verification of this implementation.
