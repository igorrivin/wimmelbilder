# Acquired carry-prefix descriptors and exact Gram values

This documents the source-only draft `code/gate_prefix.py`. Syntax
compilation and independent static source review have run; no descriptor,
membership, field-evaluation or Gram call has run. A separate reviewed
control plan and source-bound declaration precede any numerical controls.
The [ordinary derivation](carry-orbit-prefix-contraction.md) supplies the
mask and finite-prefix identities. Existing frozen helpers are imported
unchanged and their exact source hashes are exported in every result.

## Interface and actual functions

Write $K=2^h$, $M=K/4$, with $h\ge3$. The subgroup $G=\langle3\rangle$
has residues one and three modulo eight. Define $e=\mathbf1_G\epsilon_3$
and $F_r=\sum_{j<r}T_3^j e$, where $T_af(x)=f(a^{-1}x\bmod K)$.
The feature represented is $T_aF_r$, not a formal coefficient vector
whose physical membership remains to be acquired.

The public APIs are:

* `gate_prefix(h,translation,length,caps=None)` acquires the descriptor.
* `membership(feature,point,caps=None)` returns its bit at any integer
  point; reduction is modulo $K$ and even residues have value zero.
* `compile_masks(feature,caps=None)` returns four frozen-evaluator mask
  templates, their odd-index prefactors and an optional coset guard.
* `evaluate_prefixes(required_degree,point,features,caps=None)` returns
  the exact generating values at the supplied field point.
* `gram_matrix(N,features,caps=None)` returns the exact symmetric inverse
  kernel matrix for odd $N$ and a common supplied feature width.

A raw feature has exactly `h,translation,length`. Translation is any
signed odd integer, length any nonnegative integer. Full input widths are
validated and charged before normalization. The returned canonical
feature retains translation modulo $2K$ and length modulo $2M=K/2$.
The actual function action uses translation modulo $K$; keeping the
upper lift is essential to the carry phases. This version covers only
the translated $F_r$ family. It does not yet include the coarse residue
masks, a lazy Gram cache, target-basis acquisition or block elimination.

## Exact compiler

The descriptor acquires $d=a^{-1}\bmod2K$ and the cached lift
$H_r=3^{1-\lfloor r/2\rfloor}\bmod2K$. It derives
$b=H_r^2 3^{-(1+r\bmod2)}=3^{1-r}\bmod2K$ and the two odd lifts
$3d,bd\bmod2K$. It uses the frozen Newton inverse routine and one binary
modular powering per feature, with $r$ already reduced. The exact mask is
$$
 T_aF_r=\mathbf1_{aG}(\epsilon_{3d}+\epsilon_{bd}).
$$
Each lift is split into its canonical odd residue $c\bmod K$ and its
$K$-phase. The two phases XOR to one optional coset guard.
For each of the two coset residues $t$, write $x=8v+t$. The canonical
carry is the raw predicate
$$
 0\le v<M/2,\qquad M/2\le(cv+\lfloor ct/8\rfloor)\bmod M<M.
$$
Its physical odd index is $4v+(t-1)/2$. Thus each feature gives exactly
four raw requests, even when some cancel, evaluated at $z^4$ with
prefactors $z^{(t-1)/2}$. If needed, the guard adds
$$
 (z^{\rho_1}+z^{\rho_2})\sum_{v<M/2}(z^4)^v.
$$
The finite geometric sum uses binary concatenation, including points
zero and one. No domain or translation orbit is enumerated.

## Field stages and accounting

Field evaluation deliberately has two frozen `evaluate_batch` calls.
The first has an empty request list and acquires the explicit Q-polynomial
field. A separate continuing frozen `Meter` and `BinaryField` then
compute $z^4$ and the four prefactors. The second call reconstructs the
same field and evaluates all four-mask requests in one batch. Both degree
and modulus must match before combination. The side meter then combines
the values and any guard geometric sums. Its initial caps and adjusted
cumulative budget history are retained.

Both field constructions are paid. Frozen-helper and side arithmetic
share cumulative bit-work, field-operation, frame and series-product
allowances; the second helper and later side stage receive only the
remaining allowances. `gf_selected_bit_work` and `gf_and_side_bit_work`
identify the same selected cost within the total `bit_work`, not a second
cost to add. A returned helper result is attached before any adoption
charge can cap. A side ledger is attached by reference before its first
operation, and its final delta is adopted even on a resource exception.

The side field has its own pre-reserved multiplication arena. Outer
logical payload claims cover the active helper and retain each returned
certificate after shrinking the unused claim. The side arena claim is
conservatively retained through the result. The frozen helper's own
storage/certificate caps remain active; this API does not silently enlarge
them. Outer selected work, helper selected work, logical storage, caller
loading/serialization and independent verification remain distinct.

## Exact Gram acquisition

For each upper-triangular pair, set $c=ab\bmod K$ and acquire the two
root sets for $N/c$ and $N/(3c)$ modulo $K$. Each has at most four roots.
For $d\in\{r,s,r+s\}$ the recorded contribution is
$$
 R_d=\sum_{x^2=N/(c3^{d\bmod2})}F_{\lfloor d/2\rfloor}(x),
 \qquad K_N(T_aF_r,T_bF_s)=R_r+R_s+R_{r+s}.
$$
For reduced individual endpoints $r,s$, the unreduced sum satisfies
$$
 H_{r+s}=H_rH_s3^{-(1+(r\bmod2)(s\bmod2))}\pmod{2K}.
$$
This follows by writing $r=2u+e,s=2v+f$: the summed half is
$u+v+ef$. The sum **must not** first be reduced modulo $2M$; that reduction
would shift its half by $M$ and change the coherent lift phase.
Pair inverse scales are likewise products of the retained feature
inverse translations, with one factor of the inverse of three for the
odd root set. Thus every pair uses only quadratic-width arithmetic and
two frozen root calls, with no new endpoint-dependent exponentiation or
inverse helper. The remaining powers have only the fixed exponents one
and two, and their quadratic work is charged.

Each membership uses the coherent carry-prefix formula, not an orbit
sum. The two root sets are reused within a pair; different pairs are
acquired independently in this eager version. Three mutable local-prefix
records retain entered/completed state, endpoint, reduced length, lift,
root memberships and partial XOR. A cap leaves this prefix visible and
omits the top-level complete matrix.

Before each uncapped frozen root/inverse helper, a logical scratch/output
reservation and selected allowance $512(h'+2)^2$ are charged at its actual
bit width $h'$. This dominates all named helper proxies for canonical
arguments. The observed proxy is checked against that allowance and is
reported as a diagnostic subset, never added twice. Modular powers have
at most $O(h)$ exponent bits after normalization and are precharged by a
schoolbook $O(h^3)$ bound. Input-bit costs are additional.

For $R$ features and $P$ acquired upper-triangular pairs, the implementation
uses $O(Rh^3+Ph^2)$ selected arithmetic work, aside from the deliberately
generous fixed bookkeeping constants, and polynomial certificate size.
Here this eager API takes $P=R(R+1)/2$; it does not claim that all pairs
are needed by every caller.
This is actual finite-family Gram acquisition. It does not assert that
an arbitrary target mask or tensor has coordinates in this family.

## Caps and status contract

All defaults are exported in `DEFAULT_CAPS`. They include width 8,192,
input integers 16,384 bits, 64 input features, 4,096 pairs, 16,384 root
helper calls, field dimension 8,192, two frozen GF calls, 256 raw GF
requests, $10^{18}$ joint GF/side and total selected bit work, one million
field operations, 100,000 frames, one million series products, four billion
helper payload bits, 16 million side payload bits and 16 billion outer
logical payload bits. These are resource limits, not completion promises.
Each call has one cumulative outer meter; no cap resets occur between
its features or pairs. The two field helpers have explicitly decreasing
joint allowances and separately bounded local storage.

Complete results contain only the answer fields appropriate to their
operation. Invalid feature/value inputs return `status='invalid'` with
the acquired prefix; malformed cap dictionaries raise `ValueError` before
an operation starts. Resource exits return `status='resource_limit'`
without top-level `feature`, `terms`, `value`, `values` or `matrix`.
Completed nested certificate values remain diagnostic prefixes. Entered
selected-work counters can include a preflight-rejected operation.
The logical reservations do not measure Python resident memory.

No randomized identity assertion is made by any API. A supplied uniform
point remains uniform under the Frobenius map $z\mapsto z^4$, so the
existing fixed-family expected evaluation theorem applies with separately
paid setup/combination work. Actual point selection, tensor faithfulness,
target acquisition and whole-prefix success are additional caller tasks.
