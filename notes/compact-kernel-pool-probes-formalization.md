# Formal scope and verification of the compact-kernel, full-pool, and prefix-probe notes

This note records the exact boundary between the finite/algebraic Lean 4
theorems in
[CompactKernelPoolProbes.lean](../formalization/Wimmelbilder/CompactKernelPoolProbes.lean),
the ordinary mathematical proofs in
[compact-square-kernel-readout.md](compact-square-kernel-readout.md),
[full-pool-unit-recombination.md](full-pool-unit-recombination.md), and
[asymmetric-prefix-lattice-probes.md](asymmetric-prefix-lattice-probes.md),
and the executable verification suite in
[check_compact_kernel_pool_probes.py](../code/check_compact_kernel_pool_probes.py).

---

## 1. Theorem-by-theorem map in `CompactKernelPoolProbes.lean`

All theorems reside in `namespace SemiprimeDiscussion` with
`set_option autoImplicit false` and use only standard Mathlib 4 algebra,
ring, integer-division, and linear-arithmetic tactics.

| Lean theorem | Mathematical statement formalized | Corresponding note result |
|---|---|---|
| `degree_thirty_two_prime_cutoff` | For all real $`\Lambda\ge1`$ and $`K=512\Lambda`$, $`40\Lambda K^{31}+32\Lambda^2 K+32\Lambda K^{17}\le\frac{642}{8192}K^{32}<\frac1{12}K^{32}`$ | [compact-square-kernel-readout.md](compact-square-kernel-readout.md), Proposition 2.1 |
| `compact_zpow_parity_split` | In any commutative group $`G`$, $`\prod_{i\in I} a_i^{w_i}=\bigl(\prod_{i\in I} a_i^{w_i/2}\bigr)^2\cdot\prod_{i\in I} a_i^{w_i\bmod 2}`$ for $`w_i\in\mathbb Z`$ | [compact-square-kernel-readout.md](compact-square-kernel-readout.md), Theorem 3.1 |
| `compact_square_iff_mod_two` | In any commutative group $`G`$, $`\prod_{i\in I} a_i^{w_i}\in G^{(2)}\iff\prod_{i\in I} a_i^{w_i\bmod 2}\in G^{(2)}`$ | [compact-square-kernel-readout.md](compact-square-kernel-readout.md), Theorem 3.1 |
| `dedekind_trace_mod_square_readout` | In any commutative ring $`R`$, if $`S^2-d_f^2\eta=f_g\cdot Q_{\rm quot}`$, $`f_g=0`$, $`\eta=q_c^2 b_{\rm prod}`$, and $`u_{\rm inv}(q_c d_f)=1`$, then $`(S\cdot u_{\rm inv}\cdot z_{\rm prod})^2 = b_{\rm prod}\cdot z_{\rm prod}^2`$ | [compact-square-kernel-readout.md](compact-square-kernel-readout.md), Theorem 4.1(3) |
| `int_span_odd_sum_iff_exists_gen` | There exists an integer linear combination $`\sum_{r\in B} z_r\sigma_r`$ that is odd iff $`\sigma_r`$ is odd for some $`r\in B`$ | [full-pool-unit-recombination.md](full-pool-unit-recombination.md), Theorem 2.1(1) |
| `odd_sum_unit_root_calibration` | In any commutative group $`G`$, if $`h_0^2=\eta_0`$ and $`C_{\rm pub}=\eta_0^{-u}P_{\rm prod}`$, then $`(C_{\rm pub}h_0^{-1})^2=\eta_0^{-(2u+1)}P_{\rm prod}^2`$ | [full-pool-unit-recombination.md](full-pool-unit-recombination.md), Theorem 2.1(3) |
| `odd_sum_root_fiber_bijection` | In any commutative group $`G`$, $`h\mapsto C_{\rm pub}h^{-1}`$ is an involution mapping $`\lbrace h:h^2=\eta_0\rbrace `$ bijectively onto $`\lbrace h':(h')^2=C_{\rm pub}^2\eta_0^{-1}\rbrace `$ | [full-pool-unit-recombination.md](full-pool-unit-recombination.md), Theorem 2.1(3) |
| `even_sum_odd_half_public_root` | In any commutative group $`G`$, if $`y^2=\eta_0^{-(2v+1)}R_{\rm rat}^2`$, then $`\bigl(y R_{\rm rat}^{-1} \eta_0^{v+1}\bigr)^2=\eta_0`$ | [full-pool-unit-recombination.md](full-pool-unit-recombination.md), Theorem 3.2 |
| `asymmetric_lll_prefix_exponent_mono` | For reals $`r,k,s_0`$ with $`k\le s_0`$, $`(r+k-2)/4\le(r+s_0-2)/4`$ | [asymmetric-prefix-lattice-probes.md](asymmetric-prefix-lattice-probes.md), Proposition 1.1 |
| `ceil_hyperbola_squared_bound` | For reals $`A,C>0`$ and $`u\ge1`$ with $`(u-1)^2 C\le A\le u^2 C`$, $`\bigl(C(u-1)+A/u\bigr)^2\le 4CA`$ | [asymmetric-prefix-lattice-probes.md](asymmetric-prefix-lattice-probes.md), Lemma 2.1 |
| `asymmetric_vs_symmetric_radical_saving` | For reals $`D,h,L>0`$, $`4D(D+2h)L - D(D+4h)L = D(3D+4h)L > 0`$ | [asymmetric-prefix-lattice-probes.md](asymmetric-prefix-lattice-probes.md), Theorem 2.2 |

---

## 2. What remains outside the Lean module

In accordance with repository verification discipline:

- Analytic number-field inputs (Cureton–Thorner's zero-free region and
  the smoothed explicit formula), A. K. Lenstra's polynomial-time
  factoring over $`K`$, algebraic-integer trace integrality, invertible
  fractional-ideal colon/HNF arithmetic, LLL and slide-reduction basis
  inequalities, Mahler measure bounds, and Turing bit-cost bounds are
  proved as ordinary mathematics in the three notes above and are **not**
  claimed as Lean-checked theorems.
- The integration review kernel-checked the canonical module with pinned
  Lean 4.35.0 and all nine manifest dependency revisions. All eleven
  declarations report only subsets of `propext`, `Classical.choice`, and
  `Quot.sound`; no fresh dependency build was required. The module is
  registered as stage 399 in the umbrella and cached checker.
- Full-pool completeness means the entire integer kernel of the acquired
  certified exponent matrix. Noninvertible refinement stops can leave
  actual ideal relations outside that presentation, as the new cubic
  counterfixture shows. The repaired slide proof uses first-block
  volumes and retains the prefix factor and rounding guards.

---

## 3. Executable Python verification (`check_compact_kernel_pool_probes.py`)

The standalone script
[check_compact_kernel_pool_probes.py](../code/check_compact_kernel_pool_probes.py)
uses only the Python standard library (`fractions`, `math`, `random`)
and independently checks:

1. **Degree-32 prime cutoff:** Exact rational (`Fraction`) verification
   of Proposition 2.1 across seven scales, including $`\Lambda=3/2`$,
   confirming $`40\Lambda K^{31}+32\Lambda^2 K+32\Lambda K^{17}\le\frac{642}{8192}X<\frac1{12}X`$
   and $`\log X<32K`$.
2. **Compact square-kernel & non-maximal monogenic order Dedekind-trace
   readout:** Tests multi-gate multiplicative straight-line DAGs with
   large positive and negative exponents ($`|e_{r,i}|>2^{80}`$) over
   four **non-maximal** monogenic orders (including
   $`f(T)=T^2+20`$, where $`[\mathcal O_K:\mathbb Z[\alpha]]=2`$, and
   $`f(T)=T^3-4T+4`$, $`f(T)=T^4+4T-4`$, and the index-five order
   $`f(T)=T^3-2T^2-9T-7`$). The last example uses $`N=35`$,
   $`g=28`$, and $`f'(g)=26`$, so it tests
   $`\gcd([\mathcal O_K:\mathbb Z[\alpha]],N)>1`$ at a selected
   simple root. The tests verify
   exact identity $`S_c(T)^2-f'(T)^2\eta_c(T)=f(T)Q_c(T)`$ in $`\mathbb Z[T]`$
   and $`r_c^2\equiv\prod_r\gamma_r(g)^{c_r}\pmod N`$ without expanding
   $`\gamma_r`$.
3. **Full-pool HNF odd-sum recombination & Cramer-sublattice trap:**
   Constructs explicit factor-refinement matrices $`E`$ where an
   even-determinant pivot minor hides odd-sum kernel vectors from naive
   Cramer bases while saturated column HNF finds the exact odd-sum
   unit recombination and preserves the $`4`$-element modular root fiber
   bijectively. A separate exact cubic fixture verifies that safe
   refinement can miss an actual odd ideal relation outside the
   acquired presentation.
4. **End-to-end non-principal $`2`$-torsion ideal factoring:** Runs the
   complete Section 3 pipeline on the non-principal ideal
   $`J=(3,1+\sqrt{-5})`$ ($`J^2=(2-\sqrt{-5})`$) in
   $`K=\mathbb Q(\sqrt{-5})`$ at rational anchor $`r_0/Q=138/1`$ for
   $`N=138^2+5=19049=43\times443`$, verifying that $`\ker_{\mathbb Z}(E)`$
   has zero odd-sum vectors (as required by $`[J]\ne[\mathcal O]`$),
   acquiring $`210`$ even-sum units and solving a finite character +
   rational-anchor parity system. The selected algebraic product is
   independently expanded and verified to equal $`1`$ exactly, so this
   finite example does not rely on completeness of its sampled prime
   characters or claim to enumerate the analytic cutoff. It extracts $`h_{\rm pub}=8508`$
   ($`8508^2\equiv 18913\equiv 2-138\pmod{19049}`$), and splitting
   $`19049`$ into $`43`$ and $`443`$ on $`2`$ of the $`4`$ private roots.
5. **Asymmetric-prefix LLL probes vs symmetric $`r=2t`$ probes:**
   Implements exact rational $`3/4`$-LLL, including integer-only nearest
   rounding and a cleared-power integer check of the prefix bound, on truncated ideal lattices
   $`\Lambda_r\subseteq\mathbb Z^r`$ for actual degree-$`D`$ monogenic
   orders ($`D=18`$, $`\log_2 S\approx 41.8`$), verifying Lemma 2.1 across
   $`1{,}000`$ grid pairs $`(A,C)`$, Proposition 1.1's Gram–Schmidt and
   vector bounds, and confirming strictly smaller certified
   ($`171.8<295.0`$ bits) and empirical ($`44.12<53.40`$ bits) probe
   field norms under the asymmetric $`(r,s_0)`$ schedule than under the
   symmetric $`r=2t`$ schedule.

Source SHA-256 receipts:

- `formalization/Wimmelbilder/CompactKernelPoolProbes.lean`:
  `c55861ca9000f8bdf866b1b9e372a67c50b361f7332ba49d771245bc9e4cefef`
- `code/check_compact_kernel_pool_probes.py`:
  `338f2488e52eccaf4ee9d4ae3dfbc840cd25083d65dc205d2915c577aed331d9`

The pinned canonical-target log has SHA-256
`cdabb7016e757e033c2a722d2a0a299241a52caa8615548f0f3893e8a7abe226`.


The 399-module umbrella passed using the same pinned dependencies and reused
checked outputs. Its log has SHA-256
`b68e5411bf7060f4feb57713b8a9d896a95c2d86780e6fae7afe66e1a2118c81`.
