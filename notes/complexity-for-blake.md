# Complexity briefing for Blake

The [proof-obligation map](unconditional-proof-obligations.md) separates
the arithmetic theorem still needed from the established reductions.
All polynomial bounds sought there are uniform in the fixed input $`N`$;
only the algorithm's randomness is averaged.

The active target is to lower the growth exponent $`\alpha`$.
For the slower-growing intermediate target, write
$`n^{O(\log^{\ast}n)}=\exp(O(\log n\,\log^{\ast}n))`$ explicitly:
$`\log^{\ast}n`$ counts iterated logarithms and is not $`\log\log n`$.
Fixed-parameter $`L_N[\alpha,c]`$ notation is retained for the
complete bounds in the first table.

The [recursive bootstrap](recursive-factorization-bootstrap.md) now gives
the reviewed external multilevel-descent bound below. Write
$`L_N[\alpha,c]=\exp((c+o(1))(\log N)^\alpha(\log\log N)^{1-\alpha})`$.

| Complete algorithm | Expected bit work for each fixed input | Effective degree in bit length $`n`$ |
|---|---|---|
| Local class-square factorer, extended to all integers | $`L_N[1/2,1]`$ | $`O(\sqrt{n/\log n})`$ |
| $`r`$ fixed applications of the acquired recursive epoch | $`L_N[1/2,2^{-r/2}]`$ | Same square-root growth, smaller constant |
| One uniformly closed recursive program | $`L_N[1/3,10^{13}]`$ | $`O((n/\log n)^{1/3})`$ |
| [Smaller field pool, fully repriced](reduced-pool-bootstrap-cost.md) | $`L_N[1/3,27\,000\,000\,000]`$ | Same one-third growth, smaller complete constant |
| [Retuned descent with exact ledger closure](closed-descent-ledger-constant.md) | $`L_N[1/3,C_{\ast}]`$, $`C_{\ast}=32880/(1-2^{-1/3})\lt 159380`$ | Same one-third growth, tighter ledger closure |
| [Smaller private-shape parameter](minimal-shape-parameter-retuning.md) | $`L_N[1/3,C_{12004}]`$, $`C_{12004}=24120/(1-2^{-1/3})\lt 116918`$ | Same one-third growth, smaller complete constant |
| [Separate rational and algebraic character estimates](rational-character-range-retuning.md) | $`L_N[1/3,C_{4504}]`$, $`C_{4504}=9120/(1-2^{-1/3})\lt 44208`$ | Same one-third growth, smaller acquisition constant |
| [Broader private shapes in one shared pool](broad-band-descent-ledger.md) | $`L_N[1/3,C_{\rm broad}]`$, $`C_{\rm broad}=(83120/3)/(1-1471^{-1/3})\lt 30378`$ | Same one-third growth, improved private source |
| [Sharper elementary smoothness estimate](elementary-smoothness-density-retuning.md) | $`L_N[1/3,C_{\rm smooth}]`$, $`C_{\rm smooth}=(9344/3)/(1-2^{-1/3})\lt 15098`$ | Same one-third growth, smaller point-search cap |
| [Smaller degree with a larger cutoff offset](smaller-degree-complete-descent.md) | $`L_N[1/3,C_{\rm degree}]`$, $`C_{\rm degree}=(9344/30)/(1-2^{-1/3})\lt 1510`$ | Same one-third growth; factor ten improvement in the complete leading constant |
| [Joint degree, spread, base and cutoff choice](joint-parameter-complete-descent.md) | $`L_N[1/3,72935/852]`$, with $`85\lt72935/852\lt86`$ | Same one-third growth; complete repricing includes rejected proposals, both recursive call families and the original reconstruction |
| Endpoint sought | $`n^{O(1)}`$ | A constant |

The joint choice uses degree scale $`1/284`$, bottom exponent $`2000`$,
coefficient-spread exponent $`2048`$ and cutoff parameters
$`(11461000,5732)`$. It gives the complete coefficients
$`(72935/3,15044/3,60929/3)`$ in units of $`\Lambda_b`$;
the direct term binds after scaling by $`1/284`$. The
[six Lean statements](joint-parameter-ledger-formalization.md) check
the exact margins and ledger threshold. The density, incoming means,
source laws and complete expected-work argument are ordinary proofs.
This does not lower the growth exponent.

The one-third bound uses the external arithmetic construction, with the
recorded local normalization repair; it is not a new bound originating
in this repository. Fixed-round asymptotics are not substituted at a
growing round count: a separate strong induction pays the whole
recursive tree. The displayed constant is conservative and does not
give a practical finite-size estimate. Further recursive substitution
alone retains the parent epoch's one-third scale.

The [acquisition-budget calculation](acquisition-budget-balance.md)
now isolates the corresponding parameter tradeoff. Its three
retained logarithmic charges have minimum
$`\Theta(n^{1/3}(\log n)^{2/3})`$, even when degree and bottom
base size vary continuously. A smaller exponent requires a
better base-processing, private-shape or joint smoothness
bound. This concerns the present sufficient cost proof,
not a lower bound on actual expected factoring work.

For distinct-odd-prime semiprimes in the retained parameter regime,
the existing uniform-unit source's
[prescribed narrow-shape event](private-shape-density-sharpness.md)
has the sharper two-sided rate
$`\log\Pr(\mathcal E_{\rm shape})^{-1}=2k\log n+O(k)`$.
The improved narrow count removes a $`k^2`$ prefactor.
The subsequent [broader family](near-k-band-private-shapes.md)
uses $`k+o(k)`$ factors across many bands. Its probability
lower bound has logarithmic loss
$`2k\log k+O(k\log\log k+\log n)`$.
The [common-pool theorem](broad-band-top-parent-pool.md) supports
all those bands without adding field slots. The complete
coefficients become $`(83726/3,9344/3,83120/3)`$; raw-value
recursion now binds. Both counting and recursive costs are
proved for every admitted odd recursive input.

The [Dickman refinement](elementary-smoothness-density-retuning.md)
then lowers the actual point-search exponent from 24592 to 8204,
with the same field and point laws. The complete coefficients become
$`(34562/3,9344/3,33956/3)`$. Coordinate recursion again binds;
the finite comparison threshold is Lean-checked. The density
and complete expected-work arguments remain ordinary proofs.

The [degree retuning](smaller-degree-complete-descent.md) then uses
$`1000d^3m_b\ge n`$ and cutoff offset $`512dm_b`$. The larger coefficient
envelope is $`3072d^2m_b`$; the recomputed rational density is at least
$`e^{-4\Lambda_b}`$, which still fits the same point-search cap.
The new initial integer guard retains the exact raw child cap 1471.
Since $`\Lambda_b\sim\Lambda/10`$, all three complete coefficients are
divided by ten. The [Lean companion](degree-scaled-ledger-formalization.md)
checks the scaled comparisons and numerical margins. The acquisition
and uniformly conditional expected-work proofs are ordinary mathematics.

The acquired source and readout operations give the following
conditional targets:

In the pair-source row, $`d`$ is the retained field degree,
$`m_b=\mathrm{bitlength}(n)`$ and $`\Lambda_b=(\log2)dm_b`$.
The symbols $`\rho`$ and $`\mathcal C_{\rm rat}`$ denote the actual
rational smoothness density and the mean cost of one geometric
proposal with its exact rational tests, respectively.

| Acquired data or mean estimate | Readout or expected-work bound |
|---|---|
| [Integral-trace retained-state compression](quadratic-algebra-state-compression.md) | From a supplied reciprocal label, polynomial preparation constructs the cubic and relative unit without integer factoring. Accepted public gates preserve the full private root fiber and return an integral trace coordinate, actual order and invertible square ideal without a mod-4 unit-order search. The first optional recursive call factors the computed ideal norm after gcd and size guards. Contraction is not guaranteed; normalization leaves index at most two. The new order can be nonmonogenic. Two finite identities have separate Lean scope; source, maps, unit recovery and costs are ordinary |
| [Compact-exponent kernel and modular readout](compact-square-kernel-readout.md) | Deterministic polynomial processing of supplied expanded base atoms and polynomial-bit multiplicative cochains, with no expansion of the large powers. The separating-prime cutoff is $`(512\Lambda)^{32}`$. Integral trace numerators give modular roots under the stated simple-map gates. Rebuilt-order atoms can use the old simple model and its unit derivative; no new power-basis derivative or height reset is assumed. A useful parity is not forced |
| [Whole certified-pool unit recombination](full-pool-unit-recombination.md) | Polynomial saturated integer-kernel and parity processing across the entire acquired factor presentation, without a block-support cutoff. Noninvertible refinement can leave actual ideal relations outside that kernel. Odd sums give original-fiber unit transport; an even-sum odd-half-sum certificate with algebraic and rational probe-part square filters gives a public original root. Rational numerator records need additional guarded new-stage factorization calls. No nonzero useful kernel or acquisition rate is guaranteed |
| [Asymmetric-prefix and slide-reduced probes](asymmetric-prefix-lattice-probes.md) | Deterministic polynomial preparation and exact public sampling in the stated dimension and block regimes. The asymmetric leading norm envelope is $`\sqrt{D(D+4h)L}`$, with the displayed rounding and sampling terms and guard $`r\lt D`$; slide reduction gives its stated small-prefix refinement. All residual-norm and rational-record calls remain charged. Stronger probe bounds do not imply norm decrease, independent squareclasses or a stopping rate |
| [Original-seed square anchor](original-seed-square-anchor-source.md) | For supplied $`R=h^2\pmod N`$ and $`m=O(\log n)`$, polynomial expected preparation acquires one totally complex field, an integral original-seed atom of image $`R^{-1}`$, and square-ideal helpers. Composite CRT avoids factoring large anchor values; public signs kill the supplied helper-ratio characters at the anchor, without acquiring a class half. Original-helper carry and box callbacks have $`O(\sqrt n\log n)`$ bits and use the new algorithm. An original-row relation transports the saved fiber to a signed square record at that scale. Two finite identities are Lean-checked; source costs and fiber laws are ordinary. A useful-hit and complete stopping bound remain unproved |
| [Subpower record probes](subpower-record-probe-source.md) | For $`m=O(\log n)`$, the acquired fixed-parent source uses $`A_j`$ on $`O(n^{1/3})`$-bit records. Fully factored AP square targets and the sparse positive correction give one field whose linear box and original-record carry probes have $`O(n^{2/3}\log n)`$-bit norm operands. For polynomially many guarded calls, complete mean work is $`\mathrm{poly}(n)[1+\overline T_{A_j}(O(n^{1/3}))+\overline T_{\rm new}(O(n^{2/3}\log n))]`$, including rejected preparation. A larger proved probe budget is charged separately. This gives preparation exponent $`\alpha_j/3`$, not a complete exponent reduction; useful original incidence and a stopping law remain to be acquired. Existing finite carry, derivative and ideal proofs apply; the parameter analysis is ordinary |
| [Public shears with few distinct coefficient primes](random-shear-coefficient-source.md) | For every admitted canonical primitive parent, the supplied equivalent form has three positive coefficients of fewer than $`3n/4`$ bits and $`\mathbb E\omega\le12\log n+186`$ for each. A public total cap $`W\le200\mathrm{bitlength}(n)`$ accepts with probability at least $`51/100`$. With a complete helper factorer $`A`$, the charged operation costs $`\mathrm{poly}(n)+O(\mathcal T_A(\lfloor3n/4\rfloor))`$, including all rejected shears. Six Lean statements check actual algebra and height. A complete bound $`n^{O(1+\log\log\log n)}`$ is derived only under the separately stated, unproved public class-root reader hypothesis; it is not added to the complete-algorithm table |
| [A paid two-discriminant private class source](two-discriminant-class-source.md) | For a distinct odd semiprime, polynomial expected work returns a factor or prepares a private class and its public square in one of two fundamental discriminants. The unpreempted source retains the exact uniform square-root fiber after a public guard. Each raw proposal accepts with probability at least $`1/(2560n^2)`$; factored integers are generated directly, with no factorer calls in preparation. Every public coefficient has at most $`\lceil n/2\rceil+6\mathrm{bitlength}(n)+3`$ bits, so optional complete records need only three calls at that size. Six finite identities are Lean-checked, with existing actual square-fiber lemmas reused. A public class half would give a factor with probability one half; acquiring that half remains an additional obligation; the following row supplies the all-input source extension |
| [A paid class source for arbitrary composite inputs](all-order-class-source.md) | Polynomial expected work prepares a private class and its public square in one of two possibly nonmaximal orders, or returns a factor sooner. No input, conductor or core factorization is acquired. The guarded raw rate is at least $`1/(163840n^4)`$; every public coefficient has $`n/2+O(n/\log n)`$ bits. Optional complete records require only three calls at that size after preparation. The unpreempted root fiber has probability ratio at most two, giving factor probability at least one third if an independent public half is obtained. Four finite conductor and prime-cutoff claims are Lean-checked. Class halving and the complete recursive cost remain separate obligations |
| [Rational calibration of an actual square unit](endpoint-rational-square-calibration.md) | For positive $`x,c`$, the cubic with gap $`4x+4x^4c^2`$ has an explicit square of its supplied unit. Calibration is rational: $`x=tB(t),\ c=B(t)^{-2}`$, where $`B(t)=2t^2+2t+1`$. Good parameters cover at least $`1/16`$ of input squares after trial division through eleven. A finite public inverter for the **supplied** equation $`B(t)^2=R`$ has expected factoring cost at most $`2\mu_N/\rho_N`$; an inverter succeeding on every admitted image gives $`32\mu_N`$ when its cost on all inputs is charged. Forward generation already knows the root and supplies no independent comparison. Eight finite Lean statements check the identities and actual quartic fibers. No inverse algorithm or reduced input size is supplied |
| [An actual square coefficient in the shared field](endpoint-square-coefficient-source.md) | General signed-coefficient irreducibility permits $`C=c^2`$ with acquired public calibration. Public square corrections return a factor, an original-incidence modular square certificate or a degree-$`2k+1`$ one-real field, in at most two epochs in expectation and polynomial mean bit work. The sole retry has probability at most $`4/\varphi(N)\le1/2`$. Weights equal to one modulo eight make the unit classes everywhere unramified. Twelve Lean statements prove actual irreducibility, square-coordinate identities and finite retry counts. The new coordinate is not an extra useful class; no returned-field global-square rate is supplied |
| [Exact local squareclasses and public correction](endpoint-dyadic-squareclasses.md) | For the earlier law $`C\equiv2\pmod4`$ and odd endpoint weights, the entire dyadic square condition is the one row $`\sum_i e_i(w_i-w_0)/2=0\pmod2`$. Public CRT lifts $`w_i\equiv R_i\pmod N`$, $`w_i\equiv1\pmod4`$ remove this row in polynomial work with unchanged original images and private fibers. The remaining global classes are everywhere unramified; a class-group two-rank below $`k`$ would force a useful relation. Four finite identities and termination claims are Lean-checked; no bound on that source's class-group rank is supplied |
| [Fresh uniform scalar lifts](endpoint-random-lift-square-bound.md) | For the earlier $`C\equiv2\pmod4`$ law, fixed weights and $`C=C_0\pm4Nt`$ with uniform $`0\le t<T`$, the nonzero square-kernel probability is at most $`\min(1,A_0\,2^{591k+472}(\Lambda+1)^{10}/\sqrt T)`$, with absolute $`A_0`$ and explicit logarithmic-height bound $`\Lambda`$. At $`T=N`$, $`W<4N`$ and $`k=O(\log n\,\log^{\ast}n)`$, this is $`n^{O(\log^{\ast}n)}/\sqrt N`$. This ordinary effective-Hilbert bound concerns that field-branch law only, not canonical or targeted lifts or all factor exits |
| [Arbitrary unit images in one field](common-field-endpoint-source.md) | For $`k\ge1`$ distinct unit residues different from one, deterministic polynomial work returns a proper factor or a one-real degree-$`2k+1`$ field with $`k`$ global norm-one units having exactly those images. Coefficient bits are $`O(kn)`$; a simple modular map and legal square-root specialization are acquired, with no prime-label or factorization input. Public choices preserve supplied complete private-root fibers. Five finite polynomial statements and five [actual field-algebra statements](endpoint-field-algebra-formalization.md) are Lean-checked, including rational irreducibility and a unit in the integral closure. The ambient unit rank is also $`k`$. For $`k=O(g(n)\log n)`$, enumerating the $`2^k`$ square tests fits $`n^{O(g(n))}`$; a useful-rate lower bound remains to be proved |
| [Known squares with distinct auxiliary primes](known-square-parent-lifts.md) | For $`m\ge2`$ supplied distinct parent primes $`p_i\le L=\lceil N^{1/d}\rceil`$, acquire $`w_i=p_i\ell_i^{2e_i}`$ with $`L\le w_i<B^2L`$, $`B\le16(m+1)^2`$, primitive points and full target factorizations in polynomial expected work. Expanded operands have $`O(n/d+\log(m+2))`$ bits. The weights are pairwise coprime and the joint lattice has index one; a common auxiliary base could instead normalize away. Original root directions are preserved by known square corrections. Five finite claims are Lean-checked. Common field values, signature and useful relation acquisition remain additional requirements |
| [Universal cubic unit source](principal-anchor-unit-compiler.md) | Every unit residue $R_0$ modulo odd $N$ has a one-real cubic presentation and a nontrivial norm-one global unit mapping to $R_0$, acquired deterministically in polynomial bit work with $O(n)$-bit coefficients. The derivative maps to $R_0^{-1}$, so exact field-square readout is legal. Public-only choices preserve any supplied complete saved-root fiber; a fresh unit-square source costs polynomial mean work. The [actual canonical admission](universal-cubic-square-admission.md) is at most $7560/\sqrt N$; the specified fresh repetition, including its initial gcd exits, needs $\Omega(\sqrt N)$ trials on balanced inputs. This concerns that source and procedure. The companion principal-anchor compiler acquires integer-coordinate units from actual square targets |
| [Deterministic prescribed-parent points](deterministic-parent-point-source.md) | For each supplied odd prime $`p_i\lt Q`$, two candidate shifts acquire a primitive point with $`Qa_i-rb_i=-p_i`$, prescribed denominator parity and $`Q\lt b_i\lt5Q`$. Pair determinants satisfy $`0\lt\lvert D_{ij}\rvert\lt5P_{\max}`$. Complete work is polynomial in the written labels. The original product-root incidences are retained; individual primes acquire no new private root choices. Five finite arithmetic statements are Lean-checked |
| [Calibrated common-field bound](calibrated-prime-target-bound.md) | A primitive one-real degree-$`d`$ equal-value completion with at least $`(d+3)/2`$ points, the actual root modulo $`N`$ and global-unit ratios requires $`N\le(2P_{\max})^d`$. The ordinary minimal-polynomial argument supplies $`v\mid q^d`$; four finite Lean statements prove the weighted geometric inequalities. The guarded old short-parent schedule fails this test. Exact integer common-target acquisition by Smith normal form is polynomial; it does not acquire the remaining field conditions |
| [Angular batch and small determinant quotients](angular-cluster-point-source.md) | For one fixed eligible set of density at least $`\delta_0`$, the finite capped algorithm returns $`m`$ distinct points in one cell with probability at least $`1/16`$ when $`\delta_0T\ge8mJ`$. Complete repeated mean is at most $`192\mu m/\delta_0`$ on a promised good environment. Exact polygon draws and the actual-count choice of $`J`$ give $`0\lt |D_{ij}|/\ell\le C m/\delta_0`$ for primitive parent-lattice points, with full quotient factorizations in $`\mathrm{poly}(m,\delta_0^{-1})`$ work. The original per-point operand bound is retained; no thin-strip smoothness estimate is assumed. Thirteen finite occupancy/fiber statements are Lean-checked. Common field values and independent original seed incidence remain separate requirements |
| [Equal prime targets in one cubic](prime-target-cubic-compiler.md) | The standalone fresh-seed wrapper has polynomial complete expected field-or-factor work. Its field branch acquires three primitive value-five points, a simple incoming prime root and a field with one real embedding. The two units are exactly $`\eta,\eta^3`$. One complete original root fiber is retained, but the kernel vector $`(1,1)`$ has zero useful incidence. Five finite algebra and trace statements are Lean-checked; no complete factoring improvement follows |
| [Separated-point feasibility](real-center-point-bound.md) | In degree $`d=2g+1`$ with one real embedding, $`g+2`$ points with absolute form values at most $`M`$, denominators at least $`V`$ and slope spacing at least $`\delta`$ require $`M\ge(V\delta/2)^d`$. The exact rational comparison has polynomial bit cost. Three finite geometric statements are Lean-checked; clustered slopes and unequal denominators are not excluded |
| [Square kernels in full odd-field tensors](odd-field-norm-pooling.md) | Separate normalized kernels and one rational norm calculation acquire the entire supplied tensor kernel in $`\sum_i(d_i!)^{O(1)}\mathrm{poly}(L,k+1)`$ expected work. Certificates stay factored across fields; no tensor basis of degree $`\prod_i d_i`$ is constructed. A supplied common odd-degree base uses one additional kernel reader in that base. For the actual square-norm ratios, the full tensor kernel is the direct sum of local kernels, so independent-field pooling creates no new directions. Modular evaluation keeps explicit norm-unit gates. Four actual algebraic statements are Lean-checked |
| [Clustered cubic source](clustered-cubic-unramified-source.md) with its [actual admission audit](clustered-cubic-admission-bound.md) | Polynomial complete acquisition gives two everywhere-unramified norm-one classes in one cubic field with one real embedding and all sixteen original private root choices. Three polynomial square tests find their useful kernel. Under this prime-calibrated law its nonzero probability is at most $`\mathrm{poly}(n)N^{-1/3}`$; every larger polynomial-bit prime scale still gives at most $`N^{-1/4+o(1)}`$. Including its listed earlier gcd exits, fresh repetition on large balanced inputs costs at least $`N^{1/3}/\mathrm{poly}(n)`$ at the selected scale. This is an actual bound for that procedure, not for factoring in general or for a different coefficient law. Ten finite source-algebra and gcd-core claims are Lean-checked |
| [Three primes in a short cluster](short-prime-cluster-source.md) | Polynomial complete source-or-factor work returns three distinct primes in $`(N/2,N)`$ within a window of $`128n^2`$, or $`512n^2`$ with all three congruent modulo eight. Both modes have raw acceptance at least $`1/(49152n^3)`$ and retain all sixteen conditional private root pairs. All pair determinants are completely factored in polynomial work. Fifteen finite chart statements are Lean-checked; prime supply, counting, the source law and costs are ordinary |
| [Two unramified classes in degree seven](clustered-square-ideal-source.md) | The close cluster supplies two independent original seed incidences in one acquired monic degree-seven field at polynomial mean cost. Known-square targets and explicit Euclid certificates give actual written-order square ideals; neither the calibration constant nor a norm or discriminant is factored. Both classes are totally positive and locally square at dyadic places, with even finite valuations. Three polynomial square tests find their entire useful kernel. Its dimension $`r`$ gives success $`1-2^{-r}`$; raw probability $`\tau_N=\Pr(r>0)>0`$ yields at most $`2\mu_N/\tau_N`$ expected work with $`\mu_N=\mathrm{poly}(n)`$. A useful rate for this source remains unproved. Five new finite structured-form and actual-ideal statements are Lean-checked |
| [Polynomial number-field square kernel](polynomial-number-field-square-kernel.md) | Using Cureton–Thorner's universal zero-free theorem, arbitrary supplied nonzero atoms in a supplied field have their entire binary square-product kernel and exact basis roots computed in deterministic polynomial bit work, including the degree. The [analytic appendix](smoothed-prime-ideal-estimate.md) proves smoothed error constant 20 and the common numerical cutoff $`X=(64\Lambda)^{64}`$; no subset scan or integer factorization is needed. Integral traces and the original trace Gram matrix bound root coordinates directly. Five finite local claims check the exhaustive loop, complex weight, finite sum and cutoff; external verification, analytic coverage and bit costs have the separate [scope](polynomial-kernel-formalization.md). Useful source dependencies and the complete factoring exponent remain separate. The [earlier factorial-degree proof](number-field-square-kernel.md) is independent of the new analytic input |
| [Two unramified classes in one acquired field](balanced-two-block-unramified-source.md) | For $`N=pq`$ with distinct odd primes, polynomial complete mean work returns a factor or a monic degree-thirteen field with two totally positive, everywhere-unramified classes and two independent original seed incidences. Three polynomial square tests find their entire kernel. For class rank $`r=0,1,2`$, conditional factor probability is $`3/4,1/2,0`$. With raw rank probabilities $`\pi_0,\pi_1`$, fresh repetition costs at most $`\mu/(3\pi_0/4+\pi_1/2)`$, where $`\mu=\mathrm{poly}(n)`$ and $`\pi_0+\pi_1>0`$. The auxiliary $`\ell^7`$-candidate menu is also polynomial and can be exhausted. A useful rank-drop or menu-coverage rate remains to be proved; five finite Lean statements check the shared algebra, square ideals and sign argument |
| [Everywhere-unramified square-class source](shared-determinant-unramified-source.md) | For $`N=pq`$ with distinct odd primes and even $`m\ge2`$, polynomial complete mean work returns a proper factor or constructs a monic degree-$`2m+1`$ field, a totally positive $`\gamma`$ and an explicit invertible square ideal. The quadratic algebra is unramified at every finite place and split at all real and dyadic places, already for $`m=2`$ in degree five. The element-square event is vanishing of its particular quadratic character of the ordinary class group. Expected repeated work is at most $`2\mu_{N,m}/\sigma_{N,m}`$ when $`\sigma_{N,m}\gt0`$; no vanishing-rate or odd-class-number frequency is assumed. Five finite Lean claims support the ordinary local and class-field proof |
| [Balanced prime-coordinate batch](balanced-prime-coordinate-source.md) | For every requested $`h\ge2`$ and distinct-odd-prime semiprime, complete source-or-factor work is $`n^{O(h)}`$. The source returns $`2h`$ distinct unit primes in $`(N/2,N)`$ with an exact balanced integer sum and all $`4^{2h-1}`$ conditional private root choices. A finite trial-division fallback covers large $`h`$. Taking $`h=O(\log^{\ast}n)`$ fits the slowly growing source budget. One rational isotropic vector is acquired; a maximal isotropic plane, useful squareclass relation and complete exponent improvement are not supplied. Ten finite chart and additive-energy statements are Lean-checked |
| [Shared source with an explicit square ideal](shared-determinant-even-ideal-source.md) | For $`N=pq`$ with distinct odd primes and even $`m\ge2`$, polynomial complete mean work constructs a monic degree $`2m+1`$ field, a totally positive aggregate $`\gamma`$, and an explicit invertible ideal $`I`$ in the written order with $`I^2=(\gamma)`$. This removes finite odd valuations at every prime, including index primes and two, without factoring determinants or computing a maximal order. The element-square test and original-seed readout remain polynomial. Expected repetition costs at most $`2\mu_{N,m}/\sigma_{N,m}`$ when $`\sigma_{N,m}\gt0`$; the required rate for an element square under this new law remains to be proved. Six finite coefficient, ideal and sign statements are Lean-checked |
| [One common field with shared determinant targets](shared-determinant-target-source.md) | For $`N=pq`$ with distinct odd primes and even $`m\ge2`$, a fully acquired prime-seed trial has mean $`\mu_{N,m}=\mathrm{poly}(n,m)`$, constructs one monic degree $`m+3`$ field, and tests an explicit square-norm aggregate. A deterministic negative constant shift makes the aggregate totally positive; the discarded canonical lift has square probability zero under its size guard. A positive test yields a nonzero original-seed certificate and conditional factor probability $`1/2`$. When the corrected law has $`\sigma_{N,m}\gt0`$, expected repeated work is at most $`2\mu_{N,m}/\sigma_{N,m}`$; a useful lower bound for that rate remains to be proved. No norm factorization is needed. Optional endpoint factor records for $`m\asymp d`$ retain the $`\alpha/2`$ smaller-input bound |
| [Degree-flexible one-point source](degree-flexible-planted-point.md) | For a fixed polynomial-time computable odd schedule $`d\to\infty`$ with $`d^2\mathrm{bitlength}(n)=o(n)`$, complete mean $`P_d(n)(1+\overline T_A(8\lfloor n/d\rfloor))`$ returns a factor or a new field with one factored smooth value. Every failed factorer call has the same smaller operand bound. Three finite cutoff/floor statements are Lean-checked. The new field is sampled after its point; useful same-field relations and a complete exponent transfer are not supplied |
| [One-point smaller-input transfer](planted-point-exponent-transfer.md) | Uniform complete mean $`P(n)(1+\overline T_A(8192\lceil\sqrt{n\,\mathrm{bitlength}(n)}\rceil))`$ for a factor or a new field with one factored value. An auxiliary exponent $`\alpha`$ becomes $`\alpha/2`$ for this operation; the current factorer gives $`\exp(n^{1/6+o(1)})`$. A complete factorer still needs joint acquisition and useful relations in a shared structure. Four finite parameter statements are Lean-checked; source and mean-work proofs are ordinary |
| [Repeated prime coordinates](repeated-prime-coordinate-source.md) and [shared columns with public square corrections](repeated-shared-prime-columns.md) | The source returns $`m`$ distinct prime representations of one saved square, or a verified factor, in polynomial expected work. For any reached $`k`$-tuple of unit squares, public square corrections acquire $`m`$ shared prime columns (or a verified factor when the finite column guards fail) in $`n^{O(k)}\mathrm{poly}(m)`$ conditional expected work, preserving all original private fibers and explicit parity pullback. Thus $`k=O(\log^{\ast}n)`$ fits the intended source budget. Repetition supplies coordinate choices, not new seed directions or a field-admission rate |
| [Planted linear coefficients](planted-linear-source.md) | Each directly sampled coefficient hyperplane has exact likelihood ratio $`N`$, and $`r`$ independent rows have ratio $`N^r`$. Thus raw admission $`q`$ and $`u`$ acquired independent useful relations give success at least $`q-N^r2^{-u}`$. The finite source, likelihood extraction and subset-sum fibers are Lean-checked. A one-row quotient has unequal local dimensions with probability at least $`3/4`$ at $`k=2n+1`$, but its explicit basis has $`2^k`$ entries. A deterministic Boolean presentation already gives unequal dimensions; no efficient compressed dimension comparison follows |
| [Biased relative signs and bounded disclosure](relative-sign-mass.md) | A source with relative-sign point mass at most $`2^{-(k-c)}`$ and $`u\ge c+1`$ independent useful relations has success at least $`1/2`$. Alternatively, starting from uniform relative signs, $`M`$ additional disclosure labels and raw admission $`q`$ give success at least $`q-M2^{-u}`$. The finite fiber and rational-mass bounds are Lean-checked. Source acquisition, disclosure and total cost remain charged |
| [Uniform auxiliary square values](square-class-small-representatives.md) | For any old rational class space of rank $`r\le2^L`$, $`L\ge4`$, useful alignment is at most $`27e^{L+1}N^{-1/L}`$. At rank $`n^{O(g(n))}`$ this is below the needed rate for slowly growing $`g`$, including iterated logarithms. The finite weighted projection/counting steps are Lean-checked; real-power and series estimates are ordinary. An arithmetically biased source is needed for this route |
| [Pooling independent quadratic blocks](pooled-quadratic-blocks.md) | A gcd-selected integral representative lets all blocks share one rational matrix in polynomial written-input work. For independent original seeds, the useful parity dimension is exactly $`w+\dim D-\dim A`$, charging helper-only relations. A unit helper discriminant in $`A\setminus D`$, with an acquired public root, adds one useful old-seed direction. The root and rank identities are Lean-checked; acquiring such helpers at a paid rate is the next source target |
| [Entire square-class kernel in one quadratic field](quadratic-squareclass-kernel.md) | For $`k`$ supplied nonzero elements of total written length $`B`$, two rational square-class calculations acquire a basis of every global-square binary product and exact roots in polynomial bit work; $`O((1+k^2B)^6)`$ is a conservative elementary bound. Gcd refinement needs no integer factorization and no $`2^k`$ subset scan occurs. The algebraic equivalences are Lean-checked; the source must still supply a nonzero useful parity |
| [Complete kernel in a quadratic tower](quadratic-tower-square-kernel.md) | For a proper depth $`t`$ tower over $`\mathbb Q`$, degree $`D=2^t`$, tower/atom bit lengths $`A,B`$ and $`k`$ nonzero atoms, the entire binary square-product kernel and exact basis roots cost $`\mathrm{poly}(D,A,B,K_{\ast})[CK_{\ast}]^{O(t)}`$, where $`K_{\ast}=k+t+2`$. At most $`2D-1`$ reader calls occur; no seed-subset enumeration or integer factorization is used. Polynomial external input bounds and $`t=O(\log^{\ast}n)`$ give $`n^{O(\log^{\ast}n)}`$ acquired-input work. The depth factor is retained. Twenty new norm-algebra and finite-envelope statements are Lean-checked; complete induction, Weil heights, coordinate control and bit work are ordinary proofs. No source rate, modular specialization or complete factoring improvement follows |
| [One-prime capture](slow-growth-one-sided-annihilator.md) | Complete expected work at most $`P(n)+2\mu_N/\pi_N`$ for raw capture at either prime. No local independence is assumed. The target $`n^{O(g(n))}`$ permits both trial work and inverse capture probability to have growing exponent; the explicit odd smooth-order schedule fits $`L=n^{O(g(n))}`$, but its required rate is unproved |
| [Full two-Sylow capture](full-two-sylow-annihilator-capture.md) and [cached probes](full-two-sylow-probe-cache.md) | The new exact-fiber source captures smooth local point orders of either parity, with factor probability at least half its raw one-prime capture probability. Every accepted curve has an order-eight subgroup and odd local point-order part less than $`\ell/4`$. One short scalar update reuses both the annihilator point and its terminal half-scalar; no expanded product is written. Complete streamed work is $`O(n^3(\pi(L)+J+1)+L\log(L+2)\log\log(L+3))`$ for $`J`$ checkpoints. Thirteen source/readout and three cache identities are Lean-checked. Useful smooth-order mass or conditional residual-order contraction remains unproved; the complete factoring exponent is unchanged |
| [Odd-order curve frequency](odd-order-curve-frequency.md) | For every fixed saved unit square, odd order at both primes has probability at least $`1/64`$ after trial division through eleven. An odd annihilator $`m\lt N`$ exists on that event. The torsion translation and finite count are Lean-checked; group, Hasse and source laws are ordinary. No annihilator acquisition or new complete bound follows |
| [Prescribed-point division polynomials](prescribed-point-division-polynomials.md) | For odd $`m`$, exact parameter degree $`(m^2-1)/4`$ and unit leading coefficient survive every odd characteristic. A fixed scalar menu pays its root-count union; an adaptive numerical output $`m\le M`$ has raw joint admission at most $`M^5/(16N)`$. This does not bound arbitrary large scalars of short encoding or earlier factor exits |
| [One saved square and an odd point annihilator](odd-annihilator-square-certificate.md) | Curve acquisition has constant expected retries; a supplied public odd annihilator of bit length $`b_m`$ is verified and converted to a public square root in $`O((1+b_m)n^3)`$ bit work, giving conditional factor probability $`1/2`$. Complete work is at most $`2\mu_N/\rho_N`$ when the actual joint admission rate is $`\rho_N>0`$; acquiring the annihilator and bounding that rate remain open |
| [Joint rational square feedback](joint-feedback-degree-bound.md) | For three fresh uniform square inputs, degree at most $`D`$ and odd relations with numerical exponents bounded by $`E`$, admission is at most $`2^{11}E^5(2D+1)^2/N`$. A predetermined menu multiplies this by its size; the actual capped prime batch adds a factor at most $`8L^3`$. Polynomial degrees, menu sizes, proposal caps and numerical exponent bounds still give inverse-exponential admission in $`n`$ |
| [Shared elliptic-tripling update](joint-feedback-degree-bound.md#6-a-simultaneous-elliptic-tripling-square-correction) | Polynomial work for a prescribed polynomial number of updates; common translation and invariant differences are Lean-checked. The exact fresh-square conditional law shows saturation of the $`3`$-primary subgroup. No lower bound on the required averaged success rate, or improved complete factoring bound, is claimed |
| [Variable-size prime seeds](variable-size-prime-seed-source.md), $`D=\lceil N/H\rceil`$ | Complete source-or-factor work polynomial in $`(n,k,D)`$, with the guarded sampling cost linear in $`D`$. Choosing $`H=\lfloor N/n^C\rfloor`$ for fixed $`C`$ gives polynomial work and a $`C\log_2n+O(1)`$ bit reduction per prime coordinate; this is not a fixed-fraction descent |
| [Three units in any cubic](three-seed-cubic-interface.md) | An elementary $`1/6`$ logarithmic separation gives a collision among $`O(B^6)`$ exact products and a primitive odd relation. Four-anchor interpolation, integral normalization and the common modular map have polynomial bit cost. No discriminant-sign test is required; three full saved-root fibers give conditional factor probability $`1/2`$ |
| [Four prime-anchor points](four-prime-anchor-points.md) | Polynomial expected point acquisition with separated slopes, three parity classes and exact conditional product law. Despite removing the signature gate, this independent law has useful cubic admission at most $`\mathrm{poly}(n)/N`$; a correlated image construction remains necessary |
| [Full-size prime seed batch](full-size-prime-seed-source.md) | Polynomial expected bit work in $`(n,k)`$ for $`k`$ saved seeds with distinct prime coordinates in $`(N/2,N)`$ and one common denominator, or a factor in the finite/large $`k`$ fallback. Complete batch success at least $`1/8`$ per acquired denominator under the guards; all $`4^k`$ conditional private choices remain. This removes the lattice search but gives no smaller-parent guarantee |
| [Growing shared-prime seed batch](many-shared-prime-seeds.md) | $`2^{O(k^2)}n^{2k+O(1)}`$ expected bit work, with full conditional $`4^k`$ private fibers. For $`k=O(\log^{\ast}n)`$ this is $`n^{O(\log^{\ast}n)}`$ seed-or-factor acquisition. The useful-relation cost is separate |
| [Correlated conic joint cubic](conic-joint-cubic-source.md) | Polynomial expected acquisition, raw conic success at least $`1/3`$, two norm-one units and one common map with all sixteen private root pairs retained. The one-real branch has probability at most $`432/N`$ |
| [All original square parities in that conic cubic](conic-cubic-square-admission.md) | Real signs reduce the totally real branch to one candidate; its square certificate satisfies a Pell equation. Only $`O(\log N)`$ coefficient values qualify, so the actual accepted-conic useful-square probability is at most $`O(\log N/N)`$. Earlier gcd factor exits are outside this bound |
| [Two seeds with a shared prime denominator](shared-prime-coordinate-source.md) | Raw acceptance at least $`2^{-41}n^{-5}`$ after fixed integer guards. Exact three-dimensional LLL plus 175 candidate comparisons, primality tests and all failed proposals give polynomial expected work. Accepted public images have a correlated joint law; conditional private fibers remain independent |
| [Three parity classes of point anchors](composite-label-point-source.md) | Polynomial expected acquisition at $`M=N^2`$, including the larger shared-prime coordinate scale and an alternative with two-prime labels. All pairwise determinants are odd; known square corrections preserve both complete seed rows |
| [Complete cubic decision for three anchors](three-anchor-cubic-acquisition.md) | A determinant gcd acquires the maximal common target; integer normal form decides compatibility; parity is automatic on the acquired three classes. A Sturm calculation tests a constant-size set of integer candidates for a negative discriminant. Both success and rejection have polynomial bit cost |
| [Preferred shared-prime three-anchor admission](independent-anchor-admission-bound.md) | Complete attempt mean is polynomial, but field admission is at most $`\mathrm{poly}(n)/N`$ for polynomial-height selectors. Allowing polynomial mean work and rare large written certificates still gives admission at most $`\mathrm{poly}(n)N^{-1/5}`$. Early factor exits are outside these upper bounds |
| Correlated point construction with full mean work $`\mu_N`$, admission probability $`s_N>0`$, and two independent full conditional saved-root fibers | The acquired cubic decision and reader give expected work at most $`2\mu_N/s_N`$. The new correlation law, its acquisition cost and a useful lower bound for $`s_N`$ remain to be proved; the independent point law cannot supply the desired admission rate |
| [Uniform resampling in a fixed cubic](fixed-cubic-point-support.md) | At most $`66B_0+1`$ bounded-height point ratios are norm-one units, with an explicit coefficient bit bound $`B_0`$. Uniform eligible-point success is at most $`(66B_0+1)/\lvert\mathcal E\rvert`$; the result does not bound joint field-and-point construction |
| [Prime-coordinate private seeds](prime-coordinate-private-source.md) | For each fixed distinct-odd-prime semiprime, acceptance is at least $`1/(3200(\log N)^2)`$ beyond the stated fixed initial range. Exact two-dimensional reduction and primality tests give polynomial expected work, one complete prime pair per seed, and full independent saved-root fibers; no recursive coordinate factorization |
| [Square rational-cofactor points](square-rational-cofactor-point-source.md) | Polynomial work per capped request, with inverse-polynomial raw acceptance on a common environment event of probability $`1-O(P_{\max}^{3/2}(\log M)^3/M)`$. Explicit square roots remove rational cofactor parity columns. With $`M=N^2`$ the source supports the prime-coordinate parents |
| [Flexible-scale cubic source](flexible-scale-unit-source.md) | For supplied points, cubic coefficient acceptance is at least $`1/270336`$; the content-unit gate leaves field-or-factor probability at least $`1/540672`$ under tested guards. Polynomial-bit discriminant adjustment supplies one real embedding for one pair. This is a polynomial one-pair source, with a common modular map; two-row field sharing remains separate |
| [Elementary two-unit cubic reader](elementary-cubic-unit-readout.md) | In one acquired cubic field with one real embedding, a $`1/33`$ logarithmic gap proves a collision among $`O(B_0^2)`$ exact products, where $`B_0`$ is a coefficient bit length. Polynomial work gives a primitive odd relation; two independent complete saved seeds under one common map then give factor probability $`1/2`$ |
| Joint two-seed field construction, with complete trial mean $`\mu_N`$ and success probability $`s_N>0`$ | Expected factoring work at most $`2\mu_N/s_N`$. The preceding component bounds do not supply the shared-field acquisition rate; every failed joint attempt remains charged |
| [Equal determinant targets at internal parents](equal-determinant-global-unit-source.md) | A negligible point-stage power-test loss permits the singleton target $`D`$ and gives a global unit, removing the previous support above $`3`$. This internal variant retains the earlier rational-point scale; its finite quotient and derivative proofs reuse existing Lean statements |
| [Equal-target global units](common-value-global-unit-source.md) | Polynomial postprocessing of the acquired point/field data gives an integral degree $`d`$ polynomial and explicit unit inverse. Paired top field rank is at most $`d-1`$, without discriminant support; the selected internal ratios need only primes over $`3`$, giving rank at most $`2d-1`$. Saved-seed square corrections are explicit. Shared-field surplus and rational cofactor rank remain to be acquired |
| [Distinct-top point and field source](planted-top-square-unit-source.md) | Acquires genuine top incidence with singleton targets $`F(P_i)=D^2`$. For supplied points, the admitted coefficient trial has probability at least $`67584^{-128}/8`$, with polynomial expected work; the rational point searches retain their existing exponential scale and caps. The old unconditioned pool law is not transferred |
| [Strongly centered fiber mixture](strong-center-fiber-mixture.md), with a polynomial-cost uniform compatible-target sampler and polynomial output encodings | Counts satisfy $`7V_0/8\le\lvert\mathcal F_t\rvert\lt 8V_0/7`$. Approximate count weighting and fiber sampling give the union-conditioned law within $`\varepsilon`$ in $`\mathrm{poly}(\text{input size},1/\varepsilon)`$ expected work, with fewer than four rejection trials on average. Target and joint-multiplier guards remain explicit |
| [Dense affine coefficient fiber](affine-coefficient-fiber-sampling.md), with a verified central point and mesh bound | Approximate-uniform output supported on the exact integer fiber, with total variation error at most $`\varepsilon`$ and work $`\mathrm{poly}(\text{input size},1/\varepsilon)`$. Growing-point applicability is proved in sufficiently small source boxes; the stronger-center row above adds mixture weights, while compatible targets and shared relations remain separate |
| [Compatible internal pairs for square targets](square-target-point-pair-source.md) | Two fixed parity-restricted rectangles give separated points and odd determinant; the extra parent valuation has uniformly negligible mass. Expected pair work on the common good event is $`O((\log B/\rho)\mathcal C_{\rm rat})`$. Explicit proposal caps give uniform component mean $`\exp((1+o(1))\Lambda_b)`$ using the retained exact recursive predicates; this is not polynomial in $`n`$ |
| [Square cofactors and a simple parent root](planted-parent-root-gate.md) | Polynomial expected work for supplied compatible points; no factorization or smoothness of $`\delta`$ in $`\Delta=\ell\delta`$ is required. The preliminary target test has acceptance at least $`1/2`$; with the explicit primitive/leading gates the whole trial retains at least $`p_2/4`$, where $`p_2=67584^{-128}/4`$ |
| [Square-ideal certificates outside bad support](planted-square-cofactor-ideals.md) | Deterministic polynomial HNF work gives $`I^\circ=\mathfrak p(J^\circ)^2`$ without factoring the cofactor or discriminant. Two same-parent atoms have parity support bounded using $`d\,\mathrm{bitlength}(T_0)`$ and the class group, with no $`\pi(B)`$ term; global-square detection and useful seed incidence remain separate |
| [Two planted smooth values in one field](planted-two-smooth-values.md) | Exact original coefficient law conditioned on both restricted value shells; polynomial expected expanded-input work, with acceptance at least $`67584^{-128}/4`$, for supplied separated primitive points and compatible factored targets. The internal-parent variant uses $`\Delta=\ell\delta`$ with $`\delta`$ smooth. Point acquisition and shared-rank estimates are separate |
| [One planted smooth value at a supplied point](planted-smooth-value-field-source.md) | Exact original coefficient law conditioned on a central smooth shell, with its factorization, in polynomial expected expanded-input work; degree-independent acceptance at least $`132^{-48}/4`$. Point acquisition is separate |
| Uniform eligible-point mixture for one planted top field | Its exact density and the existing second moment transfer any raw bad event with only a polynomial factor times the square root of its probability; the eligible-point draw is paid, and no whole-pool law is inferred |
| [Implicit bottom-prime recognition](implicit-base-recognition.md) | Verified small-prime lists without enumerating the base; per call $`L_B[2/3,O(1)]\mathrm{poly}(n)L=\exp(o(\Lambda))`$, with completeness error at most $`2^{-L}`$. A padded $`K`$-call epoch has disagreement probability at most $`K2^{-L}`$; the column bound and complete exponent are unchanged |
| [Controlled real and dyadic candidate span](adjacent-seed-square-candidates.md), $`h=0`$, $`s=2k+1\ge3`$ | Polynomial expected source work, no extra rejection; all $`k`$ pair parities and their products pass both necessary local tests |
| [Two reference powers](reference-power-gate.md), $`r\in\{1,2\}`$ | Polynomial acquisition; public derivatives differ by $`-4`$, giving a factor or a unit derivative with no rejection; field degree increases by at most two |
| [Global square query](canonical-global-square-readout.md) in the selected field | Polynomial work in growing degree and expanded inputs; every returned square root has a legal modular readout, with conditional factor probability $`1/2`$ |
| [Finite local-character filter](local-square-character-filter.md) of acquired rank $`r`$ | Polynomial expected work for a polynomial-size charged prime menu; every row annihilates global squares and is evaluated from degree-four pair numerators |
| [Ratio norm-resultant](ratio-square-specializations.md) for one nonempty selected set $`J`$ | Polynomial construction; degree at most $`2\lvert J\rvert`$ in the completion parameter and $`2d`$ in the root variable, with the original square event; an odd-degree rational factor is an exact certificate and supplies the root |
| One designated ratio $`U_{2j+1}/U_{2j}`$ | It generates every acquired odd-degree field; the norm polynomial has parameter degree exactly two, and rational reducibility is exactly the square test |
| [Bounded norm certificate](bounded-norm-cofactor.md) for an acquired square on $`m`$ pairs | Polynomial rational linear algebra with $`d`$ equations and $`d+1`$ unknowns gives $`EA^2-OB^2=FH`$, $`\deg H\le2m-1`$; one pair has a canonical cofactor of degree at most one under primitive pair normalization |
| [Direct norm readout](norm-certificate-readout-formalization.md) with acquired inverses of $`E(1)`$ and $`H(1)F'(1)`$ | The actual derivative constructs an inverse for $`B(1)`$ and a residue-ring root; this finite statement is Lean-checked, while cofactor-unit acquisition remains a hypothesis |
| [Finite-order reader](order-fiber-square-readout.md) on $`k`$ acquired global roots with independent private parities | Polynomial expanded bit work without a derivative-unit premise; a factor or initial common dimension $`1\le a_0\le d`$ is acquired, and failure is at most $`a_0/2^k`$ |
| Reaching $`k\ge\lceil\log_2(2a_0)\rceil`$ with probability at least $`\rho`$ | Expected work at most $`2\mu/\rho`$, including root acquisition, generated-order construction and quotient computations; no such source rate is inferred from the reader |
| [Full occupied sign tree](order-fiber-support-trie.md) | At most $`2ka_0`$ quotient-index tests; exact failure is zero for nontranslate prime supports, otherwise $`\lvert\mathrm{Stab}(S)\rvert/2^k\le2^{v_2(a_0)-k}`$ |
| A publicly acquired nonfull fiber $`a_0\lt 2^k`$ | Factor probability at least $`1/2`$; reaching this event at probability $`\rho`$ and complete mean work $`\mu`$ gives $`2\mu/\rho`$ expected work |
| [Odd common fiber dimension](odd-fiber-determinant-readout.md), $`a_0=2h+1`$ | Smith normal form acquires a residue-ring basis; $`y_i=\det(T_i)R_i^{-h}`$ is a public root, giving exact failure $`2^{-k}`$ against independent saved coordinates |
| [Public trace projection](order-fiber-fourier-readout.md) from a nonfull fiber | Deterministic polynomial work; at most $`2a_0-1`$ masks and $`a_0`$ possible coefficient magnitudes per trace acquire one public parity root or a factor, before using saved signs |
| [Complete Gram-trace list](order-fiber-fourier-readout.md#5-deterministically-acquire-the-entire-fourier-span) | At most $`(k+1)a_0^2`$ masks acquire the full Fourier-span root basis or factor; its computed rank $`r\ge k-v_2(a_0)`$ gives exact private-comparison failure $`2^{-r}`$ |
| [Verified commuting square matrices](commuting-square-representation-readout.md), $`M_i^2=R_iI_a`$ | Deterministic polynomial matrix-only readout; at most $`(k+1)c^2`$ trace masks, with acquired algebra rank $`c\le a`$, give the full weighted Fourier-span root basis or factor |
| Matrix dimension $`2^k\nmid a`$ | Guarantees positive acquired root rank; more generally $`r\ge k-v_2(a)`$ and comparison failure is $`2^{-r}`$. A history-uniform source rate $`\rho`$ for $`r>0`$ and complete mean work $`\mu`$ gives $`2\mu/\rho`$ |
| [Prescribed $`a\times k`$ character matrix](prescribed-character-source.md) | Polynomial acquisition; coefficient bits $`O(n+a\log(n+a)+\log s)`$; the actual global square kernel lies in the supplied matrix kernel |
| Prescribed kernel $`\langle b_{\ast}\rangle`$ | One query decides whether a nonzero global square exists; useful-square probability $`\rho_N`$ contributes exactly $`\rho_N/2`$ to success, giving $`\mu_N/(\rho_{\mathrm{fac}}+\rho_N/2)`$ expected work |
| Uniform nonzero vector in the local-row kernel | Exact square rate $`(2^{k-c_{\ast}}-1)/(2^{k-r}-1)`$; if the remaining space is zero, there is no nonzero global relation |
| Reaching a query with $`c_{\ast}-r\le C\lt k-r`$ with probability at least $`\rho`$ | Expected work at most $`2^{C+2}\mu/\rho`$; full filter cost is included and no extra derivative condition remains |
| Conditional work at most $`B`$ per expected verified dimension decrease; probability of a nonzero global square kernel $`\rho`$ | Adaptive expected bound $`2(\mu_0+kB)/\rho`$; the new-row cost/progress law and frequency of a nonzero global square kernel still need proof |
| [Even-auxiliary relation test](catalogue-square-correction.md) on the whole catalogue | Polynomial processing of the acquired exact relation lattice; seed parity rank $`r`$ gives success $`1-2^{-r}`$, with no roots of unmatched units supplied |
| Conditional mean of that parity rank at least $`\eta>0`$ | Expected work at most $`2s\mu/\eta`$; establishing $`\eta`$ is the next source theorem |
| [Complete normalized quadratic catalogue](complete-normalized-quadratic-atoms.md) | At most $`d-s`$ additional atoms for $`s\ge3`$ ($`2d`$ total in general), all normalizing to integral units with acquired inverses; complete matching and relation tests in polynomial expanded work; useful rank not yet bounded |
| [Two acquired models in a common component](two-model-common-component.md) | Polynomial work with tensor dimension $`D=d_1d_2`$ and $`D(D-1)+1`$ primitive candidates; explicit discriminant rejection, factor exits and actual new seed-rank test |
| A rank $`r\ge2`$ relation matrix on one batch | Success at least $`1-2^{-(r-1)}`$, polynomial processing |
| Conditional mean rank at least $`\eta>0`$ on $`s`$ seeds | At most $`(n+2)s\mu/\eta`$ using the single-relation state |
| Conditional mean rank at least $`1+\delta`$, $`\delta>0`$ | At most $`2(s-1)\mu/\delta`$ using one batch per attempt |

Here $`\mu`$ charges a complete proposal and readout. The global-square
rows use the actual two-choice field and acquired-filter law; every
field has unit derivative. The finite filter increases square probability
pointwise while charging its work. This does not assert a smaller total
runtime or equal rank distributions. In the adaptive row, $`\mu_0`$
also reserves final readout work and $`B`$ is a uniform conditional
cost/progress bound, not an observed average. For the augmented relation
rank rows, an early proper-factor exit is assigned score $`s`$.
The resultant row concerns one selected product, not enumeration of
all $`2^k`$ products or a bound on useful specializations. The generic
pair rank is exactly $`k`$; its proof does not give the rank at the
actual prescribed integer parameter.
The prescribed-matrix rows change the coefficient distribution.
Their polynomial acquisition cost does not prove a useful-square
rate or a complete runtime improvement.
The finite-order row is a distinct reader and does not require a unit
derivative. Its actual $`a_0`$, rather than the field degree alone,
controls the sufficient root count. Global roots and their independent
public parity descriptions must first be acquired. The
[fixed-coefficient cover](simultaneous-square-cover-degree.md) has gonality
$`2^k`$, excluding a rational pencil of degree below $`2^k`$ on that fixed
curve; it does not exclude isolated points, varying coefficients or
small $`a_0`$.
The bounded norm certificate is acquired after the square root;
its small cofactor does not supply a successful source specialization.
The cost and mean-score bounds are uniform conditional bounds over
reached histories, with fresh full root fibers in each batch.
Relations are projected to
the original seed coordinates and saturated with explicit annihilator
witnesses. For the saturated relation reader, rational rank, rather
than the parity of the supplied exponents, controls the recovered
independent root fibers. The direct global-square reader instead uses
the actual nonzero seed parity of each acquired square root. The
mean-rank estimates are sufficient hypotheses, not established source
rates or additional complete factoring bounds. Polynomial $`s,\mu`$
and $`\eta\ge n^{-g(n)}`$ would give $`n^{g(n)+O(1)}`$ expected work.

The [component rank theorem](prime-helper-relation-acquisition.md)
remains a valid conditional statement. If a component
is $`f=\epsilon+BU`$ with $`h+1`$ separated helper nodes and $`u=\deg U`$,
its helper rank is at least $`h+1-u`$ for $`u>0`$, and $`h`$ for $`u=0`$.
Hence its projected seed-relation rank is at least $`s+1-2u`$, or
$`s`$ when $`u=0`$. However, the stronger
[integer-target count](component-unit-seed-count.md) gives at most
$`2u+1`$ distinct quadratic-unit targets when $`h\ge2u+2`$.
It proves irreducibility of every compatible degree-at-most $`2s+h+2`$
completion with even $`s`$ and $`h\ge s+1`$. This includes the
nonconstant-interpolant proposal: its reducible event has probability
zero, and its conditional readout bound is not a source improvement.

The scale $`k\asymp n/\log n`$ comes from a previous coefficient-height
threshold, as derived in the
[direction-count note](direction-count-and-useful-rank.md).
It neither supplies a useful completion probability nor lowers the
complete algorithm bounds above. The canonical normalized list now has
[exactly zero seed-relation rank](normalized-seed-relation-rank.md):
all $`s+h`$ supplied units are independent modulo torsion. This holds
pointwise under every public retry law. Additional quadratic atoms and
selected common components have their own acquired operations above.
Neither their output count nor a shared field proves a useful rate.

The [fixed-pool estimate](monomial-catalogue-density.md) is now explicit.
Here $`s\ge3`$ and $`p,q\ge5`$; trial division by three is a separate exit.
For a pool $`\mathcal B`$ chosen before the fresh images, put
$`m=s+h+2`$, $`D_b=3s+(m+1)\vert b\vert _1`$, and
$`A_{\mathcal B}=\sum_bD_b+\sum_{i,b\ne e_i}(1+\vert b\vert _1)`$.
The probability of a useful matching outcome is at most
$`A_{\mathcal B}(2/(p-1)+2/(q-1))`$, clipped at one.
This includes proper matching gcds. Polynomial-size pools of polynomial
numerical degree are insufficient for an inverse-polynomial rate on
balanced inputs in this specified operation. Large binary exponents and image-adaptive pools
are outside that conclusion; the square-correction test is a different
operation and needs no monomial match.

The [full-tensor calculation](full-tensor-relation-scope.md) shows that
unselected tensor pooling gives only the already acquired rational
seed span. In a selected common field, the new span is measured by
the actual intersection representations modulo old seed relations.
For global units its dimension is at most $`\gcd(d_1,d_2)-1`$.
Coprime degrees also leave only one rational tensor component;
earlier discriminant and determinant factor exits remain separate.

The [uniform-bootstrap criterion](uniform-exponent-bootstrap.md)
distinguishes that operation from a stronger reduction. A complete
recurrence $`T(n)\le n^b+n^a\max_{m^2\le n,\ m\ge1}T(m)`$ gives
$`T(n)\le K n^{2c}`$ for $`c\ge a+1`$ and $`2c\ge b+1`$.
Its children have at most $`\sqrt n`$ bits, whereas the present auxiliary
integers of size $`\sqrt N`$ have about $`n/2`$ bits. This is a proved
recurrence implication and a target for a new arithmetic constructor,
not an additional complete algorithm in the table.
More generally, for a nondecreasing positive integer rate $`g(n)`$,
the child condition $`m^{g(n)}\le n^{g(n)-1}`$ closes the analogous
recurrence with $`n^{O(g(n))}`$ work. This includes the intermediate
target $`n^{O(\log\log n)}`$ as well as a polynomial endpoint.

The [adaptive shared-work criterion](expected-shared-bootstrap-budget.md)
also permits random child sizes: conditional local work divided by
$`P(n)`$ plus the weight of newly scheduled states must not exceed
the processed state's weight. This gives expected total work at most
$`P(n)V_0`$. Retries and all cache lookups are charged; the criterion
is not another acquired factoring algorithm.

The new [top-count estimate](top-pool-second-moment.md) proves
$`\mathbb E Z_p^2\le\tau_p+D^C\tau_p^2`$ for the actual raw field law.
It replaces the pool variance ceiling by a polynomial one while
retaining the old deterministic ceiling for rejected-field losses.
The explicit pool $`J=2^{(\mathrm{bitlength}\,n)^2}`$ has
$`\log J=o(\Lambda)`$. The improved complete constant above uses
the original square certificate and reconstruction, with every
dependent cap recomputed; it does not depend on an unspecified degree
for the alternative relation-lattice algorithm.

The [retuned construction](retuned-descent-parameters.md) further sets
$`q_{\ast}=8192`$, $`\kappa=16384`$ and proof moment order
$`m=\lceil1000A\rceil`$. The changed proxy decay, character ranges,
exceptional-set propagation and raw-value cap are rechecked. Its
complete recurrence coefficients are $`(82244,32880,82042)`$, with
auxiliary inputs at most $`\lceil\sqrt{2N}\rceil`$ and
$`\lceil N^{1/4096}\rceil`$. Their strict induction margins first gave
the $`200000`$ constant. The
[exact closure](closed-descent-ledger-constant.md) proves the endpoint
$`C_{\ast}`$ for the same fixed program by taking all fixed comparison
constants above it. The least integer comparison is $`159380`$.
That finite equivalence is
[Lean-checked](descent-ledger-threshold-formalization.md);
the acquired recurrence and its asymptotic closure remain ordinary.
This tightens the existing ledger without changing the source,
readout or growth exponent; no empirical estimate or unpriced
operation is used.

The [next parameter audit](minimal-shape-parameter-retuning.md)
sets $`\kappa=12004`$, retains $`q_{\ast}=8192`$, and changes the raw-value
cap to $`\lceil N^{1/3922}\rceil`$. Its full ledger is
$`(73484,24120,73282)`$ and closes at $`C_{12004}`$ above.
The conductor, value, shape and propagation ranges are rechecked;
all dependent executable caps use the new parameter.
This is a change to actual acquisition, independent of the order
reader. The least integer comparison $`116918`$ is
[Lean-checked](retuned-shape-ledger-formalization.md);
the arithmetic and complete-cost proof remain ordinary.

The [S-unit readout](s-unit-relation-readout.md) now replaces the large
square certificate. It acquires relations on the original atoms, then
pulls that lattice back through the rows' binary exponent matrix.
Its cost is polynomial in the full acquired atom data, without
expanded row powers. This changes a parent operation; it does not
yet give a smaller complete exponent or explicit leading constant.
The [remaining value balance](algebraic-value-acquisition-scale.md)
comes from the algebraic smoothness search itself.

The [fixed-degree unit algorithm](cubic-unit-saturation.md) now acquires
a full positive unit basis from a supplied full-rank family of short units.
It then finds every monic quadratic atom with the required common ideal
and norm within coefficient
bit bound $`L`$ in polynomial work in the field description and numerical
$`L`$. For fixed rank $`r`$, the normalized-basis exponent box has
$`O_d(n^{r^2})`$ entries when its field and target logarithmic bounds
are $`O(n)`$; this is a list-size estimate, with each operation still
charged separately. The cubic and the actual degree-seven modulo-four
family meet the input conditions. This closes bounded-height search,
not the probability of admitting a fresh prescribed image or the
lookup for arbitrarily large shared powers. The complete table is
unchanged.

The [field-adaptive admission theorem](short-unit-relation-admission.md)
now quantifies the degree needed by the independent-image construction.
At polynomial expanded height it requires
$`r=\Omega(\sqrt{n/\log n})`$ for inverse-polynomial admission,
even when the field is chosen after the seeds. Growing degree is
compatible with polynomial exact relation readout. The proposed
[quadratic interpolation](growing-degree-unit-interpolation.md) now has a
[complete polynomial selector](two-star-global-selection.md) for a
supplied canonical base, distinct targets and one shared endpoint window.
Its independently sampled base source has admission at most
$`(20(s-1)+1)/\vert \mathrm{QR}_N\vert`$ for $`s>43`$. The next construction
must change the joint source or family; faster rejection sampling of
that same law does not give inverse-polynomial field admission.

The [odd-power norm search](odd-power-quadratic-norm-search.md) now
handles scale $`Q=\ell^k`$, with $`\ell`$ an odd prime and $`k`$ odd,
in polynomial work in $`k,\log\ell`$ and the coefficient-bit bound.
An exact positive generator of a supplied quadratic order replaces
enumeration up to $`Q`$. The distinct-target neighbor search is also
polynomial when $`Q+2\lt N`$, including the full interpolation tests.
This is a local complexity improvement; a compatible growing global
family has not been acquired. The constant $`-Q`$ positive-base
prototype fails its literal constant-term divisibility.

The [torsion-image readout](torsion-image-pooling.md) needs only
more supplied units than their free rank. With fresh conditional
four-root fibers, it uses at most $`M_D+2`$ admitted models in
expectation, where $`M_D=\sum_{t\le2D^2}t^2=O(D^6)`$.
Ordinary scalar-preserving specialization and odd-degree fields
reduce this to three. Thus torsion no longer requires an extra row;
the model-acquisition cost remains explicit.

The [pooled residual kernel](gcd-free-ideal-refinement.md) is now also
acquired in polynomial work in the supplied field and atom data, with
no norm or determinant factorization. Its actual rank defect
$`m-\mathrm{rank}_{\mathbb Q}(VC)`$ gives a sufficient stopping test
for an odd relation. A fixed-input growth bound under fresh row
acquisition remains to be proved; the complete-algorithm table above
is unchanged.

The [complete quadratic catalogue](bounded-quadratic-unit-catalogue.md)
removes the fixed-degree restriction for one local operation. If $`A`$
has degree $`g\ge2`$, distinct real roots and $`H`$-bit coefficients, every
monic quadratic of coefficient magnitude at most $`2^L`$ with resultant
$`\pm1`$ is acquired in deterministic $`\mathrm{poly}(g,H,L)`$ bit work.
The catalogue itself has polynomial size. The norm compiler costs
$`O(g^3(H+g)^2)`$ with schoolbook arithmetic; certified rational cells
and two-dimensional integer-hull enumeration pay for the complete
search. Thus exponentially many possible lifts are no longer scanned.
For an anchor fixed before uniform square targets, however, a required
target hits the catalogue with probability at most its number of
constant residues divided by $`\vert \mathrm{QR}_N\vert`$. The remaining improvement
must acquire the anchor and targets jointly; no new complete-algorithm
row follows from this local theorem.

The latest operations separate compact period acquisition from actual
exponent expansion, and acquire the entire completion-lift signature
condition.

| Acquired operation | Charged bound | Input or remaining condition |
|---|---|---|
| [Smooth-period integral kernel and uniform sampler](smooth-integral-exponent-periods.md) | $`\mathrm{poly}(s+m,L,\log(2M),1+\sum_{p\in\mathcal P}p^4)`$ | Acquires the least period on supplied support $`\mathcal P`$ or certifies absence; supported-coordinate smoothness supplies a sufficient explicit constructor |
| [Short signed exponent and expanded completion](short-integral-exponents.md) | Polynomial basis-reduction work, then $`\mathrm{poly}(n,s,m,E,L)`$ for $`E=\max\vert e_i\vert`$ | Actual determinant/diagonal-step bound; no assertion of uniformly small $`E`$ |
| [All signature-eligible completion lifts](signature-conditioned-monic-completion.md) | $`\mathrm{poly}(q,L_P,n)`$ deterministic preprocessing and expected uniform sampling | Expanded degree $`q`$ product and interpolant of coefficient bits $`L_P`$; empty families and actual component/helper ranks remain tested |
| [Power-of-two readout from an acquired relation](two-primary-relation-readout.md) | At most $`n+2`$ admitted calls in expectation, with polynomial processing in full explicit size and one saved generator | A public relation with nonzero seed projection and fresh complete private-root fibers; polynomially many helpers are allowed, with no separate helper-dependent exponent |
| [Square images with a supported exponent](adaptive-supported-exponent-source.md) | $`\mathrm{poly}(n,s)`$ expected work, then $`\mathrm{poly}(n,s,\vert b\vert )`$ for a common shift | Acquires $`E=1`$ and preserves all private fibers; canonical shifts $`0\le b\le s+1`$ have no whole no-real completion for $`s\ge11`$ |
| [Two supported directions and all bounded triples](two-supported-exponent-source.md) | $`\mathrm{poly}(n,s,E_{\ast})`$ expected source and complete family search; at most $`(2E_{\ast}+1)^3`$ triples | Simultaneous CRT keeps polynomial heights; the source exclusions and complete even-source reducibility selector below determine the remaining admission event |
| [Closed nonnegative completion interval](no-real-completion-interval.md) | Polynomial deterministic endpoints/count and expected exact uniform sampling in the expanded input | Every source component is eligible when the interval is nonempty; the actual clustered source has no such completion in its natural common-shift range for $`s\ge12`$ |
| [All critical parameters and their components](critical-component-completion.md) | At most $`(4s+2)(2E_{\ast}+1)^3`$ parameter-label pairs; polynomial expanded work per pair | The generic algorithm is exact, but the actual two-supported source has no integer critical parameters for $`s\ge6`$ |
| [Clustered-source nonnegative exclusion](two-supported-nonnegative-obstruction.md) | Zero nonnegative-family candidates for $`s\ge12`$ and $`0\le b\le s+1`$, for all integer exceptional increments | Ordinary sum-of-squares interpolation forces both increments to vanish; reciprocal identities exclude the diagonal. The finite reciprocal identities and bracket inequalities are Lean-checked |
| [Component degrees and complete even-source reducibility selector](two-supported-component-degree.md) | For even $`s\ge6`$, at most one rational parameter per signed triple; complete polynomial expanded acquisition and tests | Every component has degree at least $`s`$, all completions are squarefree, and the two zero-slope patterns are irreducible for every parameter. This exhausts reducible completions; their useful admission rate remains unproved |
| [Exact quartic norm admission](quartic-norm-admission.md) | A degree-at-most-four polynomial-square test, then one polynomial gcd and exact division, all polynomial in expanded data | Equivalent to candidate reducibility; actual congruence, component signature and useful source rate remain tested or unproved |
| [Free CRT offsets and public residue prefilter](free-offset-reducibility-selector.md) | Polynomial expanded acquisition of every candidate offset in nonzero-equation branches | Integer roots exhaust potentially admissible offsets within each such branch of the unbounded positive progression; identity branches remain explicit. The public residue vector is invariant under the offset |
| [Sparse exponent irreducibility](sparse-exponent-irreducibility.md) | Even $`s\ge7h+4d+11`$ forces every such completion to be irreducible; $`d=\max(0,-b,b-s-1)`$ | No exception-size or offset bound is needed. A reducible pattern requires $`7h+4d\ge s-10`$; this is a restriction on this quadratic family |
| [Integral block compiler and rectangle source](dense-block-exponent-source.md) | Polynomial expanded compilation from $`P_S-P_T=\pm X`$; four-atom rectangle has polynomial expected source work and coefficient bits $`O(n)`$ | Exact joint law has three independent directions under one product constraint. The general certificate in the next row removes this constraint; ordinary conic tensoring retains only $`\ell+1`$ directions on $`2^\ell`$ atoms |
| [Growing block with independent square roots](growing-block-square-source.md) | Polynomial expected complete source work in $`n,k`$; $`2k`$ coefficient integers have $`O(k^8(n+\log k))`$ bits | A general integral block certificate preserves all $`2k`$ independent private-root fibers. Gcd gates, rejected batches, CRT and certificate acquisition are charged. Field admission remains a separate event |
| [Complete dense-block reducibility selector](growing-block-critical-path.md) | At $`k\ge4`$, at most one rational candidate per exponent pair; all $`(2E+1)^2`$ pairs and the nonnegative intervals cost $`\mathrm{poly}(n,k,E)`$ expected work | Includes repeated factors; the two zero-slope diagonal families are irreducible. A useful full-trial rate $`\rho_N`$ gives $`\mathrm{poly}(n,k,E)/\rho_N`$ total expected work with the one-helper readout; no positive uniform rate is asserted |
| [Adjacent central block labels](central-block-label-exclusion.md) | No completion parameter passes the field-rank test for $`(e_A,e_B)=(k+1,k)`$ or its exchange | Exact norms force irreducibility, and paired real evaluations exclude nonnegativity. Proper-gcd exits and a smaller actual generated-unit rank remain possible; other block patterns are not excluded |
| [Complementary norm and direct square-product readout](complementary-block-admission.md) | Polynomial test and conditional factor probability $`1/2`$ when the integer coefficient product is square; full expected cost at most $`2\mu/\pi`$ under the stated event-rate premise | For odd $`r`$ and $`k>r+1`$, any reducible complementary completion forces that square event. The actual separated source has stronger irreducibility restrictions; no useful lower bound on $`\pi`$ is proved |
| [Quantitative separated-block nonnegative bound](complementary-block-nonnegative-bound.md) | For odd $`3\le r\le2k-2`$, nonnegativity requires $`L\le(5D)^k`$, while the actual source forces $`L>(5D)^k`$ | Every positive CRT shift is excluded for these labels. This concerns the separated geometry and the field-signature route, not all generated-rank tests or direct square products |
| [Separated interior complementary irreducibility](complementary-block-admission.md#5-exact-degree-excludes-the-full-actual-complementary-range) | For $`k\ge3`$ and every odd $`1\le r\le2k-3`$, every integer completion is irreducible | Exact remainder degree and its leading-coefficient bound exclude the affine norm candidate. Together with the sign exclusions, the field-rank event is empty on this range; the direct square-product event remains distinct |
| [Complete square-product shift selector](block-square-product-selector.md) | General long-progression search has at most $`k`$ candidates and polynomial bit cost; for the actual source, one canonical-shift square test exhausts all positive shifts | Laurent square-root approximation leaves a nonzero residual of degree at most $`k-1`$. The actual CRT period exceeds both its root bound and the small-range threshold. This supplies no useful probability that the canonical product is square |
| [Log-star shared-work budget](log-star-shared-bootstrap.md) | Conditional bound $`2n^{C(h_0+1)}=n^{O(\log^{\ast} n)}`$ | Actual active parameter must shrink to at most its ceiling logarithm; all conditional paid work and child counts are bounded by one fixed $`n^C`$. This arithmetic recursion is not yet acquired |
| [Interleaved conic block source](interleaved-conic-block-source.md) | Polynomial expected work in $`n,k`$; coefficient bits $`O(k^6(n+\log k))`$ | Paired gaps one preserve every one of the $`2k`$ independent private roots. The slope-divisibility Bezout and CRT core is Lean-checked; the full sampling and source-cost proofs are ordinary |
| [Gcd-repaired interleaved source](interleaved-gcd-repair-source.md) | At most $`\lfloor\log_2\Delta\rfloor`$ deterministic repairs, with $`\log\Delta=O(k^4(n+\log k))`$; polynomial expected complete source work | Each repair adds disjoint prime support. Only $`k(k-1)`$ cross-image gates remain. The full slope lcm is not imposed; no useful completion probability is asserted |
| [Integral-height exclusion and complementary endpoints](interleaved-integral-height-exclusion.md) | For $`k\ge3`$, the natural complementary menu has no candidate satisfying the one-helper field-signature criterion | Every integer completion is irreducible and nonnegativity is excluded for every positive repaired or prime-filtered multiplier. Additional helpers, actual generated ranks and other exponent patterns remain separate |
| [Repaired-source square-product selector](repaired-block-square-selector.md) | For $`k\ge4`$, one canonical integer-square test exhausts every positive CRT shift; conditional factor probability $`1/2`$ on a square output | Applies to every positive repaired multiplier. With polynomial mean trial cost $`\mu`$ and useful event probability $`\pi`$, expected work is at most $`2\mu/\pi`$; no uniform lower bound on $`\pi`$ is proved |
| [Exact helper-rank exception catalogue](helper-rank-exception-catalogue.md) | $`\mathcal L^{O(m^2+1)}`$ deterministic work, then exact uniform sampling on the retained signature family | Fixed $`m`$ is polynomial; the retained set can be empty; the one-helper supported source already has automatic rank one |
| [Prime-filtered repair and exact support certificate](interleaved-prime-support-budget.md) | Polynomial expected work in $`n,k,P,B,\log(H+1)`$; $`\mathbb E\log_2C\le S_B+L^2/B+L^2/(H+1)`$ | Actual prime-power slope multiplicities give the deterministic finite rational table. The estimate includes every adaptive repair; neither the slope product nor its prime support is factored |
| [Height-conditioned repair](interleaved-prime-support-budget.md#5-paid-height-and-an-optional-span-certificate) | At most two public repair runs in expectation; output coefficient bits $`O(k^2(n+\log Q+\log(H+1)+U+\log k))`$ | The acquired clipped bound $`U`$ guarantees $`\log_2C\le\lceil2U\rceil`$. A small-span certificate has an explicit probability bound; useful certificate frequency and completion admission remain unproved |
| [Complete fixed-sieve multiplier family](interleaved-wheel-multiplier.md) | Density at least $`5/8`$ among $`8L+1`$ actual candidates; at most $`8/5`$ expected full tests, or deterministic full-list acquisition; multiplier bits $`O(n+L/\log(L+1))`$ | Numerical prime sieve and every edge test are charged. The terminal law is exactly uniform on the acquired successful family; no slope-product factorization or model-admission rate is used |
| [Source-averaged sieve height](interleaved-wheel-average-height.md) | Complete polynomial expected source work in $`n,k`$; coefficient bits $`O(k^2n+k^6\log(n+k))`$ | The actual conic point-mass law gives a public height gate of acceptance at least $`1/2`$. Deterministic preprocessing pays the finite-size error. Private fibers survive; field admission is separate |
| [Two unit shifts separated by N](translated-completion-helper.md) | One degree $`4s+2`$ eliminant acquires every integer shift pair separated by exactly $`N`$ with full-polynomial norms one, in polynomial expanded work | Unit inverses and normalized images are Lean-checked. The natural complementary family cannot pass the two-helper field criterion; other labels and smaller generated rank remain separate |
| [Integer range and quotient-discriminant lift](paired-helper-residue-condition.md) | Polynomial expanded work; two discriminants acquire every necessary completion class modulo $`N^2`$ | Interior candidates satisfy $`j>\ell/2`$ and $`j(j+N)\mid t-\sum C_i`$. The condition is $`N^2\mid\mathrm{Disc}((F_t-1)/Y)`$; no uniform lift distribution or useful probability is inferred |
| [Real-root count and complete helper stacks](paired-helper-signature-profile.md) | Natural complementary fields require $`h\ge k`$, or $`h\ge k+1`$ at adjacent labels; stack search remains polynomial in expanded data and stack length | With polynomial full data and complete-proposal work, a uniform useful rate at least $`n^{-a(n)}`$ now gives expected work $`n^{a(n)+O(1)}`$. No eligible stack or slowly growing admission exponent is yet acquired |

For the completed polynomial the sufficient component condition is
$`d_j+r_j\le2s+2h_j`$, with helper rank measured in that component.
With $`m`$ independent helpers and full degree $`2s+m+1`$, this is
$`r_j\le m-1`$. The modular-root condition and monicity are acquired;
the signature selector now imposes the whole real-root condition
over all congruent lifts. Nonemptiness and actual component/helper
rank remain separate. The earlier one-helper order cap $`8D^3B`$
remains valid, but the power-of-two readout no longer needs any
helper-index order bound.

The supported source's canonical whole-signature family is
[proved empty](supported-source-central-obstruction.md) in the stated
range; a positive admission probability is therefore not a premise
available for that policy. Its component criterion can still hold
outside the whole no-real target. For the general helper catalogue,
the alternative cost is $`(\rho')^{-1}(nE_{\ast})^{O(m^2+1)}`$, with
$`\rho'`$ the rate of a proper factor or a nonempty retained family.
The cheaper rank-testing route remains available when it has a proved
admission rate.

For the selected two-supported source, all critical parameters are
[excluded](two-supported-component-degree.md) for $`s\ge6`$; the
nonnegative interval is also empty in the natural range for $`s\ge12`$.
The acquired event is a proper-factor exit or an eligible component
at the affine selector's sole candidate. Choosing even $`s`$ removes
its exceptional pencils by the irreducibility theorem. Outside the
natural shift range, the exact nonnegative
selector remains a separate paid event. With polynomial $`s,E_{\ast}`$,
a history-conditional rate $`n^{-g(n)}`$ for an actual acquired union
would give $`n^{g(n)+O(1)}`$ expected whole work. The new target is
$`g(n)=O(\log^{\ast} n)`$; neither that rate nor a preceding
$`g(n)=O(\log n)`$ rate is established by these local results.
The later sparse-pattern theorem removes all reducible candidates
whenever $`s\ge25+4d`$ for this two-supported source. In particular
the whole natural window is empty at even $`s\ge26`$, including every
free offset. A positive-rate target must use a remaining shift range
or a changed pattern. The block prototype has its own correlated
root law and cannot silently use the earlier independent-root readout.
No complete-algorithm row is changed.

The integer-node extension also excludes nonnegative completions at
$`d>0`$ when $`s\ge16+4d`$. Combined with the earlier $`d=0`$
result, the actual two-supported source has no component satisfying
the current rank condition throughout even $`s\ge25+4d`$.
Early factor exits and other generated-rank readouts are separate.

More explicitly, assume compact acquisition and all seed/lift/helper
generation have uniform history-conditional expected work polynomial
in $`n`$ per complete proposal, with polynomial component counts and
input-bit bounds. This allows a polynomial small-prime cutoff and
polynomial-bit periods of large numerical size. For an exponent cap
$`E_{\ast}\ge1`$ and uniform conditional admission rate $`\rho>0`$, expansion,
the signature selector and readout give

$$
 \rho^{-1}(nE_{\ast})^{O(1)}
   =n^{\,\log_n(1/\rho)+O(1+\log_n E_{\ast})}.
$$

All proposals, failed periods, selected exponents, empty signature
families and repeated models are charged. The power-of-two readout
makes this bound uniform in polynomially many explicit helpers.
Thus polynomial $`E_{\ast}`$ and $`\rho\ge n^{-g(n)}`$ give
$`n^{g(n)+O(1)}`$. The source must still establish that useful
rate. Additional helpers tighten the period constraints even as
they relax the rank/signature condition; their acquisition cost
has not been removed.

The new short-exponent bound is explicit. For index
$`I=[\mathbb Z^s:\Lambda]`$ and acquired diagonal intersection
$`\Lambda\cap\mathbb Z\mathbf1=\tau\mathbb Z\mathbf1`$,
a noncommon signed tuple has acquired bound
$`E\le\tau/2+2^{(s-2)/4}(I/\tau)^{1/(s-1)}`$ for $`s\ge2`$.
When the full diagonal survives, the $`\tau/2`$ term disappears.
The dimension dependence is charged. The actual family
$`(C_1,C_2,C_3)=(2^a+1,2^a+2,2^{a+1}+2)`$, for $`a\ge2`$, has least period
$`2^{a-1}`$ but an explicit integral tuple with $`E=1`$.
This establishes that small numerical period is unnecessary for
short interpolation; it does not provide the source admission rate.

With shared private roots, the relevant acquired quantity is instead
$`\eta=\mathrm{rank}_{\mathbb F_2}(BQ\bmod2)`$, where $`B`$ records
the original seed exponents and $`Q`$ is an integer basis of the residual
kernel. The [shared-root construction](shared-root-quotient-readout.md)
gives at least $`\eta-(r_{\ast}+J+1)`$ independent factor tests. All quotients
of already acquired vertex representations compress to a forest;
extra quotient names alone do not increase this rank. The complete
bound above is unchanged by this readout improvement.

The starting [class-square construction](class-square-relation-acquisition.md)
has complete expected cost
$`T_{\mathrm{base}}+\mathrm{poly}(n)(h/\rho+h^2)`$.
A raw factored-ideal source gives every class mass at least
$`1/(\sqrt{\Delta}\,\mathrm{poly}(n))`$, with ratio at most two.
The loss $`g=\vert C/C^2\vert`$ in pairing prime words cancels against
$`g=\vert C[2]\vert`$ preimages of each square class. With the publicly tested
split bins, $`h\le\exp((1/2+o(1))t_N)`$ and
$`\rho\ge\exp(-(1/2+o(1))t_N)`$, where
$`t_N=\sqrt{\log N\log\log N}`$. Each fresh dependency block gives
a factor with probability at least $`1/3`$. All multiplier retries,
raw failures, class operations, smoothness tests and final batches are
charged. The resulting coefficient is $`1`$, improving our previous
$`2/\sqrt3`$ composition and matching the established Lenstra–Pomerance
comparison. The ordinary algorithmic proof and the finite Lean core
have distinct scopes.

The next [integer contraction](polynomial-critical-step.md#14-class-squares-and-the-next-integer-contraction)
counts canonical ideal pairs $`(q,b)`$ in the annulus, restricted by
smoothness of their reduced square. Factoring $`q`$ is not required. A cheaper acquisition must retain the whole squaring fiber.
Changing only the base parameter minimizes the current cost at
$`\max\{\beta+1/(4\beta),2\beta\}=1`$; a bootstrap must change the
acquisition rather than only that parameter. The older
[window-refinement ledger](polynomial-critical-step.md#12-what-a-repeatable-window-refinement-would-have-to-achieve)
remains an alternative: it prices fixed-factor reductions of
$`\log H`$ and their accumulated sampling distortion.

There is now an [acquired thinner-window proposal](thin-window-factored-drawers.md):
$`\mathrm{poly}(n)(1+\sqrt N/H^{3/4})`$ expected work for
$`H\ge C\sqrt N\log N`$. Its reference contains unit roots and excludes
positive integer-square residues. A factor-or-reference coupling handles
nonunit denominators; roots conditioned on avoiding factor exits need
not have the full reference law. This improves the proposal cost
$`N^{2/3}/H`$ from direct rejection, but optimizing the resulting complete
factoring expression still gives coefficient $`2/\sqrt3`$.
Directly collecting smooth raw proposals gives the stronger composition
$`T_{\mathcal F}+\mathrm{poly}(n)(h\mathcal W/G+h^2)`$, where $`G`$ counts
positive unit nonsquare smooth residues and $`\mathcal W`$ is the paid
proposal capacity. The reference population cancels, so this complete
factoring calculation applies to all growing $`H\lt N/2`$; the displayed
population threshold belongs only to the standalone window sampler.

The complete tensor comparison is now the reviewed external bound
$`2^{O(n/\sqrt{\log n})}`$, including a uniform finite-alphabet machine,
written tables and all padding. The
[source review](integer-factoring-half-rate-review.md) records its
external Lean verification and the stronger schedule. This improves
the earlier tensor bound in the table; it is not a claim of the best
general factoring bound or of polynomial expected work.

The recent polynomial partial-join counts and samplers do not improve
that complete bound. Their full-match probability is exactly $`4/(KD)`$,
exponentially small in $`n`$. The
[total-cost audit](polynomial-critical-step.md#10-the-present-total-cost-gap)
also covers direct gcd tests on the sampled inputs for balanced
semiprimes. The $`1/4`$ acceptance bound in the table concerns sampling
a partial distribution, not finding a factor.

A separate binary selector route now has one continuing chain per public
root, at most $`O(n)`$ states per chain and $`O(n)`$ roots. If a public
selector has proved conditional mean bit cost $`T(n)`$ on every reached
separating rectangle, whole-chain caps give expected factoring work
$`O(n^2(T(n)+P(n)))`$, where $`P(n)`$ is the polynomial per-state overhead.
The actual scalar is a truncated binomial sum with a fully initialized
fixed-size matrix recurrence. Its classical acquisition costs
$`\widetilde O(\sqrt\ell)`$ ring operations at numerical length $`\ell`$;
a polynomial mean in $`n`$ remains to be proved. The normalized selector
and one-child reduction make the arithmetic target explicit.

On the distinct odd-semiprime promise, the earlier counting route has a
precise conditional bound: a uniform
evaluator of proper-factor **prefix parity**, costing $`T(n)`$ bit
operations per query, would recover a factor in at most
$`Q_N\cdot T(n)+\mathrm{poly}(n)`$ bit operations, with
$`Q_N\le\lfloor n/2\rfloor+1`$. The reduction is proved and has bounded
replays. The required general evaluator has not been acquired.

The expected-time target is weaker than a uniform per-query or per-seed
bound. For each fixed $`N`$, polynomial expected **total joint work** along
the actually visited prefixes suffices, with shared acquisition, failures
and verification included. Rare expensive seeds are allowed. Under fixed
query reset laws the query contribution is
$`\sum_{x\in\mathcal P_N}\mu_x/s_x`$, where $`\mathcal P_N`$ is the visited
query set; adaptive shared-state procedures require the
corresponding conditional or direct total-work bound.

For the affine-list hull routine, that joint quantity includes
$`(T+1)\Phi`$, with $`\Phi=\sum_i2^{R-r_i}`$, $`T\le\Phi`$ and
$`2^\Delta\le\Phi`$. Separate means of term count and rank spread
do not control it. The [successful-profile cap criterion](aligned-prefix-kernel.md)
allows a first moment only on successful ideal paths, provided an actual
whole-attempt work cap preserves the bounded successful paths. A fixed
comparator requiring profile at least $`2^k`$ under every affine
representation cannot average below that bound by reseeding; if reached
with probability $`p_k`$, it contributes at least $`p_k2^k`$. Its compact
$`O(k)`$ prefix tensor is a different, potentially cheaper representation.

The new carry-orbit family makes one part of that target concrete.
[Cached endpoint lifts](cached-orbit-prefix-readout.md) give
$`O(R_Nh^3+P_Nh^2)`$ arithmetic for $`R_N`$ acquired descriptors and $`P_N`$
paid pairs at a fixed modulus width $`h`$. Writing $`A_N`$ for every remaining
paid operation gives the expectation bound
$`\mathbb E[A_N]+O(h^3\mathbb E[R_N]+h^2\mathbb E[P_N])`$ without
independence. Field/coordinate acquisition, cache access, repeated
elimination, provenance and unsuccessful attempts remain in $`A_N`$.
If these three means have degrees $`a,r,p`$, the resulting degree is
$`\max(a,r+3,p+2)`$ for $`h\le n`$. These are whole-path counts; a further
query-count multiplier would count the queries twice. No useful fixed $`N`$
catalogue-selection law is established by the pairwise result.

The [actual prefix quotient](diagonal-prefix-quotient.md) now bounds total
local defect injections by $`O(n)`$. A conditional whole-attempt law
$`\mathbb E[C_j\mid\mathcal H_j]\le B(n)\mathbb E[G_j\mid\mathcal H_j]`$
would therefore give $`O(nB(n))`$ expected acquisition work. After the
first positive upper branch, at most two local coefficient directions
remain unresolved before a query answer. Acquiring a useful relation,
with all failures paid, is the substantive remaining premise.

The same distinction applies to the other routes: constructing a useful
arithmetic representation or source is separate from applying it.
Polynomial closure, exact small contractions and checked readout identities
do not by themselves establish polynomial acquisition. For the implemented
restricted shared residual normalizer, that acquisition bound is now proved
in the supplied family size and word widths. Evaluating its retained inverse
queries remains a separate target. This briefing makes no novelty claim.

## Reading the exponent in bits

Let $`n`$ be the bit length, so $`\log N=n\log2+O(1)`$. For a displayed
leading expression $`\exp(c\sqrt{\log N\log\log N})`$, its base-two
exponent is asymptotically

$$
 c\sqrt{n\log_2(n\log2)}.
$$

At $`n=6000`$, direct substitution into that leading expression gives:

| Coefficient $`c`$ | Base-two exponent | Effective degree as a power of $`6000`$ |
|---|---|---|
| Earlier $`\sqrt6`$ | $`657.87`$ | $`52.42`$ |
| Separated-bin $`\sqrt{3/2}`$ | $`328.93`$ | $`26.21`$ |
| Sparse kernel $`2/\sqrt3`$ | $`310.12`$ | $`24.71`$ |
| Class squares $`1`$ | $`\sqrt{6000\log_2(6000\log2)}`$ | $`\sqrt{6000\log_2(6000\log2)}/\log_2 6000`$ |

These are arithmetic evaluations of the leading expressions, not
factoring experiments or runtime predictions. The $`o(1)`$ term,
polynomial overhead and finite constants are not evaluated here;
an upper bound also does not assert a matching actual running time.

In particular, $`\sqrt{6000/\log6000}\approx26.26`$ means
$`\exp(\sqrt{n\log n})=n^{\sqrt{n/\log n}}\approx6000^{26.26}`$,
not $`2^{26.26}`$. Dividing exponents does not give a ratio of runtimes:
$`2^a/2^b=2^{a-b}`$. Polynomial complexity requires a degree bounded
independently of $`n`$.

## Current complexity table

Here $`Q_N`$ is the query count, and $`T(n)`$ is the full bit cost per query,
including acquisition. Thus $`Q_N\cdot T(n)`$ means query count multiplied
by the cost of each query.

Here $`n=\mathrm{bitlength}N`$, $`V`$ is the number of Boolean
variables in the acquired presentation, and $`h\le n`$ is the number of
observed factor bits queried, unless a row explicitly defines $`h`$
as its modulus width or prime-base size. Write
$`C_D(V)=\sum_{j=0}^{\min(D,V)}\binom Vj`$, and let $`I`$ count supplied
polynomial rows. For tensor computations, $`R`$ counts retained separator
states, while $`r_t`$ is the joined syndrome row rank at step $`t`$.
Write $`S=\sum_t2^{r_t}`$ for a supplied exact syndrome schedule's
table-entry work scale. Neither $`R`$ nor $`r_t`$ is the input bit length.
If all integer intermediates have at most $`B`$ bits, addition costs
$`O(B)`$ and multiplication costs $`M(B)`$; schoolbook $`M(B)=O(B^2)`$ is
sufficient for the stated polynomial implications. The soft bounds hide
index/logarithmic factors, not acquisition or an exponential table.
The comparator word-cost rows use $`k\ge1`$; replace $`k`$ by $`k+1`$ to
include the scalar width-zero case uniformly.
For the prefix-pool row, $`d`$ is the seed-word width, $`K`$ the numerical
budget, $`c`$ the supplied cost/mask piece bound per level, $`L`$ the
coefficient/endpoint bit bound, and
$`B_p=d+\lceil\log_2(K+1)\rceil+1`$.
In the shared inverse-normalizer row, $`R_0`$ is the supplied descriptor
count, $`m`$ the maximum modulus width, $`q`$ the output count, and $`C`$ the
maximum initial interval count in either mask. Its incidence potential is
$`P_0=\sum_Q m_Q\vert \alpha_Q\vert \le R_0qm`$, where $`\vert \alpha_Q\vert`$ counts set
output bits. These symbols are local to that row.

| Component | Bound | Premise and current scope |
|---|---|---|
| [Known unit with image one](kernel-unit-rank-readout.md) | At most $`\sum_{t=1}^Tt^2+2`$ model calls in expectation, $`T=8D^3B`$; polynomial processing in explicit data | $`s\ge1`$ genuine seed rows, a non-torsion global unit $`V\mapsto1`$, generated free rank at most $`s`$, degree cap $`D`$ and house cap $`2^B`$. Primitive seed coefficients retain the fresh root direction. The saturated line and Dimitrov bound are ordinary; finite pooling retains its earlier Lean scope. Model acquisition is separately charged. |
| [Compatible exponent source](adaptive-exponent-compatibility.md) | Polynomial expected work in $`s,M,L`$ for an exact uniform draw; at most two draws to obtain a noncommon tuple when one exists in the selected family; polynomial common-shift processing | The public period $`M`$ is charged numerically. Digit components acquire the entire restricted-family count without listing $`M^s`$ tuples. Pair tests are exact, but integral completion, modular evaluation and component admission remain. Seven finite digit-array claims are Lean-checked. |
| [Bounded quadratic unit catalogue](bounded-quadratic-unit-catalogue.md) | Deterministic $`\mathrm{poly}(g,H,L)`$ work and output size; shared norm table costs $`O(g^3(H+g)^2)`$ | Integer anchor of degree $`g\ge2`$ with distinct real roots, coefficient magnitude at most $`2^H`$, and atom coefficient box $`2^L`$. Monicity is unnecessary by Section 7. Rational margins and two-dimensional integer hulls acquire all unit resultants. Fixed-anchor fresh-target admission remains sparse. |
| [Growing Gram anchor and product source](tridiagonal-gram-anchor.md) | Polynomial expected bit work in $`g+s,n`$; degree $`g`$ anchor coefficients have $`O(gn)`$ bits; all $`4^s`$ target root choices survive the exact public product constraint | Independent unit pivots initialize a literal continuant with square constant term modulo $`N`$. Its lifted anchor is totally real. Eight finite recurrence, Bezout and fiber declarations are Lean-checked; the source law, spectrum and costs are ordinary. Compatible atom resultants and a useful later real-root profile remain to be acquired. |
| [Factor-or-field extraction](factor-or-field-extraction.md) | Deterministic polynomial work in the explicit polynomial data, followed by the supplied-unit relation readout | Monic $`F`$ has a public modular root and unit resultants with $`s`$ atoms. Rational factorization and gcds return a factor or a root-bearing component. If every component has $`d_j+r_j\le2s`$, its unit rank is at most $`s-1`$. No irreducibility source gate is required. General torsion pooling is used unless the selected components are verified odd-degree. Ordinary proof. |
| [Signed quadratic pair and completion](signed-quadratic-unit-interface.md) | Polynomial expected conic-source acquisition, with acceptance at least $`9/25`$ after fixed small-prime gates; polynomial pair interpolation and degree-five modular-root completion | The two unit square images differ by two and retain sixteen independent conditional root choices. An irreducible completion supplies only two units in minimum rank two; a useful rank condition and global admission are not acquired. Component extraction handles reducibility. The later known-unit readout applies only when its additional verified hypotheses are supplied. Ordinary proof. |
| [Torsion-image pooling](torsion-image-pooling.md) | At most $`M_D+2`$ model-acquisition calls in expectation, $`M_D=\sum_{t=1}^{2D^2}t^2=O(D^6)`$; at most three in odd degree with scalar-preserving specialization and preseeded root $`1`$ | Each model has more supplied global units than their generated free rank, an actual multiplicative specialization, and fresh independent conditional four-root fibers. Complete expected work is at most $`(M_D+2)(A+P)`$ for uniform conditional acquisition cost $`A`$ and polynomial supplied-data processing cost $`P`$. No new admission source or complete factoring bound is claimed. |
| [Odd-power quadratic norm search](odd-power-quadratic-norm-search.md) | Polynomial bit work in $`k,\log\ell,H`$ for scale $`Q=\ell^k`$, with $`O(k(H+k\log(Q+2)))`$ prefilter directions; polynomial distinct-target neighbor search | Requires odd prime $`\ell`$, odd $`k\ge1`$ and $`Q+2\lt N`$ for target recovery. Lists all non-common-coordinate neighbors or returns a factor; common-coordinate rays remain exact progressions under unit endpoint guards. Acquires the actual order generator and retains both interpolation divisibilities. Seven finite arithmetic claims are Lean-checked. Global family construction and admission are separate; the complete factoring bound is unchanged. |
| [Complete quadratic neighbor acquisition](quadratic-unit-neighbor-search.md) | Polynomial target-image search with at most 12 candidates for base gap $`\lvert c\rvert\ge4`$, or 16 for $`\lvert c\rvert=3`$, in endpoint windows of at most $`N`$ integers; canonical raw-base acceptance at least $`1/24`$ | Requires $`3\le\lvert c\rvert\lt N`$ and unit base endpoints, acquired by the stated raw-square sampler. Four divisor families reduce to one modular candidate each, without factoring the gap. Ten finite algebraic identities are Lean-checked; the complete order-unit classification, source law and bit cost are ordinary. |
| [Two-star global selector](two-star-global-selection.md) | At most $`16^{62}+(4s+2)16^{20}`$ fully verified assignments; deterministic polynomial work in the supplied description | Uses one shared endpoint interval with at most $`N`$ integers and distinct target images. At most 20 special indices and opposite degree 21 reduce large selections to one star; real-root cells determine orientations. The finite $`2D`$ selection bound is Lean-checked. Full arithmetic selection is ordinary. Independent-base field admission is at most $`(20(s-1)+1)/\lvert\mathrm{QR}_N\rvert`$ for $`s>43`$, so this does not improve the complete factoring bound. |
| [Adaptive field admission for independent images](short-unit-relation-admission.md) | For one independently drawn tuple and integer logarithmic-height cap $`H\ge1`$, admission is at most $`\min(1,((2M+1)^{r+1}-1)/\lvert G\rvert)`$, where $`M=(2+32(2r+1)r(r+1)H)^r`$. Polynomial expanded height and inverse-polynomial admission require $`r=\Omega(\sqrt{n/\log n})`$. | Uniform over fields chosen after independent uniform square images are seen. Selection from a raw pool of $`T`$ seeds multiplies the numerator by at most $`T^{r+1}`$, or $`T^{r+2}`$ with a distinct normalizing seed; polynomial $`T`$ preserves the asymptotic rank conclusion. Finite monomial fibers and union count are Lean-checked; height, number-field and probability arguments are ordinary. No general factoring lower bound. |
| [Growing-degree quadratic interpolation](growing-degree-unit-interpolation.md) | Polynomial completion and verification for supplied pairwise-coprime quadratic parameters; polynomial exact relation readout in the full expanded data. Complete expected work would be at most $`2\mu_N/a_N`$. | Remainder identities force $`s`$ positive units in rank $`s-1`$ and their prescribed images. A primitive relation has conditional factor probability $`1/2`$. The canonical-window selector above acquires parameter selection in polynomial work, but its independent-base source has sparse admission. A useful joint source remains to be constructed. Ordinary proof; no new complete bound. |
| [Retuned complete descent and exact closure](closed-descent-ledger-constant.md) | $`L_N[1/3,C_{\ast}]`$, $`C_{\ast}=32880/(1-2^{-1/3})\lt 159380`$, expected total bit work for every fixed input | All changed analytic and operand ranges are reverified with $`q_{\ast}=8192`$, $`\kappa=16384`$ and larger proof moment order. The original certificate/readout and all recursive calls are charged. The same fixed program permits the endpoint comparison; the one-third exponent is unchanged. |
| [Private-shape retuning](minimal-shape-parameter-retuning.md) | $`L_N[1/3,C_{12004}]`$, $`C_{12004}=24120/(1-2^{-1/3})\lt 116918`$, expected total bit work for every fixed input | Actual $`\kappa=12004`$ and raw-value cap $`N^{1/3922}`$; all affected source ranges and complete costs are rechecked. The finite least-integer ledger comparison is Lean-checked; arithmetic acquisition and the asymptotic endpoint remain ordinary. |
| [Top-count field pool](top-pool-second-moment.md) | $`J=2^{(\mathrm{bitlength}\,n)^2}`$ slots, with the same asymptotic dense-parent coverage | The actual unconditioned pair law gives a polynomial normalized second moment. Rejected-field losses retain their separate deterministic bound. All slots and dependent caps are charged; full cost is $`L_N[1/3,27\,000\,000\,000]`$ with the original readout. Arithmetic and complexity proofs are ordinary. |
| [Pooled residual-ideal kernel](gcd-free-ideal-refinement.md) | Deterministic polynomial bit work in the supplied fields, atoms, row exponents and written terminal support | Integral saturation and coprime ideal refinement acquire the exact outside-support kernel without integer factorization. The acquired rank defect is monotone under genuine fresh rows; no positive expected drift is claimed. Eight finite kernel identities are Lean-checked; ideal acquisition and costs are ordinary. |
| [Shared private roots and quotient compression](shared-root-quotient-readout.md) | Polynomial work in the acquired atom data and integer exponent matrices; $`r`$ independent visible parities give failure at most $`2^{-r}`$ | All quotients of acquired vertex representations compress exactly to a forest. For a fixed eligible set of density $`\rho`$, the selected forest has mean $`s-[1-(1-\rho)^s]/\rho`$; a fixed-order scan still uses $`\mathbb EF/\rho`$ expected membership tests. Eight incidence and product statements are Lean-checked. Probability, rank and costs are ordinary; no new complete bound. |
| [Conditioning on a composite residual ideal](composite-ideal-conditioned-atoms.md) | Polynomial exact geometric counting and expected uniform sampling in the supplied two-dimensional polygon and ideal descriptions | A divisor ideal of a primitive linear atom gives the acquired congruence $`a\equiv rb\pmod q`$ without factoring $`q`$. Primitive, rough and smooth conditions remain. The determinant and higher-degree reference budgets explain why this conditioning alone retains the present cost scale. Ordinary proof. |
| [Public prescribed-prime-value field](prescribed-norm-seed-family.md) | Polynomial construction in $`n,d`$, with expected polynomial seed acquisition; all $`d`$ values $`f(a_i)=3`$ are prescribed | CRT and Eisenstein acquire one field and $`d-1`$ norm-one quotient units without factoring the shared denominator. Their exact multiplicative independence gives no visible relation. More generally this common-ideal linear family is totally real for $`d\ge5`$, and its cubic complex-signature option has probability at most $`36\binom{s}{3}/\lvert G\rvert`$ from $`s`$ independent seeds. This changes the acquisition but does not lower the complete bound. |
| [Mixed-signature quadratic atoms](mixed-signature-quadratic-seed-family.md) | Polynomial expected acquisition in $`n,m`$; signature $`(1,m)`$ and $`m+1`$ seeded atoms. An $`O(m)`$-step, two-coordinate contraction evaluates the next quadratic norm in polynomial bit work. | Exact positive norms and ideals $`J,J^2`$ are proved. A compatible extra row would exceed the rank ceiling. Seven finite norm/trace identities are Lean-checked; finding the coefficient pair and full field/ideal proofs remain ordinary. |
| [Degree-seven unit-image coverage](mixed-unit-image-coverage.md) | For every admitted semiprime, coverage probability exceeds $`2/5`$; on that event every square has a shared-power atom with three exponents below $`N`$. | Applies to the uniform-square source. Existence and compressed size are proved; coverage detection and modular coordinate acquisition are not. Expanded field heights need not be polynomial. No complete-bound improvement. |
| [Seven algebraic square tests](mixed-unit-square-readout.md) | Polynomial expected work per complete attempt, including seed acquisition. The derivative gate rejects the whole modulus with probability at most $`1/6`$; a usable square gives factor probability $`1/2`$. | Polynomial factorization of the supplied degree-two polynomials and an integral derivative multiplier acquire the roots and their guarded evaluation. The density row below limits ordinary bounded-height reseeding. Ordinary proof; no complete-bound improvement. |
| [Public squareclass control](mixed-unit-square-classes.md) | Polynomial CRT construction with $`A`$ odd. Residues $`c_i\equiv1,2,3\pmod4`$ force all seven products to be nonsquares; $`c_i\equiv0\pmod8`$ removes the obstruction at two. | The repaired family either has a square product or an everywhere unramified extension with group $`(C_2)^3`$, forcing class-group two-rank at least three. The finite defect identities are Lean-checked; local fields, class groups and success probabilities are ordinary. No global success rate is inferred. |
| [Actual square-product density](mixed-unit-square-density.md) | At height $`H`$, probability is at most $`\min(1,C H^{7/2}\log H/N^4)`$; hence $`O(N^{-1/2}\log N)`$ for $`H=O(N)`$, for every fixed admitted semiprime | Seven fixed irreducible norm polynomials and quantitative Hilbert irreducibility give the exceptional-parameter count. Each tuple represents at most 49 square-seed tuples. Covers all compatible lifts in the box, including the local repair; does not exclude larger polynomial-bit-height constructions or other seed laws. Ordinary proof. |
| [Explicit square-producing cubic](cubic-square-construction.md) | $`c=36A^2T^4-12T`$ forces the global square; $`1\le T\le N`$ gives $`c\lt 1296N^6`$ and $`O(n)`$ coefficient bits. Compatible quartic solvability with a usable map has probability at least $`1/4`$ for every fixed admitted semiprime. | A public quartic root yields a second square root with factor probability $`1/2`$. Root acquisition is unproved beyond numerical search; the constant existence rate is not a runtime bound. Ten finite construction/readout identities are Lean-checked. Field classification, source count and bit work are ordinary; no complete-bound improvement. |
| [Complete conic root source](conic-root-source.md) | Expected $`O(n^3)`$ bit work for a root or factor; raw retry probability $`a_pa_q/(N-1)`$, where $`a_r`$ counts roots of $`-1`$ modulo $`r`$ | Actual unit/conic/fixed-offset fiber equivalences and the unit test are Lean-checked. Full private fibers survive; the public squares are not uniform in the square group. Sampling, CRT probabilities and costs are ordinary. |
| [Integral quadratic unit interpolation](integral-quadratic-unit-crt.md) | Polynomial acquisition of the actual monic degree $`2s-1`$ polynomial and norm-one atoms | The common modular root is equivalent to the explicit seed-product constraint. Its probability is $`1/\lvert G\rvert`$ for independent uniform square seeds; manufactured roots cancel the known relation's seed parity. No irreducibility, signature or complete-bound improvement is claimed. |
| [Divisor-block modular transition](divisor-block-modular-kernel.md) | Expected $`\exp(O(L^{2/9}(\log L)^{7/9}))=\exp(o(\Lambda))`$ per rational transition at the current parameters, where $`L=\log N`$ and $`\Lambda=L^{1/3}(\log L)^{2/3}`$ | Exact geometric counts, smaller-operand factorizations and a divisor-count correction give a uniform invariant law. Initialization, improved mixing and the fixed-field predicate remain; a full joint step can retain $`\exp(O(\Lambda))`$ norm-factor work. Ordinary proof; no complete-bound improvement. |
| [Shared-atom S-unit readout](s-unit-relation-readout.md) | Deterministic polynomial work in the complete atom descriptions, direct-product algebra and binary row exponents; an odd relation gives factor probability at least $`1/2`$ under the retained fresh private-root law. | Literal signed descent makes the represented rows S-units. Lenstra–Silverberg acquires the atom relation lattice; an integer-kernel projection gives the full row lattice. No factorial-size character primes or expanded row powers. Acquisition, rank and probability proofs are ordinary; finite product and root identities are Lean-checked. |
| [Exact tilted smooth-shell source](tilted-smooth-shell-source.md) | Expected $`\mathrm{poly}(k)`$ bit work for a uniform factored smooth integer in $`(X,2X]`$, where $`X,B\ge2`$, $`k=\mathrm{bitlength}(X)`$, $`k^4\le B`$ and $`B^{\mathrm{bitlength}(k)}\le X`$. | Poisson thinning over integer marks avoids enumerating primes; a finite tilt grid and unconditional saddle-point estimates give inverse-polynomial acceptance. Complete fair-bit and precision costs are charged. This is a marginal sampler; the modular-window and fixed-field conditions remain. Ordinary proof. |
| [Uniform recursive bootstrap](recursive-factorization-bootstrap.md) | $`L_N[1/3,10^{13}]`$ expected bit work for every fixed integer input; each fixed preliminary round sends coefficient $`c`$ at scale $`1/2`$ to $`c/\sqrt2`$. | Reviewed external multilevel-descent construction, with its arithmetic inputs and a recorded tail normalization repair. Complete child calls, failed epochs and outer work are charged. This is an ordinary asymptotic proof, not a locally formalized complexity theorem or a practical finite-size bound. |
| [General-input class-square factorer](quadratic-order-general-inputs.md) | $`L_N[1/2,1]`$ complete expected work, with termination on every random tape. | Proper invertible ideals in possibly nonfundamental quadratic orders preserve the source and ambiguous-form readout. The literal primitive ideal-product identity is Lean-checked; the order, counting, probability and runtime arguments are ordinary. |
| [Raw ideal classes and smooth squares](class-square-relation-acquisition.md) | $`\exp((1+o(1))\sqrt{\log N\log\log N})`$ complete expected bit work for every fixed semiprime. More explicitly, $`T_{\mathrm{base}}+\mathrm{poly}(n)(h/\rho+h^2)`$. | Exact raw ideal weights, a uniform ellipse-annulus count, publicly certified split bins and cancellation of the square-class index give the density. Conditional full squaring fibers give success at least $`1/3`$ per fresh block. Acquisition, rejected proposals and sparse elimination are charged. The ordinary proof matches the established comparison coefficient; the finite class-square cancellation is checked separately in Lean. |
| [Factored drawers for a thinner window](thin-window-factored-drawers.md) | $`\mathrm{poly}(n)(1+\sqrt N/H^{3/4})`$ expected acquisition for $`C\sqrt N\log N\le H\lt N/2`$. With separated bins, total factoring work is this factor times $`\exp((\sqrt2+o(1))\sqrt{\log H\log\log H})`$. | Factored-denominator proposals, indexed CRT roots, exact progression counts and all rejections are charged. Nonunit denominators return a factor and dominate a virtual complete reference draw. Integer-square residues are removed; the remaining reference has full four-root fibers and constant distortion. The finite two-root and dyadic-divisibility bounds are Lean-checked. The complete construction and cost are ordinary; its optimized leading factoring bound is unchanged. |
| [Sparse square-relation kernel](sparse-square-relation-kernel.md) | $`T_{\mathcal F}+\widetilde O(h(A_H+\mathrm{poly}(n))/\rho_H+h^2\mathrm{poly}(n))`$ complete expected work; the retuned classical window gives $`\exp((2/\sqrt3+o(1))\sqrt{\log N\log\log N})`$. | Save actual matrix powers and compute coordinate recurrences over $`\mathbb F_2`$. A zero-row extension forces a vector outside the image and yields a verified nonzero kernel vector. Collect $`h+1`$ independent accepted relations per trial and discard the block after failure, preserving success $`1/2`$. Matrix access, full exponent acquisition, rejected proposals and retries are charged. Algorithm and cost proof are ordinary; the finite padded-operator kernel is checked separately in Lean. |
| [Separated prime products](separated-prime-product-density.md) | $`\exp((\sqrt{3/2}+o(1))\sqrt{\log N\log\log N})`$ complete expected bit work. At window $`H`$, $`\rho_H\ge M^2/(8H2^J)`$, where $`M`$ is the product of the $`J`$ bin sizes. | Same-class pairs of words contribute at least $`M^2/4`$ pairs; actual integer-product fibers have at most $`2^J`$ elements. This stronger density proof uses a different explicit base and the same acquired sampler and dense elimination. Base construction and every rejected proposal remain charged. The finite swap/counting core is Lean-checked; the complete complexity argument is ordinary. |
| [Shared square-relation acquisition](batched-square-relation-acquisition.md) | $`T_{\mathcal F}+\widetilde O(\mathrm{poly}(n)(h/\rho_N+h^3))`$ expected total bit work; $`T_{\mathcal F}`$ constructs the base, $`h\ge1`$ is its size, and $`\rho_N`$ is a fresh uniform unit square's smoothness probability. An explicit schedule gives $`\exp((3+o(1))\sqrt{\log N\log\log N})`$. | Product/remainder sharing removes one factor $`h`$ from the naive proposal-testing cost. Every tested dependency contains a fresh accepted row, giving exact success $`1/2`$ conditional on the full past and its residue. Acquisition, accepted trial divisions, elimination and the final batch are charged. This is a classical construction with an ordinary complexity proof; the linked formalization checks its arithmetic core only. |
| [Established expected-time comparison](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf) | $`\exp((1+o(1))\sqrt{\log N\log\log N})`$ expected bit work for every fixed input. | Lenstra–Pomerance, Theorem 10.5. This is an external unconditional comparison, not a result of this repository or a locally checked Lean complexity theorem. The acquired class-square composition above now matches its leading coefficient; the complete deterministic tensor bound remains larger. |
| [Acquired small-square sampler composed with batching](batched-square-relation-acquisition.md#7-complete-composition-at-the-two-thirds-scale) | $`\exp((\sqrt6+o(1))\sqrt{\log N\log\log N})`$ expected total bit work for each fixed semiprime. More generally the draw-cost term is $`\widetilde O(h(A_H(N)+\mathrm{poly}(n))/\rho_H)`$, plus preparation and elimination. | The Vallée/Gentry sampler supplies the window $`[-H,H)`$ with $`H=4\lceil N^{1/3}\rceil^2`$. Reject zero representatives, add a fair sign, and batch raw draws before accepting positive smooth residues. A finite weighted-product bound prices $`\rho_H`$; no smoothness equidistribution assumption is used. This improves the preceding elementary full-range calculation, not the established general comparison. The sampling and complete complexity proofs are ordinary. |
| [Coarse-cap test of the current search policy](coarse-collar-noncollinearity.md) | Every completed balanced-band tree has $`\Omega(N^{1/4})`$ leaves. Uniform random root order gives expected $`\Omega(N^{1/4})`$ visited pieces for each sufficiently large fixed distinct odd semiprime. | An explicit odd-source integer rectangle survives every retained tangent/secant mask in a wide interval. The expected lower bound assumes roots are completed one at a time and only a verified target $`PQ=N`$ stops the search. It does not cover additional factor exits, other early-search laws or collective noncollinear resolution. This is an ordinary proof for the stated policy, not a general factoring lower bound. |
| [Acquired Gram moments and correlated refinement](collar-gram-refinement.md) | Six polygon moments and the exact integer Gram determinant have polynomial bit cost through one ten-coordinate Euclidean recurrence. A $`G`$-offset mesh with $`G\ge32\max(M,\Gamma)`$ has conditional mass and Gram reference errors at most $`1/16`$, using $`O(n)`$ random bits. | The actual six-moment determinant, ordered-triple square identity, nonnegativity and common-line implication are Lean-checked. Moment acquisition and the correlated triple-retention law are ordinary. Parent and sampled-child statistics are acquired; the weighted triple mean and a useful collective readout are not. The coarse-cap bound still applies under its specified search policy. |
| [Joint fixed-polygon slab Gram acquisition](fixed-slab-gram-acquisition.md) | Every index-range Gram sum has polynomial bit cost in the complete binary input, including the box bound and $`\log(K+1)`$. Positive slabs can be listed in $`O(1+H\log(K+1))`$ acquired queries; exact Gram-weighted sampling takes polynomial expected work without enumerating them. | A shared slab index and a degree-four monomial lift reduce the aggregate to a constant number of lattice counts in dimension at most eleven. The finite quotient/fiber/aggregation bridge is Lean-checked; acquisition and sampling are ordinary. The parent polygon is fixed. A zero Gram profile does not exclude a factor, and indexed nonlinear collars are outside this linear encoding. |
| [Algebraic candidate sets and consecutive slab unions](algebraic-collar-leaf-search.md) | A degree $`D`$ vanishing relation, when present, is acquired and resolves the candidate set in polynomial work in the input bits and numerical $`D`$. Consecutive slab unions require $`O(1+B_D\log(K+1))`$ such calls when every singleton slab admits a relation. | Ordinary working proof, not Lean-formalized. $`B_D`$ is the minimum number of consecutive blocks admitting degree $`D`$ relations; it is an analysis parameter, not an acquired partition. The complete fixed-root degree budget below rules out a polynomial expected cover size for unchanged old balanced roots. Later target-preserving deletion or a different family requires its own bound. |
| [Complete fixed-root polynomial covers](fixed-root-algebraic-cover-budget.md) | On one unchanged balanced root, every complete cover satisfies $`\sum_i d_i>\sqrt N/2048`$. Degree $`D`$ covers therefore need more than $`\sqrt N/(2048D)`$ pieces on every seed. | The actual polynomial grid-cover argument is Lean-checked; grid placement and expected-cover consequences are ordinary. Arbitrary grouping and invertible affine changes are included. Later target-preserving deletion, early factor exits and compressed high-degree representations are outside this certificate bound. |
| [Acquired polynomial moment sampling](polynomial-moment-sampling.md) | Polynomial expected per-draw bit work in input length and numerical $`D`$. The public sampler is within rank $`r`$ of every squared degree $`D`$ polynomial weight. A good-seed fraction $`\eta`$ with concentration mass $`R`$ gives expected work at most $`\mu_N r_{\max}R/\eta`$. | All moment, integer-weight, rank-draw and failed-family costs are charged. A useful concentration bound is not established for a public factoring family. The acquired defect-only minimizer has normalization greater than $`N/(2^{18}D^3)`$ on sufficiently wide old balanced caps; this does not bound the full bivariate sampler or additional factor exits. |
| [Adaptive endpoint collars](adaptive-collar-refinement.md) and [random local refinement](random-offset-collar-refinement.md) | Deterministic $`O(N^{1/3}\,\mathrm{poly}(n))`$ work and polynomial space. The finite random-offset variant has the same bound on every seed; its total expectation is bounded by $`\mathrm{poly}(n)(1+\mathbb E V_N)`$ for the actual visited-piece count $`V_N`$. | Empty pieces are discarded; every collinear candidate set is resolved by one line–product quadratic. Collar nesting, retention, defect, line equations and vertex-area identity are Lean-checked. Exact polygon counts, the lattice area argument, random survival probabilities and complexity are ordinary. Only noncollinear pieces continue. The proved one-point survival law does not yet bound expected branching by a polynomial. This route remains slower than the selector baseline. |
| [Reused collar counts and candidate selection](collar-candidate-readout.md) | Deterministic $`O((K+M)\,\mathrm{poly}(n+\log(K+1)))`$ work and polynomial working space, with $`M\le\sum_{\lvert d\rvert\le\lfloor N/(4K^2)\rfloor}\tau(N+d)`$. Thus $`K=\lceil N^{1/3}\rceil`$ gives $`N^{1/3+o(1)}`$; a paid uniform-rank batching sampler has the same expected-work bound. | Exact rational floor sums acquire the piece counts. Sequential enumeration handles every prefix, including zero counts; the repeated sampler uses the full interval with its guaranteed target. Divisor encoding and the finite candidate bound are Lean-checked; counting, enumeration, sampling and complexity are ordinary. This improves the collar readout, while remaining slower than the existing selector bound. No neighboring integer is factored. |
| [Acquired product-band Fourier control](dyadic-product-band-control.md) | $`O(n)`$ rectangle entries per sample; real and complex variance at most $`2N(1+\ln(2N))^3`$. Verified bisection and fresh restarts cost expected $`O(N\,\mathrm{poly}(n))`$ bit work. | The removed region has zero target coefficient and all retained products lie in $`[N/2,2N)`$. Gcd collision construction and finite injection are Lean-checked; the harmonic, variance and cost bounds are ordinary. This improves the raw broad-prefix sampler, not the best factoring bound. Clipped $`Q`$ ranges do not inherit the original zero-packet identities. |
| [Tangent–secant Fourier collars](tangent-secant-fourier-collars.md) | $`O(nK)`$ acquired polygons retain $`\lvert PQ-N\rvert \le N/(4K^2)`$. A dyadic grid with modulus strictly above that bound gives deterministic $`O((K+N/K)\,\mathrm{poly}(n+\log(K+1)))`$ readout work. | Exact half-open bins retain the original prefix once. The target-only no-alias guard permits a modulus smaller than $`N`$. Every piece and grid entry is paid; the optimized certificate is $`\sqrt N\,\mathrm{poly}(n)`$, with no improved global factoring bound. This ordinary construction does not assume shared evaluation of its list-by-grid product. |
| [Shared radix-two Fourier readout](fft-shared-product-readout.md) | $`J=n+\lceil\log_2\max I\rceil=O(n)`$ refinement levels; the first $`n`$ distinguished odd-grid packets are zero. A separately evaluated shifted grid of $`S\le T=2^n`$ entries has complex variance at least $`\lvert I_o\rvert T/S-C`$, with $`C=[p\in I]`$. | The actual integer partition and odd-frequency packets are Lean-checked. The ordinary variance formula retains all product aliases and their multiplicities. Transform depth is polynomial; polynomial total evaluation of the remaining correlated averages is unproved. This variance bound is not a general algorithmic lower bound. |
| [Quadratic entries on arbitrary rational polygons](gaussian-mask-quadratic-acquisition.md) | Deterministic $`\mathrm{poly}(L+b_{\rm prec})`$ bit work and space for the full complex entry to error $`2^{-b_{\rm prec}}`$. | $`L`$ includes every facet and rational phase coefficient. Covers weighted and translated triangles, prefix intersections, empty sets, points and segments. Whole-lattice Gaussian masks, normalized genus-two reduction and an exact signed triangulation pay all coefficient and precision costs. The finite mask error composition is Lean-checked; analytic acquisition and complexity are ordinary. Final target aggregation remains open. |
| [Rational Gaussian sums in dimension two](rational-gaussian-theta-acquisition.md) | For each fixed polynomial weight degree $`d`$, deterministic $`\mathrm{poly}_d(L+b)`$ bit work for absolute error $`2^{-b}`$. | The supplied positive rational sum of squares has a positive-definite quadratic matrix, checked exactly. The constructor pays for reduction of arbitrarily ill-conditioned rational periods, transformation phases, centers, tails and finite-difference weights. This is an ordinary proof, not an implemented or Lean-certified special-function evaluator. |
| [Elementary diamond and triangle formulas](quadratic-polygon-character-acquisition.md) | Four one-dimensional quadratic sums for a diamond's complex entry; two for an unshifted triangle's real entry. The residue construction for weights $`a,b`$ uses $`O(ab)`$ such sums. | The polygon constructor above supersedes the numerical $`ab`$ dependence. The elementary formulas remain useful identities, with the triangle's finite opposite-frequency contraction Lean-checked. |
| [Public separating-root pool](public-even-root-cover-formalization.md) | At most $`n`$ even cutoffs; $`O(n^3)`$ schoolbook bit work for initialization and $`O(n^2)`$ output bits. | The actual pool depends only on $`N`$. Its size, evenness, thin-band coverage and a factor-bearing numerator request are Lean-checked. The bit-cost argument is ordinary; acquiring the numerator or selector remains open. |
| [Fourier readout after entry acquisition](fourier-readout-acquisition.md) | On broad odd factor boxes with both scales exponential in $`n`$, every single-frequency importance proposal has variance at least $`2^{\Omega(\sqrt n)}`$. The bound survives polynomial-size dyadic coset batches. | A moment bound for these explicit unbiased readouts, not a factoring-time lower bound. Actual divisor-multiplicity coefficients give the uniform L1 witness; the finite importance identities and Cauchy inequality are Lean-checked. Exact reciprocal tracing reduces the target to a dyadic inverse-window count. Arbitrary controls, correlations and other readouts remain open; an acquired control must pay its mean as well as its pointwise values. |
| [Bounded bilinear character entry](bounded-bilinear-character-acquisition.md) | Deterministic $`\mathrm{poly}(L+b)`$ bit work and storage for absolute error $`2^{-b}`$, where $`L`$ is the binary length of the modulus, affine phase coefficients and two interval endpoints per input. Every requested frequency is covered. | Unconditional ordinary acquisition theorem: narrow residue bands, constructed two-dimensional lattice generating functions, exact pole classification and polynomial guard precision. The finite kernel, residual and polynomial dataflow are Lean-checked. This acquires each correlated $`T-1,T+1`$ entry; its final target Fourier coefficient remains unacquired. |
| [Correlated modular entries and affine offsets](native-arithmetic-gate-compiler.md) | If every supplied modulus divides $`T-1`$, the joint entry is acquired in polynomial bit work in the list and $`\log T`$; affine offsets admit polynomial work to precision $`2^{-b}`$. The same two inputs are retained in every character. | The labelled-period affine core is Lean-checked; CRT, interval acquisition and costs are ordinary. On a coprime target the unweighted joint count is independent of the particular $`N`$. The two moduli $`T-1,T+1`$ together enforce exact multiplication, and their correlated bounded entry now has the polynomial approximation constructor above; its final target Fourier contraction remains unacquired. |
| [Native arithmetic gates and the exact middle join](native-arithmetic-gate-compiler.md) | One bilinear gate entry: $`O((A+1)^2(m+1)^3)`$ bit operations; the whole middle block is acquired in polynomial work as one integer amplitude and phase. All gate entries and one independent-edge sample at supplied frequencies admit absolute error $`2^{-b}`$ in $`\mathrm{poly}(n,b)`$ work; exact frequency generation has polynomial expected cost. | Composite moduli are allowed; gcds acquire the bilinear character sums without factoring the modulus. The finite character/fiber core is Lean-checked within its explicit scope; the source transforms, joins and costs are ordinary. Exact inverse-transform elimination divides the raw second moment by $`M^{A^2}`$, but the resulting proper-factor estimator still has variance at least $`M^{2A^2}-16`$. General bounded input-digit joins remain unacquired; this is not a polynomial factoring result. |
| [Translated-crossing estimator](translated-crossing-sampler.md) | One exact integer-valued sample costs $`C_s(n)=2^{O(n/\log n)}`$ bit work and has mean equal to the requested count. Whole-path variance is the sum of expected nonzero squared Fourier coefficients. | The actual three-bit permutation, translation average and row factorization are Lean-checked within their scope. Ordinary padding, equal-width row contraction, square-tower schedule and signed table acquisition give the sample cost. No polynomial variance bound is proved. A bound $`V(n)`$ would give expected factoring work $`\widetilde O(n(1+V(n))C_s(n))`$; the polynomial endpoint needs both the statistical cost and acquisition improved. This row is not an unconditional factoring-time improvement. |
| [Joint fine-collar readout using the external tensor constructor](polynomial-critical-step.md) | Deterministic $`2^{O(n/\sqrt{\log n})}`$ total work for interval counts and factor unranking, without a numerical $`K`$ scan. | At $`K=2^{\lceil n/2\rceil}`$ the indexed collar count equals the proper-divisor interval count. At most $`2n`$ binary-prefix queries invoke the actual paid external constructor; polynomially many calls preserve its bound. The external finite-alphabet theorem includes grouping, written signed tables and padding, and has an independent Lean/nanoda verification record. The indexed boundary conversion is locally Lean-checked; the collar-to-prefix transfer is ordinary. Polynomial expected joint acquisition remains the active gap. |
| [Supplied positive layered tensor word](layered-positive-prefix-contraction.md) | Polynomial construction of one matrix of order $`r(L+1)`$; deterministic matching computes a promised $`0/1`$ boundary contraction. | Exact ordinary permanent/matching bijection for explicit nonnegative rational base matrices with paid entry bits. Different layers and fixed boundary subsets are allowed; exponential compound tables are not written. A polynomial arithmetic compiler is not yet acquired. |
| [One marked contraction for the factor sum](one-contraction-factor-moment.md) | One exact integer evaluation, total $`2^{O(n/\sqrt{\log n})}`$ bit work; polynomial residue and square-root decoding. | Ordinary modified source adapter, using the existing external integer-table evaluator. Public $`R=2^{n+3}`$ gives residue $`4+R(1+N+p+q)`$ modulo $`R^2`$. Original row/state loops are retained; new entry height has logarithmic evaluator overhead. This shares all readout but does not improve the exponent or authorize relative-error residue extraction. |
| [Interpolated rows and repeated raw merging](interpolated-top-row-acquisition.md) | Polynomial acquisition per actual row and explicit grouping; pair width $`\lambda=10(A/P)^2w`$. Raw merges preserve the row procedure down to two groups. | Ordinary source-specific decoder and cost proof; composite-ring interpolation uniqueness and unit certificates are Lean-checked. No local-state enumeration or grouping search. The full written table has $`P2^{(P-1)\lambda}`$ entries; the current evaluator retains the half-rate. The final shared-label marked sum remains unacquired in polynomial work. |
| [One-side tensor support and its first join restriction](bit-reversed-boundary-support.md) | Deterministic polynomial exact support count and marked sum; polynomial expected exact uniform or canonical-mark sampling. Carry transfers have at most 112 states and $`A+5`$ columns. | Ordinary bijection and bit-cost proofs. Both FA digit images can be enforced directly, reducing support by $`(M/B)^L>2^{3W}`$; $`n\le W=O(n)`$. The next row acquires the transform join. Uniform global compatibility here is $`4/\lvert\mathcal S\rvert`$, exponentially small for both one-side supports; this is a bound on these samplers only. |
| [Both transform sides joined on shared inputs](alternating-carry-join-sampling.md) | Polynomial exact count and first-input moment for smaller boxes retaining every global solution; exact uniform sampling has polynomial expected bit cost. Carry-fiber dimension is $`O(n^{3/4}+\sqrt n\log n)`$. The original wider law has an exact sampler with acceptance at least $`1/4`$. | Ordinary full construction and cost proof, using Lean-checked residue bijections and carry-range bounds. Input masks and complete conditional fibers are acquired; no unknown normalizer is supplied. All FA-to-MID and MID-to-IB equalities hold. The input mask is still exponential, and the final IB-to-carry and crossing-carry agreement is not yet contracted. |
| [Sampling a unit nonnegative tensor contraction](unique-tensor-importance-formalization.md) | Exact second moment $`1/q_{\ast}`$, variance $`1/q_{\ast}-1`$, and witness-hit probability $`q_{\ast}`$. | Lean-checked for the actual product of natural local entries with total one. Polynomial variance requires inverse-polynomial proposal mass on its unique witness. Proposal acquisition, reconstruction and total trial work are not supplied by the identity; signed decompositions are outside this statement. |
| [Earlier uniform tensor algorithm: explicit rate](uniform-tensor-rate.md) | Deterministic $`2^{O(n/(\log n)^c)}`$ bit steps, $`c=\log_{16}(12/11)>0`$ | An ordinary quantitative consequence of the pinned earlier source algorithm, including its finite-alphabet compilation. The finite contraction core is separately formalized; the full source is not freshly replayed here. The external half-rate construction above gives a stronger complete tensor bound using a different proved evaluator and schedule. Neither row claims the best general factoring bound. |
| [Initialized shared-tail acquisition](initialized-shared-tail-contraction.md) | Four-coordinate degree-two transfer; $`\widetilde O(\sqrt m)`$ ring operations, conservative $`\widetilde O(\sqrt m\,n^2)`$ bits and $`\widetilde O(\sqrt m\,n)`$ stored bits | The actual coefficient-derived recurrence, initialization, step and readouts are Lean-checked over a field with explicit nonzero integer denominators. Ordinary monic block analysis acquires both corrections with one final checked normalization and no boundary inversion. The same full computation also acquires the correct child's factor-bearing boundary by one further known-unit update. This improves the correction's linear baseline, while leaving the parent/global square-root exponent unchanged. |
| [Shared binary covariance tail](dyadic-selector-shared-tail.md) | Exact single-boundary-factor correction; both correlated prefix sums acquired in $`O(m)`$ ring operations, one checked inverse and $`O(m)`$ stored residues | Actual finite coefficient splitting, retained cross term and same-child prefix telescope are Lean-checked. They support $`S_{2m}(a)=(-1)^bS_m(y)^2+2f_m(y)T_{m,b}(y)`$ for $`y=(a+b)/2`$ through ordinary covariance. Prefix sharing avoids a quadratic index-pair enumeration. A same-child combination becomes one endpoint product; the other remains a prefix. The closed boundary formula and acquisition costs are ordinary. This does not improve the existing square-root matrix-block baseline. |
| [Binary digit selector and one-child descent](binary-digit-selector-descent.md) | $`O(n)`$ states per root, $`K=O(n)`$ roots; expected $`O(n^2(T(n)+P(n)))`$ by whole-chain caps, or $`O(KG(n))`$ from a direct whole-chain mean $`G(n)`$ | The actual cofactor normalization and quotient/sign readout are Lean-checked over a field with an injective grid. The ordinary CRT proof gives a factor or a global sign selecting an original parity subprogression. Polynomial acquisition remains unproved. The required bound may cover the actual reached dyadic family, with shared work charged once; all off-promise chains are capped and all factors verified. |
| [Initialized selector matrix product](binary-digit-selector-descent.md) | Three coordinates, polynomial matrix entries of degree at most two; direct $`O(\ell)`$ or blocked $`\widetilde O(\sqrt\ell)`$ ring operations | Input $`(1,0,1)`$ is known, and the output ratio is $`S_\ell(a)`$. Final factorial division is by a unit on the promise. Matrix-block acquisition, evaluations and ordered products are included. Constant dimension and a first-order Newton coefficient recurrence do not prove polynomial work in $`n`$. |
| [Factor-preserving cofactor descent](progression-cofactor-descent.md) | $`O((\log(L+2))^{\log_2 3})`$ nodes per root. With $`K=O(n)`$ roots, $`h=O(\log n)`$ and $`M=K\sum_{j=0}^{h}3^j`$, capped passes give expected $`O(MhT(n)+M\,\mathrm{poly}(n))`$ | The actual finite cofactor selector and child-product transfer are Lean-checked; CRT preservation, tree and capped-pass proofs are ordinary. The missing arithmetic theorem is conditional mean $`T(n)`$ for correct pair-or-factor completion on separating rectangle calls. Tails are retained before requests; all other calls are capped, charged and need no correctness promise. No polynomial $`T(n)`$ is established by the three-coordinate merge. |
| [Shared progression-prefix family](odd-product-residue-batching.md#4-a-positive-shared-prefix-compiler-for-one-fixed-progression) | All $`v`$ declared prefixes of one fixed progression through length $`L`$: $`\widetilde O(\sqrt L+v)`$ ring operations, with conservative $`\widetilde O((\sqrt L+v)n^2)`$ bits for $`L\le N`$ | Full blocks and every unequal tail are acquired jointly. Product decomposition and zero propagation are Lean-checked; the interval-tree compiler and cost are ordinary. Monic evaluation handles nonunits and zeros. This replaces $`v`$ separate acquisitions, while retaining the single-query square-root scale. Later batches and different progressions require their own paid work. |
| [Factor-producing child at an even cutoff](binomial-signed-query-halving.md) | For $`p\le2b\lt \min(2p,q)`$, $`\gcd(\binom{(N-1)/2}{b},N)=p`$; a guaranteed public even pool has $`O(n)`$ entries | The actual numerator and binomial gcd are now Lean-checked. Since $`b!`$ is a unit, the numerator alone suffices, avoiding a residual tensor readout. It is an odd factorial product up to a unit, so the block bound remains $`\widetilde O(\sqrt b\,n+\mathrm{poly}(n))`$; this does not yet lower the acquisition exponent. |
| [One retained unit evaluation](truncated-binomial-sparse-oracle.md) | On $`p\le B\lt \min(2p,q)`$, $`L_{B,a}((1+T)^N-1)=qa^p`$; every unit $`a`$ gives gcd exactly $`q`$. Direct truncation costs $`O((B+1)^2n^3)`$ bit operations with schoolbook arithmetic | The actual retained sum, unit gcd and distinction from ordinary circuit evaluation are Lean-checked. Polynomial mean acquisition on this band would suffice through the paid fair cutoff pool; that acquisition theorem must be proved, not assumed in the final factoring theorem. Sparse output does not by itself acquire this scalar. |
| [Normalized-trace realization](singular-section-normalized-trace.md) | The integral trace is $`N\lambda`$; modulus $`N^2`$ suffices for integer division, or retain $`\lambda`$ directly modulo $`N`$. The full power sequence has exact linear recurrence order $`N`$ | The actual cyclic matrix trace, residue division and geometric-sum certificates are Lean-checked. For every parameter $`c`$ with $`c,1-c`$ units, the ordinary proof gives order $`N`$ for a fixed linear representation of all powers, including eventual recurrences. A single requested coefficient or a thin-band algorithm remains outside that restriction. Explicit quotient powering retains $`N`$ coefficients and improves no acquisition bound. |
| [Public singular-stride section](semiprime-singular-stride.md) | On the separating band and for $`t\ge1`$, $`(-1)^B\binom{Nt-1}{B}=1-tq\bmod N`$; exact two-state recurrence, with pole orders two modulo $`p`$ and one modulo $`q`$ | The public stride is $`N`$ and its offset is $`N-1-B`$. This is actual degree collapse, not a bound on acquisition. Its unknown slope determines $`q`$; the public recurrence alone does not determine it. The binomial identity and recurrence are Lean-checked; generating functions and the exact shift module are ordinary. |
| [Factorial factor-or-value acquisition](binomial-factorial-block-acquisition.md) | Classical $`\widetilde O((\sqrt B+1)n+\mathrm{poly}(n))`$ work and comparable stored bits; increasing cutoffs stop in $`\widetilde O(\sqrt p\,n+\mathrm{poly}(n))`$ | Given $`D=B!\bmod N`$ and $`B\lt q`$, the Lean-checked readout returns the exact coefficient if $`B\lt p`$ and the factor $`p`$ otherwise. Product/remainder trees acquire $`D`$ over the composite ring without nonunit division. This is a concrete baseline for this route, not the best general factoring bound. |
| [First-order harmonic contraction](thin-band-harmonic-product.md) | Exact $`A_N(B)=NH_B=q\bmod N`$ on the thin band; two-coordinate unnormalized product transfer | Higher distinct-denominator terms vanish. Reciprocal-weight acquisition remains required; an exact reduced denominator of $`H_B`$ already has gcd $`p`$ with $`N`$. Constant local state does not bound the work of the varying-length product. Ordinary proof. |
| [Binary coefficient sections](binomial-cartier-sections.md) | At most $`B+1`$ numerator coefficients and $`O((B+1)^2\log(N+1))`$ schoolbook ring operations; $`P_r(1)=2^{rB}`$ is a unit | Actual finite parity updates and their unit/no-linear-cancellation invariant are Lean-checked. Unit strides preserve pole order $`B+1`$; this does not cover the singular public stride $`N`$ and is not a general scalar lower bound. Dense work is polynomial in the numerical cutoff. |
| [Public binomial cutoff law](binomial-public-cutoff-density.md) | Exact-scalar success at least $`1/4`$ for every fixed distinct odd semiprime; expected factoring work at most $`4\mu_N`$ | Choose $`S=\lfloor\sqrt N\rfloor`$ with probability $`1/4`$, otherwise a uniform cutoff in $`1,\ldots,S`$. Actual block recurrence, no adjacent zeros, the bad-to-good injection and finite density bound are Lean-checked. The joint mean includes $`T_N(S)/4+3\sum_{B=1}^{S}T_N(B)/(4S)`$ and all setup/failures/readout. Polynomial acquisition of this mean is still required; approximate or aborting contractions need their own useful-output guarantee. |
| [Boundary-binomial factor reduction](binomial-boundary-factor-reduction.md) | $`O(n)`$ public scalar queries; total $`\sum_j T_N(B_j)+\mathrm{poly}(n)`$. Fair interleaving instead gives $`O(n\mathbb E T+\mathrm{poly}(n))`$ from one guaranteed-band job of mean charged completion cost $`\mathbb E T`$ | The clipped dyadic cutoffs guarantee one with $`1-(-1)^B\binom{N-1}{B}=q\bmod N`$. The actual thin-band tensor is $`q\delta_p`$ and its weighted contraction is Lean-checked. The interleaved jobs have bounded outputs and resumable charged execution; off-promise jobs may never finish. Pascal cancellation removes the interior coefficient list. Polynomial acquisition of the remaining large-index coefficient is not yet proved. |
| [Full binomial tensor versus its masked prefix](binomial-coefficient-cut-rank.md) | Full binary-cut rank $`\min(p,2^s,\lfloor N/2^s\rfloor+1)`$ over $`\mathbb F_q`$; the separating prefix has bond one | A public cut near $`\sqrt N`$ forces full-representation bond greater than $`p/2`$. This is not a scalar-query lower bound: early restriction to the separating prefix yields exactly one delta at the unknown $`p`$. Its support or scalar still has to be acquired. |
| [Anchored horizontal tensor cut](joined-carry-horizontal-cut.md) | Rank at least $`2^{t-1}`$ at an actual low/high bit-pair cut for $`m\ge2t+1`$ | The full retained anchored endpoint tensor contains an identity minor, uniformly over odd public low words. Hidden-selector recovery, all crossed guards and actual bit coordinates are Lean-checked; the field-rank argument is ordinary. This concerns the stated horizontal chain, not the fully constrained factor tensor or arbitrary contractions. The old $`3^t`$ count covered carry tuples, not every separator wire. |
| [Nilpotent binomial separators](nilpotent-frobenius-separator-thresholds.md) | Prime-component multiplication ranks $`\max(d-p,0)`$ and $`\max(d-q,0)`$; separation begins at $`d>p`$ | Low binomial coefficients and $`(x+z)^N=x^N`$ for $`z^d=0`$, $`d\le p`$, $`N=0`$ in a commutative algebra are Lean-checked. The full power polynomial has a short circuit; its first nonzero coefficient index modulo $`N`$ is $`p`$. Degree alone is not an execution lower bound, and a compressed coefficient or rank readout remains a separate target. |
| [Patched half-turn refinement](half-turn-kernel-boundary-catalogue.md) | At most $`2E`$ atoms and $`8E^2`$ phase-independent candidate scales; deterministic polynomial complete all-scale acquisition in $`n,E`$ | The constructed refinement preserves every original interval-label function. Its common boundaries are explicitly small even for large numerical overlay slopes; the kernel-span pairing is known and has rank at most two. Patch reconstruction, integer boundary cancellation and occupied-label counts are Lean-checked. This is a single-stage interval-base refinement, not closure under arbitrarily many old overlays. The following row gives a family where this complete acquisition yields no progress. |
| [Uniform outside-patch obstruction](patched-half-turn-low-return-obstruction.md) | In the stated top dyadic two-child template, every outside selector leaves the relation space exactly $`\{00,11\}`$ when the parent has at least twenty odd points | All scales, the known kernel square, stars on atoms of mass at most eight, actual interval product-range-zero rows and the count-one parent premise are included. Low-return rigidity reduces every other scale to the identity/half-turn baseline; a paired-triangle dual preserves both original labels. Its constructed functional, full named row-span cancellation and rectangle signature are Lean-checked; the arithmetic geometry remains ordinary. Additional prior relations and refinements of low cells are outside this theorem. |
| [Separate safe-subdivision envelope](safe-subdivision-modulus-work.md) | Every eligible disjoint safe subdivision obeys $`\sum_i(1+L_i)\ge M_0`$; a target modulus $`R`$ requires at least $`M_0/(1+R/(2\lfloor\sqrt N\rfloor))`$ nonempty pieces | Here $`L_i`$ is the existing independent chart upper-bound surrogate and $`M_0`$ is the original odd source mass. The inequality holds for every cut choice and hence in expectation. It does not lower-bound actual chart execution or joint contraction. Shared cancellation, elimination of whole families, or a better leaf evaluator can escape this surrogate. |
| [Common sparse-boundary catalogue](overlay-boundaries-and-emergent-directions.md) | At most $`a^2b^2`$ scales after paid acquisition of the difference operator and all atom boundaries | $`a`$ is operator support and $`b`$ the union of atom-boundary supports. A graph on the $`E`$ atoms acquires the periodic space $`W`$; its square has known zero value. The candidates plus $`W\otimes W`$ cover all scale menus plus that same enrichment, without enumerating atom unions. Integer no-generalized-kernel and orbit telescoping are Lean-checked; the dyadic catalogue application is ordinary. Small boundary acquisition and useful prefix progress remain required. |
| [Quadratic logarithmic decoding](quadratic-log-moment-scale-decoding.md) | At most $`2^{\tau(A)+1}`$ scales per consistent pair, $`\tau(A)=\min(n-2,v_2\lvert A\rvert ,1+v_2L_1(A))`$; full cutoff catalogue $`(2^E+4^E2^{h+1})\mathrm{poly}_k(n,e,E,q)`$ | Degree $`n`$ and degree $`2n`$ weighted counts acquire logarithmic moments. Their linear transport constraint is Lean-checked. A scalable mask pair leaves every unit compatible with the physical first moment and product, but only four candidates with this test. This proves acquisition for low $`\tau`$ components, not useful prefix progress. |
| [Complete scale-menu sampling](principal-coset-alignment-sampling.md) | $`(4^E+b\sum_{\mathrm{branches}}\max(1,R))\mathrm{poly}_k(n,e,E,q)`$, with $`R=Q/(c\,s)`$ and $`b=O(E+\log(1/\delta))`$ | Principal-coset pair counts and cyclic stabilizers are polynomially acquired for fixed $`k`$. Exact per-branch success is $`cs/Q`$; all diagonal pairs suffice for every polar. Every seed returns sound valued rows, and the complete menu is acquired with probability at least $`1-\delta`$. The ratio sum can be exponential; useful-prefix progress remains separate. This is an ordinary acquisition proof. |
| [Ordered anchored carry block](joined-carry-interval-order.md) | $`O(tm^2)`$ bit work compiles an endpoint interval to one selector interval for fixed high word $`z`$ with $`2^t\le2z`$ | Actual endpoint arithmetic, strict order, suffix remainder and inverse bijection are Lean-checked. An extra low-factor prefix leaves a width $`t`$ inverse rectangle; the terminal suffix adds its correlated variable-modulus weight. This does not sum all high words or prove closure of that full weighted join. A specified retained cut has rank $`2^{t-1}`$, directing the search toward other contraction orders. |
| [Products of fixed-overlay masks](fixed-overlay-mask-products.md) | Polynomial bit work per atom for fixed $`k`$; product-based scale catalogue $`4^E2^h\mathrm{poly}_k(n,e,E,q)`$ | A degree $`n`$ integer logarithm polynomial and fixed-dimensional weighted counting acquire the full product without listing points. This covers every scale with a component mass of dyadic valuation at most $`h`$, even when its first moment is zero. The finite product transport is already Lean-checked; weighted acquisition and even-power root enumeration are ordinary. Root-family compression and useful prefix progress remain targets. |
| [Moment-derived alignment catalogue](bounded-valuation-moment-scale-catalogue.md) | $`(2^E+L_h)\mathrm{poly}_k(n,e,E,q)`$ with $`L_h\le4^E2^h`$; polynomial for fixed $`k`$ and $`E,h=O(\log n)`$ | Acquires every scale whose overlap graph has a component moment of dyadic valuation at most $`h\lt n`$. Odd-mask transport, the inverse candidate, extra-coordinate count, and exact $`2^t`$ lifts are Lean-checked; fixed-dimensional acquisition and complete component coverage are ordinary. Actual visited costs admit the critical-tail mean bound for $`Z=2E+h`$. Useful original-prefix progress and its arithmetic tail law remain open. |
| [Full retained carry-row tensor](retained-carry-row-profile.md) | $`O(m)`$ constant-sized local tensors; three internal states, or six with the range guard. Every affine XOR representation has $`\Phi\ge2^{m-3}`$, or $`\Phi\ge3\cdot2^{m-5}`$ with guards | Exact three-state transitions, path uniqueness and whole-word readout are Lean-checked, as is the addition cofactor and its odd solution count. Degree/support/profile bounds and the guarded tensor are ordinary. This preserves all factor bits and endpoints; stacking $`t`$ rows still permits a $`3^t`$ state-tuple bound. No whole-network polynomial bound or unavoidable tree visitation is asserted. |
| [Rank-deficit histogram averaging](rank-deficit-profile-tail.md) | $`\mathbb ES\le a(n)+D B(n)/2`$ when $`\mathbb E[J+M_0]\le a(n)`$ and $`2^d\mathbb EM_d\le B(n)`$ for $`1\le d\le D`$ | $`M_d`$ counts all visited terms with deficit at least $`d`$; $`J`$ counts charged occurrences. Polynomial finite $`D`$ permits the critical $`2^{-d}`$ tail, including rare large profiles and correlated prefixes. The finite histogram and visited-family bounds are Lean-checked. For a fixed binary tree, a cumulative cap $`L`$ gives total internal work $`\widetilde O((V+1)^4(L+1)^4)`$ without an extra node-count factor; source acquisition and readout remain paid. The multiplication-specific tail law remains the arithmetic target. |
| [Robust relation-code hull descent](robust-fiber-hull-template-descent.md) | $`q=4`$, at most 15 base cells, and at most $`3n`$ accepted steps to at most three candidates; conditional expected $`O(n^2B/\eta)`$ total work | Compile seeds for which every relation-code fiber has a contracting interval hull. Actual values select a fiber after acquisition; full margins and bounded-atom stars remain available. Lean checks the concrete alternating fibers, physical cuts and rounded contraction. Its exact gate is readability of one of $`1000,1100,1010,1110`$, strictly broadening fixed median-prefix readout; a uniform useful-template law is still needed. |
| [Small-order group obstruction](small-order-scale-overlay-obstruction.md) | For a low-displacing group of order $`h`$, query masses $`>cE_{\ast}`$ and outside mass $`>hcE_{\ast}`$ force all original labels to survive, for every endpoint choice | Three inverse matchings annihilate the complete group alignment menu, including noninvolutions. Finite cancellation, coarse diagonals/stars and edge-signature tests are Lean-checked; geometry and pushforward are ordinary. Explicit principal groups with polynomial $`h`$ have polynomial witness acquisition for supported fixed-overlay predicates. Inherited base zeros and the parent-only local promise delimit the conclusion. |
| [Targeted large-order scale proposal](targeted-large-order-scale-sampling.md) | $`O(n^2)`$ scale acquisition, at most $`2n`$ random bits; order at least $`2^n/8`$ and four scaled roots | Sample prescribed mod-sixteen classes in a safe source/window pair, then form $`\beta=vu^{-1}`$. This forces a public low return and avoids the stated small-order displacement condition. The fixed-bit law is on an explicit Cartesian subpool. Root acquisition and all template work remain charged; useful target gain is not proved. |
| [Complete one-overlay rejection certificate](one-overlay-complete-domain-repair.md) | Exact atom counts and at most $`2E-2`$ witnessed forest edges can certify no added original local relation | Connecting each forced block's nonsmall vertices reduces the entire two-scale menu modulo small-atom stars to one packet. Two nonsmall outside atoms supply a repair triangle unless that packet is already a known star sum. Counting, edge search and every failed proposal are paid. The finite implication is ordinary; a bounded search can remain inconclusive. |
| [Bounded-atom stars in endpoint search](bounded-atom-star-seed-compilation.md) | For fixed $`c`$, SMALL flags use projection dimension $`2k+(c+1)(k+1)`$; star values need $`O(cn)`$ clipped counts per atom. Baseline quotient reduces scale-subset enumeration to $`O((m+1)^d)`$ with $`d\le(E_{\ast}-1)(E_{\ast}-2)/2`$, $`E_{\ast}=e2^k`$ | Enlarges the exact structurally readable seed pool with all whole-atom star rows for atoms of size at most $`c`$. Inverse partners are computed after selecting endpoints, so no inverse variable is inserted into the seed polytope. Fixed $`m`$ count/find and growing $`m`$ existence/search retain their respective scope. Growing $`c`$ and refined product-range zeros remain outside this construction. |
| [Hidden-seed scale hitting](scaling-chain-template-coverage.md) | At a single existential endpoint seed, per-target-dual hit probability $`\varepsilon`$ gives list failure at most $`2^D e^{-\varepsilon m}`$ and expected at most $`D/\varepsilon`$ draws to target-span membership | Actual finite duality, witness count and weighted failure cover are Lean-checked; the independent-draw and rank expectation steps are ordinary. The sampled public list is compiled afterward, so the hidden seed need not be found in advance. Scale draws are fresh; dual events need not be independent. With polynomial list length the conditional factoring bound follows if the arithmetic hit law holds on reached histories. This sufficient fixed-seed law is stronger than direct coverage by a seed chosen after the list; neither coverage law is proved here. |
| [Constant-geometry median descent](constant-geometry-template-descent.md) | At most $`n`$ accepted cuts, $`e\le9`$, and conditional expected $`O(\Lambda nB/\eta)`$ total work with $`\Lambda=O(n)`$ public class slots | A completed template trial costs at most $`B`$ on every outcome and has a nonempty readable endpoint pool with conditional probability at least $`\eta`$ on every reached true-class history. Compiled endpoints remove their rarity penalty. Actual child-box counts and odd-median contraction are Lean-checked. Certified child intervals persist through failures; auxiliary rows are discarded and proof history is paid. False classes are capped and only a proper divisor is returned. Doubling caps remove knowledge of $`\eta`$. The arithmetic useful-template law remains unproved. |
| [Compiled endpoint pools](fixed-template-endpoint-seed-compilation.md) | Polynomial exact count/find/unrank for fixed $`e,k,m`$; polynomial existence/find in $`(n,m)`$ for fixed $`e,k`$, using $`O((m+1)^D)`$ scale subsets with $`D=(e2^k)^2`$ | Fixed affine coefficients and scales; only overlay endpoints vary. Positive flags are bounded-polytope projections and GOOD is coefficient-span membership in the restricted valued menu. Good endpoint rarity incurs no rejection factor. Actual bounded scale support is Lean-checked. The growing $`m`$ extension does not count or uniformly sample the whole union. Template existence and practical exponents remain separate. |
| [Joint shared-mask repairs](shared-mask-wrapped-repair.md) | $`Q(Z\cap\ker R)=Q(Z)`$ from an actual finite repair $`J`$; at most two triangle terms per supplied denominator pair per edge in the stated geometry | Private nonsingleton wrapped copies jointly reproduce every supplied diagonal/polar signature outside the original queries. The finite and valued affine repair core is Lean-checked; arithmetic placement is ordinary. Applies to the named packet family and baseline, not arbitrary complete alignment menus. |
| [Fixed modular overlays](fixed-overlay-alignment-acquisition.md) | $`E\le e2^k`$ atoms and $`O_k(e+nE+mE^2)`$ lattice counts of dimension at most $`2k+2`$; total acquisition polynomial in $`n,e,m,q`$ for fixed $`k`$ | Preserves the original interval-query family while permitting numerically large multipliers. Lean-checked quotient encodings and a proved fixed-dimensional counting algorithm acquire margins, extrema, overlap components and valued rows for every declared scale. Completeness is relative to the supplied list of $`m`$ scales. Implementation, growing-overlay control and useful arithmetic progress remain separate. |
| [Cost weighted by reached prefix progress](cost-weighted-prefix-progress.md) | Expected acquisition at most $`A(n)n\log2+B_N`$ when full conditional cost satisfies $`\mu_t\le A(n)\Delta_t+b_t`$ and $`\mathbb E\sum_t b_t\le B_N`$ | Actual nested candidate filters give the logarithmic potential. Rare expensive profiles and correlated cost/progress are allowed; all failures and retained-state work are charged. A weaker sufficient condition bounds the progress-weighted integral of the cost/drop ratio plus zero-drift work. Finite history aggregation and the rational harmonic alternative $`A(n)n+B_N`$ are Lean-checked directly from actual nested integer masses; the arithmetic law and infinite-horizon application remain ordinary. |
| [Common-preimage packet acquisition](common-preimage-alignment-packets.md) | At most $`r(a+b)`$ interval pieces and $`O(r(a+b)(n+1)^2)`$ endpoint work plus normalization for odd positive $`a,b\lt 2^n`$; shared endpoint family size $`e`$ gives $`O(e(a+b))`$ cuts | The acquired masks $`a^{-1}W,b^{-1}W`$ align by $`b^{-1}a`$. Their diagonal value is the parity of roots $`z^2=abN`$ lying in $`W`$. Numerical multiplier sizes are charged; useful local mass removal is not inferred from compact mask acquisition. |
| [Conditional length-class readout](auxiliary-full-partition-refinement.md#3-conditional-source-length-classes-at-genuine-large-width) | One central query has initial $`E,q=O(1)`$ and conservative $`\widetilde O(n^2)`$ arithmetic; bounded class trials give conditional expected $`LQ/\eta`$, $`L=O(n)`$ | The class index satisfies $`h\ge1`$, $`2^h\le\lfloor\sqrt N\rfloor`$. Its count-one premise holds only in the unique factor-containing class. Wrong classes remain paid and may not reveal their inconsistency; only a verified proper divisor is accepted. The actual public dyadic class, proper-divisor verifier and finite class/seed cost and success laws are Lean-checked. The initial geometry is small, not the candidate integer mass. Its integrated numerical controls and useful-success law remain separate. |
| [Baseline-only central refinement](baseline-mean-mass-progress.md) | Mean fractional removal at most $`7/M`$; on a growing-prime family, at least $`\lfloor\sqrt N\rfloor/32-1`$ cuts to a polynomial threshold | One new source cut removes at most four candidates unless it isolates the true factor. Reverse-disjoint safe windows and hub triangles make other baseline candidates unchanged. This ordinary bound applies only to the point-enriched baseline and central-cut policy; complete alignment and other added valued rows are outside it. |
| [Admissible alignment batches](safe-batch-alignment-endpoints.md) | $`k`$ supplied desired boundaries require at most $`k`$ source cuts and $`O(kn^2)`$ endpoint arithmetic, plus sorting. For $`k=O(n)`$ cuts per acceptance, conditional total $`\widetilde O((n^9+n^{4\theta+1})/\rho)`$ | Exact floor/ceiling inversion compiles both sides of a supplied aligned packet into the safe source partition. All added endpoints persist, so $`O(n)`$ acceptances can accumulate $`O(nk)`$ cuts. Equality certification, packet discovery and policy work remain charged; no useful packet law is inferred. |
| [Persistent mean progress with shared moments](sparse-moment-alignment-compression.md#8-persistent-small-gains-suffice-under-a-mean-mass-law) | Conditional $`\widetilde O(n^6/\delta^4+(n/\delta)^5+(n/\delta)^{2\theta+1})\le\widetilde O((n/\delta)^6)`$ expected acquisition, plus preparation, any extra overhead and final enumeration | Retain $`O(1)`$ new cuts per attempt. A supplied inverse-polynomial exact-policy law $`\mathbb E[M_{t+1}\mid\mathcal H_t]\le(1-\delta)M_t`$ yields a killed-mass tail. Cap at $`O(n/\delta)`$ trials and couple sufficiently accurate compressed acquisitions; each pass succeeds with probability at least $`1/2`$. Small gains suffice; one-third acceptance is unnecessary. Eight fresh passes per doubled cap remove the need to supply the rate to the algorithm. The general arithmetic drift law is unproved. |
| [Sparse moment compression](sparse-moment-alignment-compression.md) | $`\widetilde O(E^3(n+1)^2+E^4+E^{2\theta})`$ for any fixed admissible binary-field matrix exponent $`2\lt \theta\lt 5/2`$; hence $`\widetilde O(n^5)`$ acquisition when $`E,q=O(n)`$ | All coefficient/value rows have $`O(E^4)`$ sparse incidences. Shared rational moments avoid an extra dense sketch factor; every output relation is sound and the full augmented row space is preserved with probability at least $`3/4`$. Binary target descent, field construction and provenance are charged. Same-weight valued-row soundness is Lean-checked; rank preservation and fast acquisition are independently reviewed ordinary arguments, not the frozen numerical implementation. |
| [Capped compressed passes](sparse-moment-alignment-compression.md#7-a-capped-whole-pass-coupling-avoids-that-history-gap) | Conditional $`\widetilde O(n^6/\rho)`$ expected total, plus preparation and final enumeration, without a movement-moment premise | Given a public inverse-polynomial useful-acceptance bound $`\rho`$ on the exact policy's reached states, cap at $`O(n/\rho)`$ trials and reduce compression failure to $`O(\rho/n)`$. Exact/real paths agree until rank loss; Markov plus a conditional union bound gives verified-factor pass probability at least $`1/2`$. Off-path costs remain bounded and sound. The arithmetic $`\rho`$ law is unproved. |
| [Outer-cell protected class](outer-hub-triangle-obstruction.md) | A protected subset containing the true label gives $`M'\ge m(I)`$; if every allowed refined label is protected, $`M'=M`$ | The actual outside cell is a universal unknown-edge neighbor and is fixed at every scale for $`N\le2^n-3`$. Untouched triangles give equal complete-menu signatures. The finite majority/triangle/candidate core is Lean-checked; arithmetic geometry and witness acquisition are ordinary. This identifies an obstruction for this named menu, not a general factorization lower bound or a probability claim. |
| [Accept only certified mass reductions](accepted-mass-trials.md) | Conditional $`\widetilde O(n^7/\rho)`$ total expected acquisition, plus preparation and final enumeration | Retain a trial cut only on a factor answer or $`M'\le2M/3`$. At most $`O(n)`$ accepted refinements give $`E,q=O(n)`$ on every trial; every rejection is paid. Actual-history mean whole-trial cost $`\widetilde O(n^6)`$ and useful-acceptance probability at least $`\rho`$ are required. The uniform arithmetic acceptance law and this policy's implementation remain open. |
| [Movement-supported exact quotient](movement-supported-alignment-quotient.md) | $`\widetilde O(E^3(n+1)^2+(1+u^2)E^4)`$ for $`q=O(E)`$; conditional $`\widetilde O(n^6/\rho)`$ total with accepted trials and $`\mathbb E[u^2\mid\mathcal H]=O(n)`$ | $`u`$ counts cells moved by at least one acquired alignment. Whole-span support, the bound $`r\le uE`$ and restricted pairings are Lean-checked. Forest elimination retains component balances, the promise and the complete target-combination family; its specialized algorithm and costs are ordinary deductions, not the frozen dense implementation. All failed trials and overhead must fit the mean bound; both arithmetic moment and useful-acceptance laws remain unproved. |
| [New central cuts](central-candidate-cut-boundaries.md) and [valued refinement](onehot-refinement-transport-formalization.md) | At least one third of central ranks split a surviving source block when $`M\ge5`$ after singleton cleanup; transported candidates obey $`C'\subseteq C`$ | Both finite statements are Lean-checked from actual block sums and valued coefficient certificates. Compact sampling uses the complement of sorted boundary ranks. Newness does not imply useful gain; the complete arithmetic refinement embedding and sampler costs are ordinary. |
| [Central-rank candidate cut](central-candidate-cut-policy.md) | At most three new retained boundaries per attempt; readable probability $`\rho`$ implies mass contraction $`\delta=\rho/3`$ and conditional $`\widetilde O((n/\rho)^7)`$ expected rebuild work | Draw the cut in the middle third of the actual candidate ranks. Either determined side removes at least one third of the mass. Query the weighted safe obligations and retain old exclusions/failed cuts. This is a proposed public refinement policy; the fixed-input, reached-history lower bound on $`\rho`$ and its adaptive implementation remain open. |
| [Shared candidate-filter refinement](onehot-candidate-mass-progress.md) | Conditional $`\widetilde O((n/\delta)^7)`$ expected rebuild work with $`O(1)`$ new cuts per update, plus preparation/policy work and $`O(B(n)\,\mathrm{poly}(n))`$ final enumeration | Sound interval filters intersect with additive endpoint count. The actual-history law $`\mathbb E[M_{t+1}\mid\mathcal H_t]\le(1-\delta)M_t`$ above threshold $`B`$ gives an exponential stopping-time tail and all fixed moments, paying for growing $`E_t,q_t=O(n+t)`$. The arithmetic contraction law remains unproved. A separate fresh-attempt route uses $`s_N=\mathbb E[\mathbf1_H/M]`$ and $`\mu_N/s_N`$, without requiring polynomial $`\mathbb E[M]`$. These probability arguments are ordinary. |
| [Deterministic complete-family readout](dual-guided-alignment-readout.md) | $`\widetilde O(E^3(n+1)^2+E^6)`$ bit work for $`q=O(E)`$ targets; at most $`E^2`$ independent row hits and $`q`$ terminal relation/dual decisions | Shared component bins separate the complete alignment span without materializing all rows. Actual bin/span algebra is Lean-checked; catalogue, finite-rank search and costs are ordinary. With $`E,q=O(n)`$, one partition costs $`\widetilde O(n^6)`$; rebuilding at $`O(n)`$ reached partitions costs $`\widetilde O(n^7)`$. The integrated solver passed its [39 prescribed controls](prefix-alignment-readout-controls.md); the twelve complete small menus retained an unresolved target, while wide cases certify geometry only. General useful prefix contraction remains an arithmetic requirement. |
| [One-hot semantic prefix readout](onehot-prefix-semantic-readout.md) | $`O(qr)`$ binary/index operations from $`r\le q`$ valued relations; readable dimension $`q-\lvert J\rvert +1`$ for nonempty candidate set $`J`$ | The unique smaller-prime count vector is one-hot. A query is determined exactly when constant on $`J`$, which can strengthen linear-span readout. The finite pairing, candidate criterion and noninjective saturation identity are Lean-checked. Adjoining excluded-cell zeros gives all consequences on the unchanged family in one pass. Useful candidate location or odd-integer mass remains to be bounded. |
| [Graph baseline with one promise](prefix-baseline-cycle-criterion.md) | $`O(E+\lvert \mathcal E(\Gamma)\rvert )`$ binary operations per target after corrected graph acquisition; an unreadable target has a dual on at most two forest fundamental cycles | Full-cell margins, root diagonals, range zeros and point-star corrections define the graph. The actual-walk cut/readout and cycle-chain algebra are Lean-checked; forest construction, arithmetic corrections, index work and path-length bound are ordinary. Further alignment rows must also annihilate the dual before it certifies enriched-menu failure. |
| [Retirement-size moment](sparse-retirement-moment.md) | Selected-atom visits $`S\le2r+\frac12\sum_j k_j\log_2 k_j`$; core work $`O((n+1)^2(1+S))`$ | Retired seal/OUT groups partition the $`2r`$ original vertices. This ordinary potential proof sharpens the expected acquisition ledger using actual group sizes. Use a size-weighted vertex mean; keep random atom counts and group sizes jointly inside the expectation. It supplies no target-gain law. |
| [Complete alignment acquisition with sparse components](sparse-complete-alignment-acquisition.md) | Earlier expected $`O(E^3(n+1)^2\log(E+2)+E^6+qE^4)`$ in the binary-field/small-index convention | Exact randomized compression supplied this expectation. The deterministic shared-bin construction above now attains the corresponding soft bit bound for the complete requested relation family. Paired-overlap rows agree with alignment polars modulo ordinary symmetry. This identifies the same complete menu; actual prefix usefulness and adaptive reuse remain separate. |
| [Sparse copy-component acquisition](sparse-copy-intersection-implementation.md) | At most $`2r`$ comparisons and $`2r(\lfloor\log_2(2r)\rfloor+2)`$ selected-atom incidences; $`O((n+1)^2(1+r\log(r+2)))`$ per relative scale without count preflight | Exact integer boundary witnesses or closure certificates acquire the complete pairwise intersection without a dense incidence matrix. Supplied scales have $`O(n)`$ bits; longer raw inputs add their normalization cost. The mixed-difference core is Lean-checked; graph and amortization are ordinary. Cache by partition version and relative scale; lifted rows, joint dependencies and Gram elimination remain charged. |
| [Paired overlap and public point reduction](transport-convolution-and-point-quotient.md) | At most $`\dim D_\beta\dim D_{\beta^{-1}}`$ base transport rows per acquired domain pair; $`O((T+1)\lvert P\rvert \,\mathrm{poly}(n))`$ point correction for $`T`$ supplied tensor terms | Two compatible copy equalities give a zero-valued base row. Removing point stars retains an exact whole-row correction, including formerly zero transport rows. Reduce against the point/readable baseline before measuring target gain. Domain size and global rank alone do not certify that gain. |
| Shared sparse-template expectation | $`\mathbb E[A_N]+O((n+1)^2\mathbb E[L_N])`$, where $`L_N=\sum_{v\in\mathcal D_N}(1+r_v\log_2(r_v+2))`$ | Distinct completed templates are keyed by partition version and relative scale. All failed or repeated acquisition, lookups, ratios, lifted rows, elimination and readout enter $`A_N`$. With actual prefix $`r_v=O(n)`$, this component costs $`O(n^3\log(n+2)\mathbb E[\lvert \mathcal D_N\rvert ])`$. Correlation is allowed; useful completion/progress and the remaining means still require an arithmetic bound. |
| [Transport dependency Gram presentation](transport-dependency-gram-compiler.md) | $`J=mr`$ labelled generators; dependency equations have at most $`J`$ entries and transport equations at most two. All pairwise copy intersections cost $`O(m^2r^2\,\mathrm{poly}(n))`$ | Actual bilinear descent and spanning-generator criterion are Lean-checked. Independent translated copies add no base-query values. Pairwise components give exact certified dependencies, but may miss joint relations. Effective base equations, actual target gain and total expected acquisition remain the tests. |
| [Public boundary endpoint compiler](boundary-gate-catalogue-controls.md) | $`O(qh^3)`$ schoolbook endpoint work and $`O(qh)`$ logical certificate storage for $`q\le13`$ pool scales; at most 60 raw descriptors | Next-bit arithmetic is Lean-checked; full loop and cost are ordinary. Independent controls passed 46 small outcomes and all four 2048/4096-bit catalogues, checking 88 complete wide derived-function maps. No field, Gram or factor-prefix acquisition is included. |
| [Pooled outside-kernel acquisition](prefix-amalgamation-joint-progress.md) | New supported dimension $`\dim(OW_1\cap OW_2)-\dim O(W_1\cap W_2)`$; Gaussian acquisition after faithful common coordinates | Actual matched lifts and the exact equality criterion are Lean-checked. Pooling before localization can succeed when separate kernels are zero. Coordinate acquisition and usefulness for the diagonal target remain charged; separate support containers do not bound the pooled space. |
| [Global atom transport and alternating coefficient test](global-transported-prefix-intersection.md) | $`O(mt)`$ leg generators, $`O(mt^2)`$ rows, $`L=\binom d2-\binom w2`$ residual coordinates; conservative elimination $`O((s+q)d^4)`$ for $`s`$ rows and $`q`$ targets | Unknown rectangles supply exact zero rows $`Q+\rho_aQ`$. Endpoint exchanges give $`m=O(t^2)`$ public scales. Basis-diagonal/root and readable-block corrections retain true constants. $`W=0`$ needs no gate Gram entries. The bounded literal oracle passed 39 prescribed outcomes; all twenty completed regular menus added no diagonal relation. Polynomial-width complete coordinates and a useful acquisition law remain open. |
| [Actual diagonal prefix quotient](diagonal-prefix-quotient.md) | $`t\le t_0+q=O(n)`$ obligations and total defect injection; active defect at most one between queries and two before the next answer after the first positive upper branch. Conditional expected acquisition $`O(nB(n))`$ under the paid-gain law | Exact coefficient refinement and finite ledger are Lean-checked; arithmetic partition, ranks and promise consequences are ordinary. All empty-window cuts and outside tensor components survive. Common-support localization can precede Gram costs; global rows require full intersection. The useful acquisition law remains to be proved. |
| [Boundary-directed carry pool](boundary-directed-carry-pool.md) and [aligned-prefix kernel](aligned-prefix-kernel.md) | Polynomial endpoint count/rank acquisition; a shared outside-kernel basis gives an exact coefficient-sum witness test. The first pool has at most thirteen scales for $`S\ge25`$ | Actual carry bands and finite localization/reproduction identities are Lean-checked. The specified unshifted catalogue has zero source localization for $`S\ge36`$; the [translation-period argument](boundary-pool-translation-period.md) also excludes its $`T_3`$ tier for $`S\ge96`$. Generic filter [controls](local-gate-support-filter-controls.md) completed 151 small and twelve wide outcomes, with eight full wide matrices and four caps at GF(16) points. No wide support-rank or actual-prefix gain is claimed. |
| [Low-slope support container for the public $`t_S`$ tier](low-slope-source-localization.md) | For $`S\ge512`$, at most 29 slopes below $`28S`$; an acquired container has $`\lvert U\rvert \le8+16\sum_{c\lt d}\lfloor(16cd-1)/K\rfloor`$, each determinant bound below 12,544 | Carry arithmetic and finite atom-support reduction are Lean-checked; container enumeration is ordinary and unimplemented. Only source atoms wholly covered by the container contribute to the atom-constant local menu. Direct divisibility checks on their points reproduce its diagonal information; broad rectangles use modular inverses. Global valued rows remain separate. Useful candidate coverage or a richer acquisition law is still needed. |
| [Base-five quarter and periodic family](base-five-quarter-prefix.md) | Two compact-mask calls per descriptor at $`z^2`$; $`O(Rh^3+Ph^2)`$ acquired pair arithmetic. Quarter prefix uses two descriptors plus coarse masks; periodic mixed pairs reduce to lower Gram values | Actual quarter arithmetic and square-sample cost are Lean-checked; group, root, multiscale and runtime realization are ordinary. No base-five numerical implementation yet. Literal sections, arbitrary deeper guards and base-three/base-five mixed pairs are not automatically acquired. |
| [Readable carry-orbit prefixes](carry-orbit-prefix-contraction.md) and [cached endpoint lifts](cached-orbit-prefix-readout.md) | At most four existing compact-mask requests per translated $`F_r`$, all at $`z^4`$; $`O(Rh^3+Ph^2)`$ arithmetic for $`R`$ acquired descriptors and $`P`$ pair readouts. An acquired $`t`$-feature basis has a fully readable $`t\times t`$ Gram block | Coherent lifts modulo $`2K`$ and unreduced pair-endpoint sums retain their phases. Cached descriptor/eager Gram acquisition has passed [small and 2048/4096-bit controls](gate-prefix-controls.md); large field evaluations were outside that protocol. Two coarse masks extend the mathematical family to the physical half-prefix and its multiplicative translates. General threshold acquisition remains open. |
| [Lazy readable-block contraction](gate-prefix-critical-path.md) | Whole-path mean bound $`\mathbb E A+O(h^3\mathbb E R+h^2\mathbb E P)`$; mean degrees $`a,r,p`$ give $`\max(a,r+3,p+2)`$ when $`h\le n`$. A readable $`t`$-dimensional block leaves $`d^2-t^2`$ residual coordinates | Lazy caching/block integration remains proposed. Correct every source-row RHS by its contracted value; all cache access, field/coordinate work, reductions, provenance, failed acquisitions and verification stay in $`A`$. Reacquisition is paid again. Correlation is allowed; a useful fixed $`N`$ acquisition/progress law is still required. |
| [Two correction blocks with one intervening multiplication](two-block-carry-amalgamation.md) | $`E_3^bT_sE_3^a`$ has a three-dimensional affine-band encoding, independent of the two block lengths. Output-prefix restrictions preserve that dimension; fixed $`(h,a,s,\alpha,p)`$ share one cone catalogue | Actual index multiplication, both gated paths, unique quotient witnesses and final output are Lean-checked. Ordinary polynomial acquisition is in modulus width $`h`$ and the other encoded inputs. Further separated blocks may add quotients. The generic three-band interface extends the current runner; denominator evaluations can vary between queries. |
| [Shared cyclic inverse](cyclic-gate-inverse-amalgamation.md) | $`g_h=e_hg_{h-1}(X^2)+\Omega_{\mathrm{even}}`$ gives an $`O(h)`$-node implicit inverse expression. Quotient-constant readouts at width $`\ell=O(\log h)`$ have polynomial acquisition and evaluation | Actual carry fold and inverse ring identities are Lean-checked; cyclic realization and costs are ordinary. Whole cyclic-coordinate gate polynomials are implicit inputs. General coefficient evaluation is a weighted inverse-square contraction whose cost remains open. |
| [Repeated canonical carry corrections](repeated-triple-carry.md) | A binary-depth $`E_3^m`$ has one affine descriptor acquired in $`O(h^2\log(h+1))`$ bit work plus depth-input reading; an $`L`$-node correction-only DAG compiles in $`O(Lh^2)`$ binary coefficient work. For $`R`$ supplied seeds, at most $`2hR`$ transformed masks contain the closure | Actual scale-three modular paths, sharp nilpotence and complementary canonical carry identities are Lean-checked. The normalizer is implemented. Compact raw-mask fingerprints use the existing Euclidean evaluator; transformed random points increase its expected cost by at most factor three. Seed acquisition, basis computation and readout remain charged. |
| [Mixed translations and corrections](mixed-triple-operator-algebra.md) | The whole algebra generated by $`T_3,E_3`$ acts as $`\mathrm{Mat}_{2^{h-2}}(\mathbb F_2)`$ on reflection pairs, requiring at least $`2^{2h-4}`$ dimensions for an explicit full basis | Ordinary algebraic proof; this is a bound on full closure, not on supplied expression DAGs, selected entries or factorization. Retain only reached expressions and their expected joint work. Cross-width lifts carry explicit phase data. |
| [Inverse-lift carry pairs](two-sheet-carry-composition.md) | Alternating inverse-lift correction words reduce to length at most two; for each supplied seed, both starting orientations use at most five function forms. A root row and its transpose share one carry predicate | Actual gated inverse-pair and transport identities Lean-checked; fixed-width carry interpretation retains the inverse modulo $`2K`$. Each raw-seed form has the single-carry lattice acquisition bound. This is a typed word and transpose normalization, not closure under arbitrary carry operators or a bound on all new seeds. |
| [Whole two-sheet scale words](two-sheet-carry-composition.md) | A word of $`m`$ bounded-width scales normalizes in $`O(m(k+1)^2)`$ bit work; one carry per leg and four correlated tensor blocks suffice for whole actions. Translated packet readout retains the earlier full/clipped bounds after normalization | Actual sheet and block composition/projection Lean-checked; modular cocycle and costs ordinary. Entire opposite-leg certificate transports form a usable subfamily. Interleaved section selection can produce carry products, so general recursive acquisition is not covered. |
| [Expected acquisition-credit descent](expected-dimension-credit.md) | If $`\mathbb E\sum I_t\le\theta\mathbb E\sum D_t+B`$ and full work obeys $`\mathbb E C\le A\mathbb E\sum D_t+C_0`$, then $`\mathbb E C\le A(\mathbb E[d_0^2]+B)/(1-\theta)+C_0`$ | $`I_t=2d_ta_t+a_t^2`$, $`D_t=2r_td_{t+1}+r_t^2`$, with actual dimension balance and $`\theta\lt 1`$. Finite weighted trace/cost implication Lean-checked. The arithmetic credit and work laws remain to be proved; correlations and rare large profiles are allowed. |
| [One single-scale carry fingerprint](single-carry-lattice-generating-function.md) | Polynomial acquisition/evaluation in supplied bit lengths and field degree, using a fixed three-dimensional lattice generating function and constant-order finite-field jets | Integer carry bands, lattice-equivalent half-unit padding, exposed corners and the complete supporting-normal characterization are Lean-checked. Bounded native acquisition and signed-term specialization are implemented. The acquired global GF relies on the pinned external algorithm, separately from local term checks. Repeated carries need a total size/dimension law; the bundled variable-inverse carry is outside this encoding. |
| [Explicit acquisition of the carry cones](single-carry-cone-acquisition.md) | Eight initial cones; $`O((1+\log J)^{\log_{3/2}3})`$ unimodular leaves for initial determinant index $`J`$, with polynomial bit work per node | Ordinary exact-LLL and signed-duality proof. Every split has at most three children with $`J'\le\sqrt2J^{2/3}`$; a fractional-column construction handles indices two through seven without enumeration. Encoded ray widths grow by a constant per level. The raw normal index is $`pK`$, distinct from the primal index $`K`$. The rational-apex lattice formula and two-apex translation are Lean-checked from compatible integer/rational coordinate equivalences; matrix acquisition and the global generating-function identity are separate. |
| [Shared cone catalogue for prefix queries](single-carry-cone-acquisition.md) | One acquisition $`A(b)`$, then $`O(D^2+(q+1)H((b+D)^2+D^3))`$ schoolbook work for $`q`$ queries and $`H`$ retained leaves at one nonzero field point | Ordinary shared construction: fixed $`\alpha,p,c,K`$ leave all eight normal cones unchanged as $`\beta,A,B,L,U`$ vary. Only rational vertices and integer numerator ceilings change. Leaf denominator jets are reused by index; this cross-query cache is not yet implemented. Exact values permit adaptive endpoints; identity inference from a reused random point needs its own error law. Higher-dimensional couplings and the number of new coefficient tuples remain charged. |
| [Complete and clipped root packets](root-lift-packet-implementation.md) | For a raw modular-interval seed at width $`h`$ and top width $`k`$, $`O(k+h^2)`$ bit work for a complete packet and $`O(k^2+h^2)`$ for an interval-clipped packet; at most four lower roots, with no enumeration of $`2^{k-h}`$ scales | Implemented exact supplied-packet readout. Local paired tensor lifts and finite coefficient transport are Lean-checked; multilevel packets and costs are ordinary proofs. Upper interval membership and seed evaluation are charged. General coefficient-table acquisition needs correlated carry images from the two-section lift. |
| [Half-turn closure and certificate descent](halfturn-root-certificate-lifting.md) | From a $`d`$-dimensional space $`E`$, adjoining $`qE`$ and descending the kernel gives dimension $`d-\dim(E\cap qE)\le d`$. Without other acquisitions, at most $`k`$ descents form $`O(kd_0^2)`$ mixed incidences; gross acquisition $`S`$ gives $`2\sum_t r_td_{t+1}\le S^2`$ | Requires acquired lower root-row coefficient certificates with retained preimages and actual top constants. The full lower kernel is shared across all outputs. Dimension/credit accounting is Lean-checked; lifting and function-space dimension are ordinary proofs. Compact lower representations, new scale/seed acquisition and repeated work remain charged. |
| [Persistent tensor coefficients](persistent-prefix-tensor-cost.md) | Nested basis and row sets acquire exactly $`e_Td_T^2-e_0d_0^2`$ distinct new coefficient positions along the whole path | Actual finite-set split and telescope Lean-checked. Stable coordinates permit zero extension; repeated elimination, rewrites, failed proposals and provenance remain separately charged. Expected cost uses their joint law, not products of marginal means. |
| [One probe for semantic adaptive prefixes](shared-probe-prefix-coupling.md) | For ideal visited-union rank $`d`$, failure is less than $`2^{d+k-D}`$; a public rank budget $`b\ge d`$ permits $`D\ge b+k+\lambda`$ | Actual oracle-path coupling and absorbing-abort version Lean-checked; the polynomial root bound is ordinary. Fix non-probe randomness, semantic decisions and the common field before sampling. No union over unvisited prefixes; acquisition and guard losses are still charged. The current feature prototype uses a fixed catalogue. |
| [Compact principal-subgroup norms](principal-subgroup-mask-norms.md) | All nontrivial principal-subgroup sums of $`R`$ supplied masks use $`O(Rk)`$ compact descriptors and $`O(Rk^2)`$ bit work/storage. They give at most $`R^2(k-2)`$ balance rows and $`R^2(k-2)^2`$ double-norm zero rows | The predicate compiler is an ordinary exact proof; actual finite one-leg transfer is Lean-checked. Exponentially many translates are aggregated without listing them. Evaluation and elimination remain charged; improvement of the useful radius or target defect is not yet proved. |
| [Input-width upper-child prefix schedule](fixed-width-factor-prefix-rows.md) | At most $`\lceil\log_2(\lfloor\sqrt N\rfloor-1)\rceil`$ parity queries; each is one tightened rectangle at modulus $`2^n`$. Initial promise uses $`O(n)`$ annular terms; conservative full bookkeeping uses $`O(n^2)`$ records | Actual upper-child, floor/ceiling and modular-to-integer equivalences are Lean-checked. Applies to every distinct odd semiprime, without balanced factors. Acquiring a rectangle parity is still required; earlier fixed experiments retain their original recipes. |
| [Full augmentation-ideal root quotient](two-generator-root-deficiency.md) | Full four-scale root span has codimension exactly one on even-augmentation masks. Its target coordinate costs polynomial residue-class counting; one known four-point row completes the full span | Ordinary ideal/exterior-square proof; annihilator and determinant mechanism Lean-checked. Arbitrary masks first receive exact singleton corrections. A finite acquired pool can still have larger defect, and a short root-row expression for the corrected target remains to be acquired. Two generators for other ideals do not imply constant defect. |
| [All pivot pairs in one radius pool](bounded-radius-shared-root-pool.md) | $`K\le1+R(2L+3)^3`$ shared features and $`J\le4g(g+1)/2`$ root rows, with $`g\le1+R(2L+1)^3`$; polynomial total acquisition in numerical $`L,R,k`$ and supplied target/premise sizes | Exact pooled span equals the sum of all at-most-two-pivot root spans; its quadratic-span core is Lean-checked. Here $`R`$ counts original masks and $`L`$ is the numerical radius. Shared evaluation uses the exact mean-cost theorem; elimination and provenance remain charged. Additional known rows can be transported with unchanged values; that finite-sum identity is Lean-checked. A useful radius bound remains an arithmetic target. |
| [Conditional mean least useful radius](bounded-radius-shared-root-pool.md#6-the-useful-radius-need-not-be-acquired-or-recognized) | If $`\Pr(G)=\rho`$ and $`\mathbb E[L_{\ast}+1\mid G]\le A`$, build radius $`B-1`$ for $`B=\lceil2A\rceil`$ to retain useful mass at least $`\rho/2`$; complete verified factor trials have expected work at most $`2Q(n,B)/(\rho(1-\zeta))`$ | $`L_{\ast}`$ is the analytical least readable radius; it is not an oracle. $`G`$ is defined before the fresh probe under the actual capped acquisition law. $`Q`$ bounds the entire capped trial and preserves useful short paths; $`\zeta`$ budgets all relevant fingerprint errors. Only the first radius moment is needed, even when uncapped work needs a higher moment. The general arithmetic bounds on $`A,\rho,Q`$ remain unproved. |
| Proper-factor prefix-parity reduction | $`Q_N=\lfloor\log_2(\mathrm{isqrt}N+1)\rfloor+1\le\lfloor n/2\rfloor+1`$ queries; total $`Q_N\cdot T(n)+\mathrm{poly}(n)`$ **bit work** | Requires one uniform exact evaluator for every promised $`N`$ and queried prefix, including acquisition costs. The reduction is available; this evaluator is not. |
| Public length-class readout with at most two pins | With $`h=\lceil n/2\rceil`$, symmetry gives $`Q=h+k-3\le2h-5`$ for balanced factors, or $`Q=h+b-4\le h+n-5`$ for unequal factor lengths $`a\lt b`$; total $`O(nT(n))`$ | Under the distinct odd-semiprime promise and completed exact queries. Public nonsquare checking certifies the balanced unpinned parity without a query. Pinned answers must still be acquired. The prototype has separate input/query/work caps. |
| One bilinear column $`\sum_{i=1}^m a_i b_i=c`$, with fixed unary pins | $`O(m)`$ recurrence updates by bounded local counts; $`O(m)`$-bit accumulators; conservative $`O(m^2)`$ **bit work** | Exact even/odd convolution counts this one constraint; the unpinned column has pointwise linear-syndrome rank $`2m`$. Other columns and outgoing-carry constraints are not included. |
| Affine-supported quadratic-phase sums | Polynomial single-term operations; a join processes all $`R_1R_2`$ products. For the Boolean factor-consuming source, numerator magnitude needs at most $`I+V+1`$ bits and denominator divides $`2^I`$ | Exact capped compiler and independent replay are now available. The precision bound is an ordinary proof; polynomial total processed terms and required pinned responses remain the arithmetic target. |
| Rank-two quadratic source as affine pieces | Two disjoint affine terms per nonaffine source equation; polynomial certified conversion; each surviving positive coefficient needs at most $`e+1`$ bits after summing $`e`$ variables | Indicator identity Lean-checked; extraction and multiplicity proof ordinary. The positive compiler and independent comparison are implemented; fewer terms are not guaranteed. |
| Cancellative affine parity compiler | One-bit retained weights; duplicate XOR and free-bit cancellation; all joins still charge their term products | Implemented with disjoint and overlapping source choices. Local identities Lean-checked. Complete factor trials include all adaptive queries; no polynomial total-list bound is supplied. |
| Cubic carry-state source | $`V=I=\alpha\beta`$ before three pins; degree at most three; at most12 raw monomial occurrences or four disjoint affine pieces per row; $`O(\alpha\beta\log(\alpha\beta))`$ sparse descriptor bits | Sparse builder and transported four-piece parity compiler implemented. Parsimony and transport have ordinary proofs and independent checks; Lean checks the local split and telescope. Total contraction growth remains unbounded by these results. |
| Witness transport and cubic affine preprocessing | Polynomial certificate work; coarse $`\widetilde O(IV^8)`$ bit bound for expanded-row substitution with deterministic normalization; recomputing original sparse rows would give $`\widetilde O(IV^5)`$ for $`I\ge V`$ | The latter is an implementation alternative. These bounds do not include the uncontrolled number of subsequent affine-term products. |
| Global affine restriction of a current parity factor | No term branching; at most $`V`$ removed pivots. Updated-term work $`\widetilde O((V+1)^3\sum_s(T_s+1))`$, with scans and joins additionally charged | Implemented in the witnessed carry-state compiler. The supplied tuple-substitution identity is Lean-checked. Equations describe the current parity message; unrelated pin queries cannot reuse them without an observable invariant. |
| Readout from one complete factor-boundary XOR list of $`T`$ affine terms | Two passes over at most $`4T`$ term points; conservative $`O(Tn^2)`$ bit work given canonical supports and an affine reconstruction, or $`O(Tn^3)`$ including Gaussian acquisition from basis-sized systems | Dimension greater than two contributes zero to all required moments; the three-free-bit core is Lean-checked. All private elimination and final boundary joins must be acquired first. Protected compiler and two-pass reader are implemented and independently checked. Scalar agreement alone is not their correctness criterion. |
| Conditional strict-step construction | At most $`V+I`$ strict potential decreases; expected contraction work at most $`(V+I)B(n)/\eta(n)`$ | Requires uniform conditional mean attempt work $`B`$, probability at least $`\eta`$ of installing a strict step within a polynomial state budget, and exact rollback on failure. No such general arithmetic progress law is established yet. |
| Gaussian certificate for deleting one affine contribution | $`\widetilde O((T+1)(V+1)^3)`$ per candidate, or $`\widetilde O((T+1)^2(V+1)^3)`$ per full scan | If dimension $`d`$ exceeds a certified remaining-product degree bound by more than two, all required moments vanish. The general monomial cancellation is Lean-checked; this earlier-deletion compiler rule is not yet implemented. Repeated scans remain charged. |
| Finite candidate search under total-piece budget $`K`$ | At most $`I(I-1)/2+V+I`$ candidates per state and $`V+I`$ installed steps; $`O(K^2)`$ join scratch. A deterministic implementation gives coarse $`\widetilde O(n^{2c+14})`$ contraction work for $`V,I=O(n^2)`$ and $`K=n^c`$, plus source/preprocessing | Conditional on every reached nonterminal state admitting a budget-preserving move. A pair join may be followed by nonexpanding affine/leaf cleanup. This is a proposed catalogue algorithm and structural theorem target, not the current Python meter's bound. |
| Supplied common linearizing span of rank $`r`$ | $`O(2^r\,\mathrm{poly}(I,V))`$ bit work, including pinned counts | Every rank-two polar plane must meet the supplied span. Public acquisition of logarithmic rank is sufficient; raw partial-product gates alone force rank at least $`\min(\alpha,\beta)`$ before arithmetic simplification. |
| Equal-weight parallel affine merging | Each merge replaces two distinct supports by one of rank one less. For $`T\ge1`$ nonzero input terms, at most $`T-1`$ reductions, with polynomial descriptor work per reduction | Implemented exact streaming policy; no minimum-size guarantee. All incoming products remain charged. The coordinate identity is Lean-checked. |
| Common-hull affine XOR compression | One Gaussian test costs $`\widetilde O((V+1)^3)`$; a deterministic exhausted streaming pass on $`T_0`$ terms costs $`\widetilde O((T_0+1)^2(V+1)^3)`$ | If both supports have relative codimension at most one in their common affine hull, their XOR is one affine support or zero. The indicator identity is Lean-checked. The stronger normalizer is implemented and independently checked. The pair criterion is complete, but greedy exhaustion does not minimize a whole list; all failed tests remain charged. |
| Exact partner signatures at equation rank at most $`r_0`$ | $`2^{r_0}`$ keys per term; $`\widetilde O((T_0+1)2^{r_0}(V+1)^2)`$ for a pass on canonical inputs, with generated-index logarithms charged | Complete exact index from self and all hyperplanes. Rank never increases under merging. It is polynomial in supplied $`T_0,V`$ for $`r_0=O(\log V)`$; canonical kernel generators are Lean-checked. The hybrid index is implemented with a fixed low-rank threshold and a complete charged fallback. Unrestricted ranks still give exponentially many keys; Python key-work proxies do not assert a worst-case balanced-dictionary cost. |
| Deterministic common equations of an acquired XOR list | $`O(T(V+1)^3)`$ for successive equation-space intersections | Every term lies in the acquired common core, so its equations can be imposed globally without branching. The supplied-support identity with arbitrary observables is Lean-checked. Multi-term core extraction is a next compiler operation. |
| Randomized actual-support hull from rank spread $`\Delta`$ | $`\widetilde O(T(T+1)2^\Delta(V+1)^3\log((V+2)/\delta))`$ expected bit work, error at most $`\delta`$ | Uniform term/point sampling hits a nonzero XOR with probability at least $`1/(T2^\Delta)`$; points outside an incomplete hull have probability at least $`1/(2T2^\Delta)`$. Polynomial in supplied $`T,V`$ for logarithmic spread, regardless of absolute rank. Ordinary proof and exact finite probability controls; not yet an implemented hull sampler or arithmetic growth bound. |
| Tensor profile $`\Phi=\sum_i2^{R-r_i}`$, $`R=\max_i r_i`$ | $`T\le\Phi`$, $`2^\Delta\le\Phi`$; joins satisfy $`\Phi_C\le2^\omega\Phi_A\Phi_B`$ | Exact affine XOR compression and raw private parity projection do not increase the profile. The supplied-rank cardinality, rank-drop and join inequalities are Lean-checked. Interface variation $`\omega`$ is bounded by acquired trace ranks and their common core; small $`\omega`$ alone does not prevent repeated multiplicative growth. |
| Actual-support hull sampled by support size | $`\widetilde O((T+1)\Phi(V+1)^3\log((V+2)/\delta))`$ expected bit work, error at most $`\delta`$ | Uniform sampling from the tagged support union gives hit probability at least $`1/\Phi`$ and proper-hull escape at least $`1/(2\Phi)`$. Ordinary proof and finite exact controls; the weighted sampler is not yet integrated. |
| Public balanced tensor tree with acquired profile recurrence | Polynomial total work if bounded source profiles and $`\Phi_{\rm out}\le C(\Phi_A+\Phi_B)`$ hold for a constant $`C`$ at every node | Height $`O(\log I)`$ gives polynomial profiles; $`T\le\Phi`$ then bounds explicit join and normalization work. This is a sufficient conditional theorem for an actual public contraction. A corresponding conditional mean recurrence also suffices: cap profiles at twice the node count times their expectation bound, use a union of Markov bounds, and restart. All node acquisition costs must be polynomial under the cap. Establishing such a recurrence on the carry system remains the structural target. |
| Implemented balanced carry tree | Explicit node work is polynomial in supplied child-list lengths and variable count; all interfaces, plans and snapshots are charged | Incidence is acquired after preprocessing from actual affine pieces; first/last-occurrence LCA ownership sums each private variable once. Both term-count and profile ratios are recorded without assuming a growth law. Source-order reversal has different semantics from the former private-variable order. |
| Conditional mean acquired term count | Polynomial expected full-trial work if $`\mathbb E[T_{\rm out}\mid\text{history}]\le C(T_A+T_B)`$ with bounded leaves, constant $`C`$, logarithmic tree height, and polynomial node acquisition | Markov caps and fresh restarts give the expected-time reduction without independence of node sizes. The deterministic annotated-tree theorem is Lean-checked; the arithmetic conditional mean premise remains open. This condition does not require polynomial $`\Phi`$. |
| Exact carry-prefix comparator family | $`k+1`$ disjoint affine pieces; an $`O(k)`$ three-state tensor description; $`O(k^2)`$ bit work for exact support unranking | An isolated fixed-digit carry marginal is $`[v\ge u]`$. Its minimum affine profile is $`2^k+1`$, yet its support sampler has affine-hull escape at least $`1/4`$. Carry equivalence and arbitrary-length prefix/tensor identities are Lean-checked; profile and probability proofs are ordinary. Couplings to unconsumed constraints must be retained. |
| Closed comparator-chain amalgamation over F2 | A $`k`$-bit label and a two-state tensor; $`O(k)`$ bit work per exact join, $`O(kℓ)`$ for a supplied ℓ-block chain | $`H_aH_b=H_{(a+b+1)\bmod 2^k}`$, where $`H_a(u,w)=[u\le w][(w-u)\mathbin{\&}a=0]`$. The nilpotent-shift proof is ordinary mathematics; typed descriptor operations and independent matrix controls are implemented. Internal words must have no outside incidence; generic block recognition is separate. |
| Supplied two-terminal series-parallel comparator network | $`O(kI)`$ label bit work for $`I`$ edges, plus decomposition metadata; the output retains two states | Series composition adds labels plus one modulo $`2^k`$; parallel composition takes bitwise OR. The supplied decomposition certifies disjoint private interiors. The coordinate parallel identity is Lean-checked; full network closure is an ordinary induction with implemented controls. |
| Comparator chain with $`h`$ queried internal words | Bond dimension $`2^{h+1}`$; $`O(k(h+1)4^{h+1})`$ Boolean acquisition work, plus index/length arithmetic | Two unary pins require at most eight states. Exact ordinary finite-sum proof retains endpoint bits and all pins; the stacked-tensor implementation remains pending. |
| Guarded carry modular-permutation blocks | A public r-digit descriptor; $`O(r\alpha)`$ bit work for direct evaluation on a supplied $`\alpha`$-bit multiplicand/state | Exact natural-count series law $`(r,v),(s,w)\mapsto(r+s,v+2^r w)`$; global range guards follow from the full initial state. Ordinary proof and finite controls. Shared multiplicand and all outside pins stay retained; the sum over unknown multiplicands is not evaluated by this descriptor. |
| Masked finite permutation graph | Exact series pullback retains $`w(x)z(f(x))`$; parallel composition retains the destination-equality condition | Lean checks the finite sum, shared parameters and affine-unit label order. It does not supply a cheap representation of arbitrary pulled-back masks. |
| Supplied-modulus affine interval / two carry-position masks | Two Euclidean floor sums; conservative $`O(B^3)`$ bit work including bounded label acquisition | Exact natural counts, with no state enumeration. Here $`B`$ bounds the relevant label/word width and integer bit lengths. The modulus/multiplicand is supplied; arbitrary extra mask positions are outside this class. |
| Free-incoming prefix pool over unknown $`a=A+di`$ | Exact count in $`O(B^3)`$; general full-range unranking in $`O(B^4)`$ | Selector interval becomes a difference of ceiling endpoints, summed by two floor sums. Initial carry zero and the final product endpoint are not imposed. Lean checks the local interval cardinality, while the Euclidean algorithm and total bound have ordinary proofs. |
| Rounded-quadratic pool unranking | $`O(1+\log\min\{s,2H+1\})`$ count queries, $`H=\lceil s2^r/(wA)\rceil`$; $`O(B^3)`$ for $`w/2^r=\Omega(1)`$ and $`s=O(A)`$ | The rounding bound gives an acquired candidate-index interval, including an integer square root. Here $`s`$ counts progression indices and $`w`$ is the selector-window length. Implemented separately from the frozen full-range method; no tuned window. |
| Initial-zero carry with fixed selector prefix | $`O((h+1)W^3)`$ conservative acquisition for $`h`$ masks and word width $`W`$, plus index work; $`O(W^2)`$ normalized count/unranking | All earlier carries are affine in one progression parameter. State intervals, state low prefixes and arbitrary factor bit pins reduce to one interval/congruence and digit restrictions. The supplied affine state identity is Lean-checked; acquisition and the digit algorithm have ordinary proofs and exact controls. Summing all unfixed selector prefixes is separate. |
| Nonwrapping inverse-interval parity | $`O(n)`$ queries suffice for semiprime recovery; each query has $`O(n)`$ bits | Counts odd $`a`$ in $`I`$ with $`(Na^{-1}\bmod2^m)`$ in $`J`$, where product bounds exclude wraparound. The reduction is proved; a polynomial-cost evaluator for this coupled variable-inverse count remains the target. |
| Acquired inverse charts for two arbitrary intervals | $`O(B^2+(L+1)m^3)`$ bit work, $`L=\min(2^{\lceil m/2\rceil-1},\#\text{odd }I,\#\text{odd }J)`$ | Complete capped natural-count algorithm, including chart acquisition, product pruning, inverse lifting and affine floor sums. The specified policy attains its exponential chart bound on a full-count family. The semiprime readout has an $`O(2^{n/2}\mathrm{poly}(n))`$ bound. Square-zero inverse algebra is Lean-checked; the algorithmic bound is ordinary. |
| Scaled-mask inverse parity, target $`uS`$ | $`O(m^2)`$ arithmetic plus acquisition of $`S`$ and at most four membership queries for m-bit parameters | An involution cancels nonfixed pairs, leaving square roots of $`u^{-1}N`$ in $`S`$ modulo $`2^m`$. Finite parity identity Lean-checked; root acquisition implemented and ordinarily proved. Arbitrary unrelated interval masks require a further acquired decomposition. |
| Interval masks with acquired mismatch $`D(u)`$ | $`O((D(u)+1)m^4)`$ bit work; the size $`D(u)=\lvert I\triangle u^{-1}J\rvert`$ is acquired before enumeration | Exact root term plus two boundary corrections, implemented with floor-sum prefix counts and unranking. Finite peeling and the boundary injection are Lean-checked. Nearidentical large masks are tractable; disjoint positive nonwrapping intervals have $`D(u)\ge\min(\lvert I\rvert ,\lvert J\rvert )`$ when both cardinalities are at least two. |
| Nonwrapping modular-scale mask | One primitive odd ray; polynomial acquisition from one floor-sum-unranked point | Bounded cross-products are equal as integers; gcd gives $`(a,b)=(rt,st)`$. Cross-product, primitive parameter and unit-cancellation converse are Lean-checked. Full first-point acquisition and its cost are ordinary proofs. |
| Acquired dyadic inverse-parity decomposition | $`O(m)`$ root/residual obligations and $`O(m^2)`$ descriptor work; total chart evaluation bounded by $`O(B^2+m^3+\sum_j(L_j+1)m_j^3)`$ | Implemented exact XOR decomposition; residual counts are explicit obligations. Half-turn mask algebra is Lean-checked; dyadic arithmetic and endpoint acquisition bound are ordinary. A small number of obligations does not bound their summed cost. |
| Exact all-origin dyadic score profiles | $`O(1)`$ integer affine cells per level; conservative $`O(m^3)`$ bit work and $`O(m^2)`$ stored bits for all levels | Acquired symbolically for the four affine scales after translating residuals back. Only empty/full ancestor stops are used. The endpoint proof and implementation are separate from the Lean mask identities. Profiles encode the specified geometric score, not actual residual running time. |
| Numerical-budget low-prefix pools | $`O(cd^2(K+1)^2)`$ recurrence states; $`O(c^2d^2(K+1)^3B_p)`$ bit work up to deterministic index factors, plus $`O(cd(K+1)(L+d+\log(K+1)+1)^2)`$ preparation | Exact count/rank/unrank from supplied nonnegative piecewise-affine costs and hard masks. Unranking scans $`O(cd(K+1))`$ intervals once needed states are acquired; missing states and new rank endpoints are charged. Polynomial in numerical $`K`$, not $`\log K`$. Finite recurrence identities are Lean-checked; endpoint closure and implementation bounds are ordinary proofs. |
| Rare admitted seed acquisition | Count the pool and unrank zero; exact uniform rank sampling has fewer than two proposals in expectation | Removes an inverse-density penalty when the acquired low-budget pool is nonempty. It does not establish existence of a cheap arithmetic origin. Cost-profile construction, pool preparation and all later residual evaluation remain charged. |
| All-origin lower bound for the current additive residual score | For nested odd masks $`I\subseteq J\subset[0,2^m/4)`$ with $`a=\#I`$, $`b=\#(J\setminus I)`$ and $`a\le2^{\lceil m/2\rceil-1}`$, every origin has $`\Lambda\ge\min(a,b)`$ | The initial factor boxes have $`\min(a,b)=\Theta(\sqrt N)`$. No distribution over origins makes this proxy polynomial on that family. The finite Cartesian inequality is Lean-checked; the geometric application is ordinary. This is not a lower bound on actual chart work, joint contraction or arbitrary factorization. |
| [Restricted shared inverse-residual normalization](shared-residual-acquisition-bound.md) | At most $`5(R_0+P_0)`$ events; at most $`C+m`$ intervals per acquired mask; polynomial total bit work and certificate storage in supplied sizes and original integer widths | Implemented product exclusion, one tightening per width, strict modulus reduction, duplicate XOR and complementary-lift fusion with separate output vectors. Lift fusion and numerical structural progress are Lean-checked; the full acquisition bound is an ordinary proof. No dyadic expansion or arbitrary mask grouping; retained inverse queries are not evaluated by this stage. |
| [Active endpoint-grid partial-mask fusion](shared-endpoint-grid-implementation.md) | $`G\le m(E_A+1)(E_B+1)`$ cells; at most $`J+4G`$ rectangle updates and $`2G`$ terminal records, where $`J`$ counts input interval pairs; polynomial acquisition with all updates and indexing charged | Implemented for a coherent fixed $`N`$, two-phase family, preserving output vectors. Current/higher-width endpoints and inherited projections suffice. Partial-mask congruence and output identities are Lean-checked; compiler closure/cost have ordinary proofs and independent replay controls. New quotient cuts are excluded. The terminal inverse counts remain unevaluated by this stage. |
| [One post-grid product pass and two mask passes](post-grid-product-pass.md) | $`\lceil R/128\rceil`$ restricted-normalizer calls, followed by two polynomial endpoint sweeps/groupings; neither grouping increases record or interval-piece count | Exact fixed composition, preserving each output vector. All calls, resource exits, serialization and retained root obligations are charged. Complete acquisition does not evaluate retained inverse queries; fewer records need not lower their evaluation bound. |
| [Sparse readout of the fixed grid equation menu](lift-orbit-linear-readout.md) | $`O(G+J)`$ rectangle updates and $`O(G)`$ cell visits; conservative $`\widetilde O((G+J+1)(m+q+1)^2+m^4)`$ bit work plus input reading | Implemented and independently replayed. Complete parameterization for transposition, half-turn transport, rows/columns, diagonal roots, span zeros and complementary lifts; local two-lift algebra Lean-checked. Outputs are determined exactly when all their formal free coefficients vanish. Remaining actual inverse queries are retained explicitly. |
| [Sparse negation and reflected-root extension](negation-orbit-sparse-readout.md) | $`O(G+J)`$ updates and $`O(G)`$ cell visits; the baseline conservative bit bound is preserved, replacing dense $`O(G^3)`$ elimination | Implemented; independent small original-matrix checks and both declared large certificate replays pass. Opposite reflected exclusions force singleton-by-at-most-two-point rectangles; their lower zero rows are already implied. Self-reflected pairs use roots; each unexcluded two-member reflection orbit contributes one independent bit. Involutive covariance, local two-lift algebra and the supplied-width small-rectangle core are Lean-checked. |
| [Complete single-interval scale classification](interval-scale-classification.md) | Four endpoint tests for nondegenerate cyclic intervals; one modular inverse for singleton or co-singleton masks | Every nondegenerate exact scale belongs to $`1,-1,1+2^{k-1},2^{k-1}-1`$ modulo $`2^k`$. Ordinary overlap proof; empty/full and unequal-size cases are explicit. |
| [Odd-cardinality union alignment by products](odd-mask-product-alignment.md) | $`O((r+1)k^4)`$ schoolbook work for succinct modular products, then $`O(r_A r_B k^3)`$ for exact candidate verification | If $`L=\lvert A\rvert`$ is odd, the sole possible scale is $`(\prod B/\prod A)^{L^{-1}\bmod2^{k-1}}`$. The decoder and uniqueness are Lean-checked; truncated $`2`$-adic logarithms, precision and acquisition bounds have ordinary proofs. |
| [All interval-union alignments by boundary collisions](boundary-collision-alignment.md) | For $`t\le4(r_A+r_B)`$ signed terms, $`O((t+1)^3(k+1)^3)`$ bit work and $`O((t+1)^2(k+1)^2)`$ stored bits | Ordinary constructive proof for every cardinality: integer mixed differences, affine exponent collisions and a low-bit trie acquire every exact scale as disjoint residue classes. Counting, ranking, unranking and uniform accepted-scale sampling are polynomial. No inverse-density search is needed; existence and usefulness of aligned pieces in arbitrary prefix queries remain separate. |
| [Faster alignment from one boundary anchor](boundary-anchor-alignment.md) | At most $`2(r_A+r_B)`$ candidates; $`O((r_A+r_B+1)^2(k+1)^2)`$ schoolbook bit work and $`O((r_A+r_B+1)(k+1))`$ working bits | Implemented and independently checked; the integer kernel and finite candidate-cover core are Lean-checked. One positive target boundary must meet a negative term, whose slope is two or odd. Exact sparse integer cancellation verifies each candidate. Empty/full and unequal-cardinality cases are direct. This improves the general collision-trie acquisition; it does not assume the queried masks align. |
| [Weighted reflection readout on a shared mask basis](whole-mask-low-rank-readout.md) | $`O(ERd+qRd^2)`$ binary field operations, $`d\le\min(E,4R)`$; at most eight root candidates shared across outputs, with endpoint/root/index bit costs additionally charged | If the symmetrized weight $`Q(a,b)+Q(b,a)`$ is reflection invariant, two diagonal root sums give the exact upper readout. The finite weighted identity is Lean-checked. A shared basis tests every output without an $`E^2`$ grid; its acquisition bound and arithmetic instantiation have ordinary proofs. All lower terms and unsuccessful tests remain charged. |
| [Every cell-union scale relation](cell-union-alignment-closure.md) | At most $`4E^2`$ raw scales for $`2^E`$ masks; $`O(E^4(k+1)^3)`$ graph-acquisition bit work and $`O(E^4)`$ raw row incidences; coarse elimination $`O(E^8+qE^4)`$ binary operations | Implemented complete-span construction, independently checked on small exact oracles and twelve declared 2048/4096-bit modular controls. Bipartite components encode all aligned unions; component root rows and pairwise cross rows generate their full span. Provenance and index costs are additional. This closes acquisition of the specified finite menu, not its completeness for factor-prefix counts. |
| [Exact random compression of the alignment equations](randomized-sparse-alignment-elimination.md) | Expected elimination $`O(E^6+qE^4)`$ binary operations, plus the same one-time graph/root acquisition; fewer than $`4/3`$ sketches in expectation | Exact kernel acceptance with supplied spanning columns is Lean-checked; acquisition, probability and cost have ordinary proofs. Random combinations preserve the full augmented row space with probability greater than $`3/4`$; the kernel check rejects every failed sketch. Sparse accumulation and shared provenance are essential; expanded certificates would forfeit the bound. |
| [Uniform dyadic partition specialization](uniform-dyadic-alignment-collapse.md) | For $`E=2^s`$ and $`k\ge\max(2s,s+2)`$, only four scales generate the full alignment span | Ordinary exact graph and row-span proof. Other catalogue scales have half-turn-invariant component masks, so their rows are already implied. Nonuniform endpoints can acquire different alignments; their independent information requires a span test. |
| [A scale-three relation outside the four-scale span](cell-union-new-information.md) | At most seven cells and five source-prefix queries, at every width $`k\ge5`$; constant-many $`O(k)`$-bit endpoint operations and at most four roots | An explicit eight-point witness annihilates every four-scale alignment row but pairs to one with the matched three-band rectangle, on every refinement. The finite orbit cancellation/span obstruction and interval inequalities are Lean-checked. One new linear combination is determined; separation from the earlier compiler's additional product/lift equations is not asserted. |
| [Exact compact modular-mask evaluation](modular-mask-generating-functions.md) | $`O(k^4D^2+D^3)`$ worst-case bit work per supplied descriptor, plus shared $`O(D^2)`$ explicit binary-field construction; nonsingular evaluation needs $`O(k^2)`$ field operations | Implemented and independently checked on the declared small suite. Ordinary Euclidean recurrence, primitive denominator exponents and exact truncated-series evaluation cover singular points without rejection. The actual weighted-floor recurrence is Lean-checked. No interval-band expansion; non-field parameters have $`O(k)`$ bits and the field has degree $`D`$. This evaluates a mask generating polynomial, not its inverse-kernel count. |
| [Expected exact compact-mask evaluation](compact-mask-expected-evaluation.md) | $`O(k^2D^2+D^3)`$ expected arithmetic bit work when $`D\ge\max(2,k+3\lceil\log_2(k+1)\rceil+\eta)`$; $`K`$ masks at the same uniform point cost $`O(K(k^2D^2+D^3))`$ in expectation, plus setup and external costs | Actual div/mod denominator invariant is Lean-checked. Every possible denominator exponent is between one and the mask modulus $`m`$, giving fallback probability at most $`(2\kappa+1)m/2^D`$, where $`\kappa=\max(1,\mathrm{bitlength}(m))`$. Exact fallback preserves all field points. No independence between masks is required; families must be fixed before the fresh point. Fixed control points are not evidence for this probability theorem. |
| [One compact feature basis across dyadic widths](shared-width-mask-tensor-readout.md) | For $`K\le(C+1)R`$, $`J\le CR(R+1)/2`$, $`d\le K`$: $`K A(k,D)+O(DK^2+(J+T)d^2+(J+q)d^4)`$ coefficient/acquisition bit work, plus descriptor/root acquisition and shared provenance; $`D`$ is the least power of two at least $`\max(2,K+k+\eta)`$ | Ordinary construction acquires the complete root-relation span for $`R`$ supplied features and $`C`$ supplied scales, with error below $`2^{-\eta}`$; $`A`$ is the preceding evaluator bound and $`T`$ counts explicitly supplied target products. Literal source embedding preserves lower-width counts. All linear algebra is binary. Polynomial work is in the acquired catalogue sizes; arithmetic target membership and their successful-path size law remain the next theorem. |
| [Complete readout on an invariant cyclic feature space](cyclic-feature-root-completeness.md) | Given valid $`d`$-dimensional action coordinates, $`O(d^3)`$ binary work tests cyclicity and acquires a labeled orbit basis; at most $`d(d+1)/2`$ derived root targets give readout in $`\widetilde O(d^3+d^2\mathrm{poly}(k)+Td^2)`$, for $`T`$ scalar target-term/output incidences | Full four-scale root span is equivalent to cyclicity. The faster orbit-basis method permits derived scales, avoiding the coarse $`O(d^6)`$ fixed-menu elimination. The bilinear core and actual two-scaled-set root identity are Lean-checked; basis/action acquisition and input/output costs remain explicit. Odd-cardinality masks force full regular orbit closure, but a common-singleton correction removes odd augmentation in polynomial work; evenness alone gives no small-closure bound. |
| [Uniform scaled root-block capture](uniform-scale-root-blocks.md) | Exactly $`C`$ eligible scales per fixed solution edge; expected enclosed-edge count $`C^2/\lvert G\rvert`$. For $`C=1`$, hit probability $`1/\lvert G\rvert`$ and expected uniform draws $`\lvert G\rvert`$ | Actual bijections, cardinalities, rational ratios and root-block parity Lean-checked. Applies to $`D_c=A\cap c^{-1}B`$ in a finite commutative group. For odd units modulo $`2^m`$, $`\lvert G\rvert =2^{m-1}`$. This scopes the uniform-scale candidate; targeted acquisition and complete remaining-expression costs are separate. |
| Certified local prefix retries and joint expected work | $`\sum_{x\in P_N}\mu_x/s_x`$ for fixed reset laws on the reached path; $`qB/\eta`$ is one sufficient uniform conditional bound | The target is polynomial expected total work for each fixed $`N`$, not a bound on every seed or unused prefix. Shared-state reuse may instead be analyzed directly through its complete expected ledger. Failed attempts and verification are charged; cost and completion within an attempt may be correlated. Finite weighted retry algebra is Lean-checked; the needed general arithmetic bound remains open. |
| [Three-origin acquisition of a readable block](translated-source-phase-geometry.md) | Polynomial acquisition/readout for the stated nested interval family at every $`d=2^r\ge4`$, choosing one origin in each public window; three uniform ambient draws acquire the block with probability at least $`21/256`$ | Ordinary source-window and scaled-mask proof, with the independent categorical overlap law Lean-checked. The block's projected parity uses at most four modular roots; fixed physical origins $`0,6d,2d`$ reduce all residuals at the selected width to $`[N\equiv1\pmod8]`$. $`N`$ may be any odd integer. Remaining pieces of the complete prefix expression are retained. The probability concerns this block, not full-prefix readout or a general factoring rate. |
| [First moment of actual visited sizes](expected-visited-contraction.md) | If $`S_N=\sum_{v\text{ visited}}(1+\Phi_v)`$ and $`\mathbb E[S_N]\le P(n)`$, then $`B=\lceil2P(n)\rceil`$ retains at least half the exact executions; polynomial capped-attempt work $`Q(n,B)`$ gives expected work at most $`2Q(n,B)`$ | For an almost-surely terminating exact construction. Requires $`P\ge1`$ and polynomial preparation, node acquisition, termination detection and readout, including completion of an overflow node from bounded inputs. Repeated work has distinct occurrence labels. The finite weighted cap and supplied-work retry bounds are Lean-checked; the arithmetic mean bound and execution coupling remain ordinary premises. No higher profile moment or independence of visited nodes is required. |
| [Successful-seed profile moment](success-weighted-shared-work.md) | If $`\mathbb E[S_N\mid G_N]\le P(n)`$ and $`\Pr(G_N)\ge\sigma(n)>0`$, a cap $`B\ge2P(n)`$ retains at least $`\sigma(n)/2`$ success; all-outcome capped work $`Q(n,B)`$ gives expected work at most $`2Q(n,B)/\sigma(n)`$ | Finite success-weighted cap and supplied-work retry bound Lean-checked. No size moment is required on failing ideal seeds, and the cap need not grow by $`1/\sigma`$. Every real failed attempt must still stop within its public work guards. Arithmetic success, successful-size bounds and execution coupling remain explicit premises; no success-conditioned sampler is assumed. |
| Capped mean maximum state count | Polynomial expected work if $`\mathbb E[R_{\max}]\le c\log_2 n`$, there are polynomially many nodes, and width-capped acquisition/readout is polynomial in $`n,2^B`$ | Detect proposed width before expansion and cap at $`B=\lceil2c\log_2 n\rceil`$. Markov supplies at least one-half exact completion, then restart. This is a sufficient ordinary theorem; the arithmetic maximum-width premise remains unproved. |
| [Actual three-origin fixed-point charge](translated-source-phase-geometry.md) | $`\mathbb E[CU+DG]=C(p^3+3pp_e^2)+6Dp_0p_1p_e`$; on the stated family this is $`C/2+3Dp_0p_1`$ | Finite categorical event and charge identities Lean-checked. Uniform origins give $`p=p_e=1/2`$, so this upper-incidence price does not decrease even with free lower readout. Shared full-expression costs and targeted origin laws require separate analysis; no runtime lower bound is asserted. |
| Compact-score descent under a supplied conditional drift law | $`\mathbb E[\tau]\le\lceil\ln(W_0)/\delta\rceil+1/\delta`$ for $`W_0\ge1`$ and $`0\lt \delta\lt 1`$; polynomial when $`\log W_0`$ and $`1/\delta`$ are polynomial | Ordinary hitting-time proof, requiring absorbing zero, positive score at least one, and $`\mathbb E[W_{t+1}\mid\mathcal F_t]\le(1-\delta)W_t`$. Each actual update, representation, score computation and readout must cost polynomial work. The finite shared-cell overlap-charge identity is Lean-checked; no such arithmetic drift law is proved for the current residual family. |
| Public middle-third random cut | Exact local crossing expectation $`\sum_v\lvert \mathcal C\cap(f_v,l_v]\rvert /\lvert \mathcal C\rvert`$; $`m\le4\lvert \mathcal C\rvert`$ and logarithmic tree height | Integer cut/cardinality and finite weighted double-count identities are Lean-checked. This is a coefficient-incidence law, not a term-growth law. The proposed mean-size condition is taken before the cut and recursive children. |
| Explicit raw carry incidence planner | $`O(V\log I)`$ interval comparisons on $`V=\alpha\beta`$, $`I=V+3`$; polynomial-bit records | Closed first/last formulas come from the full raw witnesses, independently of public digit values. Both actual 2048/4096-bit plans and every variable owner were independently replayed. This acquires a raw schedule, not normalized messages or factor counts. |
| Supplied implicit affine family $`\sum_\sigma w[Ax=b+B\sigma]`$ | One affine term with weight $`w2^{d-\mathrm{rank}B}`$; polynomial Gaussian work and at most $`d`$ additional weight bits | Requires a common $`A,w`$ and affine dependence on all $`d`$ summed selector bits. Finite kernel-multiplicity identity Lean-checked; recognizing such families in coupled multiplication blocks is the next acquisition target. |
| Supplied linear-syndrome elimination schedule | Table work controlled by $`S=\sum_t2^{r_t}`$, times incoming-factor and index costs; integer arithmetic also charges $`B`$ and $`M(B)`$ | Polynomial $`S`$, descriptor acquisition and bit lengths suffice. No such arithmetic-family bound is proved. Small outgoing rank alone is insufficient. |
| Same schedule, at most two unary pins per query | $`r'_t\le r_t+2`$, hence $`S'\le4S`$ **per query**. The $`2n-1`$ two-pin recovery protocol costs $`O(n)`$ times the unpinned table-work scale | Requires structural row-space joins/intersections, pins introduced before elimination, and each factor/pin occurrence consumed once. Acquisition remains separate. This is a different interface from prefix parity. |
| Required factor moments from a formal $`W`$-gate circuit | Acquisition work $`A`$, then $`O(W+h)`$ one-/two-bit coefficient operations; $`O((W+h)\log(W+h+1))`$ graph-metadata bits | Reverse readout is implemented. Index/key work and all acquisition joins are charged; a small final circuit does not imply small $`A`$. |
| Persistent quadratic closure $`L`$ | $`\widetilde O((I+VC_2)C_3^2)`$ coefficient-bit work; $`\widetilde O(V^9)`$ for basis-sized inputs | Implemented with certificates and early readout. Useful projected rank on every arithmetic input is unproved. |
| Stronger eligible-cubic closure $`P`$ | $`\widetilde O(IC_3^2+V^9)`$ work; $`\widetilde O(IC_3+V^6)`$ coefficient/provenance storage | Ordinary cost proof and bounded update primitives checked; full arithmetic engine pending. This is not unrestricted $`L_3`$. |
| Flat completion at fixed degree $`D`$ | After basis acquisition, $`\widetilde O(V^{3D})`$ coefficient-bit work; at most $`C_{D-1}(V)`$ candidates | General helper checked. Acquiring useful flatness remains open; uncontrolled growth of $`D`$ loses this polynomial bound. |
| Verified relation followed by completion | Polynomial expected work under uniform acceptance, exponent-bit and attempt-cost hypotheses | Conditional reduction proved; a general public relation finder meeting those hypotheses is missing. |
| Geometric support compilation | $`O(m)`$ source/update operations; $`O(m^2\log b)`$ state bits, with gcd/power work charged | Exact sharing proved. Polynomial in numerical $`m`$ does not mean polynomial in $`\log m`$. |

The positive [quadratic-phase extension](quadratic-phase-path.md) shows
why a large pointwise syndrome rank is not itself a counting obstacle.
For a disjoint product pair, let $`(e_i,o_i)`$ be its even/odd counts after
pins. Updating $`(E,O)`$ to
$`(Ee_i+Oo_i,\,Eo_i+Oe_i)`$ retains the exact count using only two integers.
This proves the one-column bound above without constructing a
$`2^{2m}`$-entry table. Different multiplication columns share operand
bits, so their counts cannot simply be multiplied.

The larger proposed representation stores terms
$`w[Ax=b](-1)^{q(x)}`$, with quadratic Boolean $`q`$ and exact dyadic-rational
$`w`$. [QuadraticPhaseElimination](../formalization/Wimmelbilder/QuadraticPhaseElimination.lean)
checks the finite sign, one-variable and coupled-pair elimination identities,
plus the convolution total/difference identities. The complete elimination
compiler and its cost are not formalized there. Source construction, every
candidate term product, normalization, equality lookup and coefficient bit
growth remain charged, even if the final list is small. Pins must be applied
before their variables disappear, or their responses must be retained by a
proved shared representation. Exact division in the count formulas is
integer/rational arithmetic, not inversion of two modulo two or four.
These local identities do not establish a general polynomial
multi-column growth bound.

The [implemented scalar phase compiler](quadratic-phase-compiler-plan.md)
now has an unconditional precision bound: after consuming $`t`$ split
constraints and summing $`e`$ variables, denominators divide $`2^t`$ and
absolute coefficient mass is at most $`2^e`$. Thus the outstanding
quantity for this source is term growth, rather than uncontrolled
coefficient precision. The implementation uses explicit substitution
products, whose actual work is charged separately from a possible faster
dense matrix backend.

The [fixed first suite](quadratic-phase-compiler-runs.md) has 44 completed
small counts and two retained work-cap exits on the larger declared
class. Most small counts are solved in affine preprocessing; two
unpinned counts exercise the phase joins. These outcomes motivate the
[two-affine-piece source](rank-two-affine-source.md), preserving the full
quadratic equation and all projected multiplicities. Its [comparison and independent audit](rank-two-affine-compiler-audit.md)
complete 45 of the same 46 counts under the fixed caps; one remains
inconclusive. This is a representation comparison, not an asymptotic
speedup. The three exact orientations and the common-span certificate
are derived in [the orientation note](rank-two-orientation-path.md).

The [prefix-parity proof](prefix-parity-reduction.md) uses public dyadic
blocks covering $`[0,\mathrm{isqrt}N]`$ to isolate the smaller factor,
then descends through count-one prefixes. Its full algorithm and query
bound are ordinary proofs; [PrefixParityIsolation](../formalization/Wimmelbilder/PrefixParityIsolation.lean)
checks the finite disjoint-block and singleton-branch cores. The bounded
replay includes 300 small distinct odd semiprimes. The 2048/4096-bit
replays simulate the oracle from supplied factors; they do not acquire
that oracle or demonstrate new large-input factoring. For an always-correct
randomized evaluator, the same expected-work bound needs a uniform
conditional mean query cost. Noisy answers require separately charged
error control.

The structural pin row comes from
[syndrome-message-sharing, §4](syndrome-message-sharing.md).
[PinRankGrowth](../formalization/Wimmelbilder/PinRankGrowth.lean) checks only
the local inequalities for an explicitly monotone modular natural-valued
lattice rank. The finite-dimensional subspace instantiation and schedule
induction remain ordinary mathematics. The factor-four statement does
not apply to an accidental scalar compression that discarded private-pin
information, nor to a schedule that duplicates factor provenance.
Prefix queries may fix more than two bits; the factor-four overhead
applies to the separate two-pin protocol, not automatically to the
smaller $`Q_N`$ prefix-query count.

The small shared-tensor observations have a separate scope:

| Supplied boundary example | Exact work/result | What it establishes |
|---|---|---|
| Two eight-entry messages, two private bits on each side | 64 local predicate evaluations; eight products; count 84 | One exact shared-separator contraction of acquired relations, not factor recovery. |
| Seven observed bits, all local first/mixed moments | 29 moments and 99 at-most-two-pin counts checked | Query reuse on this finite boundary. In general, after local moment acquisition, the join needs $`O(Rh^2)`$ coefficient operations, or $`O(Rh^2(M(B)+B))`$ bit work. |
| Query-aware four-state quotient of the same boundary | Conditional products 154→110, plus 40 doublings and charged quotient acquisition; all moments/counts preserved | A smaller exact example. One noninvariant private mixed message is pushed by fiber **sum**, not replaced by a representative. |

The matrix bounds concern explicit Boolean coefficient spaces; the tensor
bounds concern acquired messages or circuits. Neither automatically
bounds the cost of constructing the other's input. For unweighted Boolean
counts, a valid calculation over at most $`V`$ variables has counts with
$`O(V)`$ bits, but representation construction, index work, certificates,
and all repeated attempts remain in the complete ledger.

The next tensor test is no longer whether sharing is possible at all:
the [eight-state contraction](shared-boundary-tensor.md) and
[29-moment/99-query audit](shared-boundary-moments-audit.md) demonstrate it.
The next mathematical target is a family invariant controlling the sum of
retained/joined state work, or the actual conditional mean-cost/success
ratio. The [syndrome-message discussion](syndrome-message-sharing.md)
gives one precise sufficient invariant and shows why scalar compression
must not silently erase private-query information. The
[adaptive roadmap](adaptive-critical-path.md) states the acquisition,
representation and readout branch conditions.

The current counting route has sharper intermediate bounds. Parity with
at most two unary pins suffices for the promised two-solution network.
After acquiring a formal moment circuit with $`W`$ gates, reverse
differentiation extracts the needed moments in $`O(W+n)`$ coefficient work,
with acquisition and full graph/tape costs retained. The
[case-closure extension](affine-case-closure.md) supplies new affine
consequences, and a [shared inherited-degree matrix](case-split-derivations.md)
avoids rebuilding its base for every branch.

The new [probability target](random-affine-refutation.md) is particularly
concrete: a random nonconstant affine split of a rank $`r`$ candidate cover
has an empty half with probability at least $`1/3`$ when the genuine support
has two points and $`r\ge2`$. If the complete bounded procedure recognizes
and retains that empty-half refutation with conditional probability
$`\eta`$, uniform conditional mean trial work $`M`$ gives sufficient expected
work $`3\alpha M/\eta`$ for rank reduction, plus preparation and checking.
The geometric count is Lean-checked; a uniform effective-refutation bound
is not supplied. Internal dimension reduction alone is still distinct
from reducing the number of candidate divisors.

The [sparse acquisition target](sparse-acquisition-path.md) weakens the
required rate further. In independent observed coordinates, singleton
and pair-XOR forms give only $`K_r=\binom{r+1}{2}`$ possibilities, yet
contain $`r-1`$ independent signed equations whose solutions are exactly
the two genuine factor vectors. Lean checks this description, its
independence, and the sparse sampler's sharp favorable-half count.
The hidden signs and differing anchor are proof witnesses, not data
supplied to the procedure.

It therefore suffices that at each reached nonsolved chart at least one
catalogue member produces a retained new equation with conditional
probability at least $`\sigma`$. With conditional mean trial cost $`M`$ and
at most $`V_0`$ full affine rank decreases, this gives the sufficient bound
$`V_0\binom{\alpha+1}{2}M/\sigma`$, plus preparation and checking.
Retaining internal equations permits later projected gains: the new
[iterated procedure](iterated-case-pool.md) implements that distinction.
The existence of an effective catalogue member on every reached
arithmetic chart remains unproved. Batching and matrix sharing reduce
explicit work while preserving the inference being evaluated.

There is now a stronger way to pool the affine directions. For a sound
quadratic space $`R`$, define
$`L(R)=(R+\sum_i x_iR)\cap F_2`$, with $`F_2`$ the degree-at-most-two
Boolean polynomial space. The case-certificate identity proves that this
single cubic matrix contains every raw common quadratic consequence of
every affine split. Iterating $`L`$ on a fixed chart has at most
$`\dim F_2-\dim R`$ strict rank increases, giving a conservative
$`\widetilde O(V^{11})`$ fixed-chart bound with ordinary elimination and
bounded input-basis size. The [derivation](quadratic-case-saturation.md)
keeps construction and storage explicit. Lean checks the Boolean
certificate identities, an AND example of strict quadratic gain, and the
abstract strict-rank pass bound; the full operator argument is ordinary
mathematics.

The [implemented cubic pass](cubic-affine-quotient.md) already acquires
new affine equations beyond the specified stalled sparse pools. Its
[affine-only continuation](cubic-affine-refresh.md) makes internal
progress but leaves projected rank unchanged. The stronger
[persistent worklist](incremental-quadratic-saturation.md) now implements
full quadratic retention, processing each independent low pivot once.
It reduces the fixed-chart upper bound to $`\widetilde O(V^9)`$, with
at most $`I+V\dim F_2`$ source insertions and a polynomial-size acyclic
certificate. Lean checks abstract reachability and terminal leastness,
as well as invariance under mutually spanning affine operator families.

Both declared arithmetic continuations now acquire rank-one factor
images and checked factors. One queue completes; the other retains its
resource exit. The [independent audit](quadratic-saturation-audit.md)
certifies both retained quadratic spaces by a separate rank-and-evaluation
criterion: two recovered points give a surjective evaluation to
$`\mathbb F_2^2`$, and retained rank $`\dim F_2-2`$ fills its kernel.
This proves quadratic stability without claiming queue exhaustion.
The missing theorem still concerns useful factor images on arbitrary
inputs or suitably sampled public presentations. Polynomial termination
and these finite certificates do not establish that acquisition law.

There is a new conditional improvement to that structural target.
[Flat-quotient completion](flat-quotient-completion.md) only requires a
sound quadratic space $`R`$ containing the original equations with equal
affine and quadratic quotient dimensions. It need not already be stable.
On its quotient of dimension at most $`V+1`$, close the affine-alias,
idempotence and commutator defects under coordinate multiplication. Lifting
that space produces exactly the least $`L`$-saturation. Its conservative
coefficient-bit cost is $`\widetilde O(V^6)`$ after input-basis acquisition,
rather than the general worklist's $`\widetilde O(V^9)`$ bound. Source
construction, basis acquisition, certificates and output remain charged.

The final commuting-idempotent representation gives the exact genuine
solution set in polynomial linear algebra. The bounded prototype returns
the completed row space and passes 4,405 comparisons with independent
saturation and literal solution counts; it is not used by the arithmetic
worklists, and general eigenspace readout is not implemented there.
Lean checks the abstract operator-descent implications; the full
construction and complexity theorem are ordinary proofs. In particular,
alias defects are essential even if the initial operators already commute
and are idempotent. This removes prior stability from the sufficient
acquisition premise, but proves no uniform arithmetic flatness law.
Logarithmic first-factor projection rank, or polynomial expected
cost divided by checked-factor success, remains a weaker sufficient target.

The [fixed-degree theorem](degree-flat-completion.md) now extends this
repair to $`R\subseteq F_D`$ satisfying $`F_D=R+F_{D-1}`$, for any fixed
$`D\ge1`$. A section into $`F_{D-1}`$ gives coordinate operators; closing
alias, idempotence and commutator defects produces exactly the least
$`L_D`$ saturation. The resulting Boolean zero set has at most
$`C_{D-1}(V)`$ points and can be read by linear algebra. After basis
acquisition, its conservative dense bound is
$`\widetilde O(V^{3D})`$. This is polynomial for fixed $`D`$, not for
uncontrolled growing degree. The independent bounded checks contain
236 cases, including two nonflat spaces, 217 nontrivial repairs and
sixteen separate resource exits. Numerical degree-four dimension controls
at 1,024 and 2,048 observed bits allocate no huge matrices.

A [new continuation](higher-boundary-completion.md)
uses the entire retained cubic source from the four remaining geometric
caps, rather than only their quadratic boundary preimages. All four
smaller degree-three boundary queues complete. None becomes flat or
returns a new factor; the flatness defects are 14, 35, 32 and 35.
Two source spaces supply genuinely cubic boundary information, but
that additional finite information is insufficient for the declared
readout. The [independent replay](higher-boundary-completion-audit.md)
checks all four source DAGs, exact preimages and completed boundary
spaces. Its diagnostic zero counts are 40, 128, 84 and 128. The previous
ambient cap statuses remain unchanged.
This strengthens the available acquisition interface without establishing
a uniform useful-input frequency.

There is now a sharper [eligible-cubic implementation bound](eligible-cubic-implementation-plan.md):
$`\widetilde O(IC_3^2+V^9)`$ work and
$`\widetilde O(IC_3+V^6)`$ storage, using one globally reduced basis and
small restriction kernels. The exact kernel restriction is Lean-checked;
the two dynamic updates pass 46,900 bounded comparisons on 817 matrices.
The full persistent arithmetic engine remains a next implementation step.

The [first shared tensor contraction](shared-boundary-tensor.md) is
also complete on two actual acquired boundary equations: two eight-entry
tables on three common bits give count 84, from 64 local evaluations and
eight products. This establishes an exact reuse example, with source
acquisition separately charged. It neither identifies a factor nor
establishes polynomial retained representation size under further
contractions.

The smaller carry-column presentation uses coefficients modulo $`2^b`$.
Its possible module closure has at most $`b\dim F_2`$ strict enlargements,
but torsion changes direct counting:
$`\langle2x\rangle`$ over $`\mathbb Z/4[x]/(x^2-x)`$ is stable and flat,
has only the Boolean solution zero, and retains a nonzero torsion quotient
component. Nevertheless module flatness is equivalent to field flatness
after reduction modulo two. Field repair therefore gives a polynomial
candidate list, and original checks reject the spurious points.

The [precise limitation](precision-reduction-and-candidates.md) concerns
the actual carry equations and the **plain module rule**. Their reduced
solution set projects onto every odd, leading-pinned operand pair; pure
module $`L`$ cannot add reduced constraints outside the field closure.
Its completed boundary flatness defect is $`\binom{\alpha-2}{2}`$, and
its reduced first-factor affine rank remains $`\alpha-2`$. Thus this
particular route does not acquire the desired field readout on balanced
classes. Valuation-aware content division at reduced precision is a
sound additional operation outside that containment. Its construction
and useful arithmetic rate remain open; this is no general obstruction
to higher-precision inference or factoring.

A concrete precision-preserving operation is now checked in
[ValuationFrobenius](../formalization/Wimmelbilder/ValuationFrobenius.lean).
For integer Boolean $`q`$, put $`F(q)=(q^2-q)/2`$. Then
$`2^{k+1}\mid q`$ exactly when $`q`$ is even and $`2^k\mid F(q)`$.
The [recursive parity packet](valuation-frobenius.md), now also checked
in [ValuationPacket](../formalization/Wimmelbilder/ValuationPacket.lean),
therefore retains the original arithmetic precision, and its full-adder instance recovers
the direct quadratic carry equation lost by plain modulo-two reduction.
This is an additional inference operation, not restoration of divided
rows at their former precision.

There is an explicit cost separation. A $`T`$-term expansion emits at
most $`T(T+1)/2`$ terms and doubles degree at most. An $`e`$-step integer
circuit instead has $`O(e)`$ new gates and value bit lengths bounded by
$`O(2^e(B+1))`$ from an initial $`B`$-bit value. When $`e=O(\log n)`$,
point evaluation is polynomial; expanded closure or counting does not
follow. The [actual selected-column streams](valuation-column-stream.md)
on the existing 2048/4096-bit inputs produce center ANFs of 524,802 and
2,098,178 distinct terms, in about 1.203 and 4.837 seconds including
hashing and outer diagnostic evaluation. They demonstrate construction
at those sizes, with explicit logical-payload bounds, not factor recovery
or a measured success probability.

The main unresolved theorem remains quantitative and arithmetic: a
public construction must acquire useful projected candidates, flatness,
or a verified relation with a polynomial expected cost/success ratio on
every promised fixed input. Neither small certificates, polynomial
fixed-degree termination, exact precision conversion, nor these finite
successful representation builds supplies that theorem by itself.

## 1. The source-to-annihilator bridge is conditional but concrete

Let $`a>0`$, $`S>0`$, $`a\lt 2^n`$, and let $`E\ge0`$ be an existing
exponent. If every prime dividing

$$
                         a/\gcd(a,E)
$$

also divides $`S`$, then

$$
                              a\mid ES^n.
$$

Equation (1).

The reason saturation is cheap to **describe** is that no prime exponent
in a positive integer below $`2^n`$ exceeds $`n`$. The formal statement
is [residual_support_annihilator](../formalization/Wimmelbilder/ResidualAnnihilator.lean).
The same file proves that $`x^a=1`$ in any monoid implies
$`x^{ES^n}=1`$ under these hypotheses. Exactness of $`a`$ as an order
and commutativity are unnecessary.

For units modulo the prime powers dividing an odd $`N`$, the relevant
orders are below $`N\lt 2^n`$, where $`n=\mathrm{bitlength}N`$.
The bridge is therefore directly applicable to an exponent-based
procedure. It also exposes the unresolved input: **how does a public,
polynomial-cost source cover enough of the unknown residual support?**
Formally proving (1) does not prove that support premise.

A useful intermediate target is conditional weighted drift. Let
$`W_t`$ be remaining logarithmic order weight, initially at most $`n`$,
with either $`W_t=0`$ or $`W_t\ge1`$. If an actual public update obeys

$$
 \mathbb E[W_{t+1}\mid\text{all old history}]
                    \le(1-\varepsilon)W_t,
$$

Equation (2).

then $`\Pr(W_t>0)\le n e^{-\varepsilon t}`$, and the expected
absorption time is $`O((\log n+1)/\varepsilon)`$. This permits many
failed updates and does not require knowing the successful round in
advance. It is a sufficient-condition calculation, not a proved drift
law for the current general inputs. A theorem only averaged over an
initial seed does not automatically imply (2) after adaptive selection.
Growing source/state sizes must also be charged; a finite expected
iteration count alone is not a bound on arbitrary per-iteration work.

### A stronger conditional acquisition target: verified relations

The [source sprint](sprint-sources.md) gives a more flexible target than
a fixed catalog of polynomial values. Suppose that, conditional on every
old history, an actual procedure finds a positive verified relation
$`u^M=1`$ for a fresh uniform unit with probability at least $`\tau`$,
in bounded bit work, with every returned $`M`$ having at most $`L`$ bits.
Acceptance may be biased toward particular orders; no independence
between acceptance and primary-order fullness is assumed.

Take $`B=\lceil2/\tau\rceil`$, collect
$`t=\lceil\log_2(4n)\rceil`$ accepted relations, and accumulate their
lcm $`R`$. At any missing prime $`r>B`$, primary deficiency of a fresh
element has probability at most $`1/r`$, so its probability conditional
on acceptance is at most $`1/(\tau r)\le1/2`$. Repeated conditional
bounds, rather than independence of accepted outputs, show that $`R`$
misses some required large primary part with probability at most
$`2n2^{-t}\le1/2`$.

Multiply $`R`$ by the product of all prime powers at primes at most $`B`$
that are below $`2^n`$. This public completion takes at most $`n\pi(B)`$
bits and requires no factorization of $`N`$. The resulting group
annihilator has probability at least one half; a fresh ordinary halving
readout consequently finds a checked factor with probability at least
one quarter on a distinct odd semiprime. Expected relation-acquisition
attempts are at most $`t/\tau`$, and exponent bits are at most
$`tL+n\pi(B)+1`$.

For constant $`\tau`$ and $`L=O(n)`$, the encoded exponent is
$`O(n\log n)`$ bits. This is a positive conditional reduction with
reproducible adverse-selection checks, not an unconditional factoring
algorithm: finding the verified relations at the stipulated rate and
cost remains the missing algorithmic premise. A single-shot variant
uses the explicit subtraction $`\Pr(\text{acquired and good})\ge \tau-2n/B`$; replacing that subtraction by independent probabilities
would be wrong.

## 2. What geometric sharing actually saves

The differences of the geometric table $`1,b,\ldots,b^m`$ have prime
support exactly equal to the support of

$$
                     b\prod_{k=1}^{m}(b^k-1).
$$

Equation (3).

This replaces a quadratic list of differences by a linear list of
explicit values. A power chain uses $`m`$ multiplications; repeated-gcd
support removal needs $`O(m)`$ additional updates without factoring
those values. This identity is checked in
[GeometricSupport.lean](../formalization/Wimmelbilder/GeometricSupport.lean).

The values and their accumulator are not unit-cost objects. Their
respective bit bounds are $`O(m\log b)`$ and $`O(m^2\log b)`$.
Each support update includes a modular power, gcds and a division at
those sizes. The resulting construction is polynomial in **numerical**
$`m`$, $`\log b`$ and the other input bit bounds. Merely encoding an
exponential $`m`$ in binary does not make its table polynomial work.

For a target prime $`r\nmid b`$, (3) captures $`r`$ exactly when
$`\mathrm{ord}_r(b)\le m`$. Several bases or translated bases
$`b^k-1`$ give additional, explicitly testable order promises. There are
strict small examples of improvement at comparable source-construction
work, and also complete small residue laws with losses against other
cutoffs. No general theorem says random public bases have sufficiently
small orders at the relevant unknown primes.

The portable implementation and honest bit accounting are in
[order-sources.md](order-sources.md). This is a useful sharing result;
its benefit is not a proof of the missing source-density premise.

## 3. Streaming reduces represented state, not the exponent work

For $`F_j=ES^j`$, repeated powers

$$
                       x_0=u^E,\qquad x_{j+1}=x_j^S
$$

give $`x_j=u^{F_j}`$. The identity is checked for general monoids and
modular arithmetic in
[StreamPowers.lean](../formalization/Wimmelbilder/StreamPowers.lean).
With $`E=N-1`$, $`j=n`$, and $`s=\mathrm{bitlength}S`$,
the final exponent has $`O(n(1+s))`$ bits. A stream avoids storing it in
the normal path, while still performing $`n`$ powers with an $`s`$-bit
exponent. Binary powering therefore charges $`O(n(1+s))`$ modular
multiplications, with their $`n`$-bit multiplication/reduction cost.

Ignoring optional transcripts and temporary readout construction, the
live stream state has $`O(n+s)`$ bits. A materialized comparison or a
halving readout may require an $`O(ns)`$-bit exponent, and is charged
separately. Early gcds can find a factor before the final step; a first
whole-modulus halving miss safely stops a divisibility chain. This gives
a pointwise success-preservation argument, not a new average-coverage
assumption.

For geometric sources, $`s=O(m^2\log b)`$. Thus the full stream costs
polynomial work when $`m`$ and $`\log b`$ are polynomially bounded, but
that says nothing by itself about its probability of finding a factor.
The measured 4096-bit cutoff-61 stream had 1,158 support bits, a
4,743,933-bit equivalent exponent, and took about 14 seconds. The final
single native power was slightly faster; the stream's advantage is
early readouts and storage, not elimination of arithmetic work.

## 4. Adaptive control: the probability theorem and the missing premise

Suppose each state has at most $`B\ge1`$ available actions. If some
successful path of length at most $`d`$ is available from a state, then
fresh uniform admissible actions reach success with probability at least

$$
                                  B^{-d}.
$$

Equation (4).

[ControlProbability.lean](../formalization/Wimmelbilder/ControlProbability.lean)
checks this conditional theorem; reachability is an explicit premise.
For example $`B=60,d=2`$ gives $`1/3600`$. It does not assert that
arbitrary arithmetic states have such a path. Finite state-space
certificates can establish the premise for their declared models, but
their numerical graph size is not thereby polynomial in $`\log N`$.

It is not necessary that every start be good: if a fraction at least
$`\alpha`$ of the initial distribution has such a path, averaging gives
success at least $`\alpha B^{-d}`$. This is a joint statement about
the initial distribution and available paths; independent local
component choices cannot replace the one public action used at both
hidden components. Conditional distributions after failed shared-seed
experiments also require their own analysis.
The finite initial-distribution corollary is checked in
[InitialDistribution.lean](../formalization/Wimmelbilder/InitialDistribution.lean);
the inverse-polynomial fraction of reachable starts remains a hypothesis.

An important complexity threshold is

$$
                d\log B=O(\log n),\qquad
                \alpha\ge n^{-O(1)}.
$$

Equation (5).

Polynomially bounded $`B`$ and polynomially bounded $`d`$, by themselves,
do **not** make $`B^{-d}`$ inverse-polynomial. Constant depth with
polynomial branching, or logarithmic depth with constant branching,
would suffice. A better aggregate hitting argument could improve (4).

If every complete attempt costs at most $`C(n)`$ bit operations and has
conditional success at least $`\delta`$, fresh resets give expected
work at most $`C(n)/\delta`$. Resource aborts must be included in that
success guarantee, not removed by conditioning on completion. Unknown
useful horizons can be handled by a dyadic restart schedule, conditional
on a polynomial horizon with inverse-polynomial success; scheduling
does not create that success probability.

For deterministic feedback, an observed repeated state certifies a
cycle and can stop the attempt. That stopping rule does not transfer
automatically to randomized control: revisiting a state can still lead
to a different next action.

## 5. What the actual large misses establish

The repository retains twelve actual 2048/4096-bit runs, all completed
misses, with separate historical and newly rerun implementation records.
More informative than their small sample count is an exact bound for
the fixed inputs and recipes. For $`N=pq`$, let

$$
 H_\ell=(\ell-1)/\gcd(\ell-1,(N-1)S^n),\qquad
 \eta=H_p^{-1}+H_q^{-1}-(H_pH_q)^{-1}.
$$

Any stream factor requires a final identity in at least one local
component; this includes halving after a whole-modulus identity.
Conditional uniform CRT unit components therefore imply success at
most $`\eta`$. Raw draws add their proper-gcd probability
$`\nu=(p+q-2)/(N-1)`$, giving at most $`\nu+(1-\nu)\eta`$.
The declared source candidates themselves did not factor the inputs.

The exact saved bounds are $`2^{-1018}`$ for the three 2048-bit
recipes, and $`2^{-2040}`$ or $`2^{-2034}`$ at 4096 bits. They use
known constructed factors only for diagnostics. They are not estimates
from the misses, universal failure bounds, or evidence excluding
different readouts, sources, or favorable families. They identify why
these particular efficient source applications do not solve acquisition.

## 6. Relation to AKS, and the next useful theorem

AKS gives an unconditional deterministic polynomial-time **primality
decision** algorithm. Its theorem does not say that a failed polynomial
congruence exposes a proper factor or that every small quotient preserves
a selected coefficient's divisibility. Those would require additional
theorems. [Agrawal, Kayal and Saxena, *PRIMES is in P*](https://cse.iitk.ac.in/users/manindra/algebra/primality_original.pdf).

Accordingly, an AKS-inspired quotient, rank or coefficient readout is an
algorithmic candidate, not a transferred polynomial-time factorization
theorem. Nor is a Boolean semiprime recognizer automatically an extractor
under the interfaces studied here. An explicit reduction and its query
costs would need to be supplied.

The most useful next result would be one of the following, with actual
generation cost included:

1. A public source with conditional weighted drift such as (2), or an
   inverse-polynomial probability of covering enough residual support.
2. An inverse-polynomial mass of starts satisfying a quantitatively short
   controlled separation property such as (5).
3. A polynomial-cost approximate readout whose error guarantee applies
   to the actual query distribution, including adaptive selection or
   freshly reset attempts as appropriate.

The current formal identities make these targets precise. They do not
replace their unresolved arithmetic or probability premises.

## A concrete matrix interface

The [power-spectrum compiler](acquisition-interface.md) converts a verified scalar root and a matrix-power characteristic-polynomial collision into a positive exponent of polynomial bit length. Its finite-cycle algebra and quadratic representation bound are now checked in Lean. The spectral and repeated-prime arguments are ordinary mathematical proofs.

This gives matrix methods a precise target in the discussion. For fixed public powers and a polynomial dimension cap, however, all resulting relations are covered by one public product exponent; the note proves the resulting exact fixed-kernel bound. The richer unresolved target is a public method choosing useful powers from the sampled algebraic data with inverse-polynomial probability. Faster matrix arithmetic can improve the cost of this method, but does not by itself establish its acquisition rate.

## Two further concrete bounds

The probabilistic target is [polynomial expected work](expected-weighted-search.md).
For a fresh weighted trial with mean bit cost $`\mu_N`$ and factor
probability $`s_N`$, independent restarts cost $`\mu_N/s_N`$ in expectation,
even when costly trials are more successful. Rare expensive runs are
permitted. The guarantee is for each fixed promised input; an average
over an input distribution would be a separate theorem.

For interpreting the large input sizes, see
[gap bits and search exponents](gap-bit-complexity.md). A $`g`$-bit gap
at a $`b`$-bit modulus gives the short-window upper bound
$`\widetilde O(2^{\max(0,g-b/4)})`$.
A 500-bit gap at 2048 or 4096 bits forces one sum candidate; a
500-bit interval of possible sums instead gives a $`2^{250}`$ table
scale. The note includes exact integer bounds and actual fixture sizes,
without treating those bounds as a general lower bound.
The same note compares the four actual normalized gaps $`D/N^{1/4}`$
and explains the reduction to $`ap\approx bq`$, including why its
weight-family cost must be retained and its arithmetic stays modulo $`N`$.

The [prime-sum analysis](weighted-sum-search.md) supplies an exact raw-base
rejection law and a gap-sensitive expected bound
$`\widetilde O(\min\{N^{1/5},1+(q-p)/N^{1/4}\})`$, using a known
fifth-root fallback in the theoretical hybrid. The short-window branch
has a public implementation and two Lean modules. This is polynomial on
the explicit close-gap family $`q-p\le N^{1/4}(\log N)^C`$ for fixed $`C`$.
It does not give a smaller general exponent within this weighted route.

The [precision-two contraction target](precision-two-counting-target.md)
connects recent valuation-weighted tensor contractions to the exact
factor-count query needed here. Ordered proper-factor prefix counts are
at most two on the promise, so residues modulo four suffice. The note
proves a polynomial recurrence from constant size shrinkage, bounded
unchanged-precision branching, polynomially many precision-consuming
corrections and polynomial descriptor costs. Its source analysis
identifies the unproved operation: recover the original count at the
same precision while preserving that interface. This is a specific
conditional theorem and construction target, not a consequence already
obtained from faster matrix multiplication or a small rank alone.

## A constructed precision-two evaluator and its missing arithmetic input

There is now an implemented evaluator beyond the conditional recurrence.
For explicit local tables over $`\mathbb Z/4\mathbb Z`$ whose odd supports
are affine Boolean sets, choose their zero-one affine indicators $`A_v`$ and
write $`T_v=A_v+2B_v`$. The exact contraction is

$$
 Z(T)=Z(A)+2\sum_v Z(B_v;A_{u\ne v})\pmod4.
$$

Two correction insertions vanish. The base count is obtained from one
affine system; each insertion needs only the parity of an affine system
after its local assignment is pinned. That parity is one exactly when
the pinned system has a unique solution. The
[expansion](../formalization/Wimmelbilder/SquareZeroContraction.lean) and
[fiber-parity theorem](../formalization/Wimmelbilder/AffineFiberParity.lean)
are Lean-checked. The actual
[evaluator](../code/affine_mod4_contraction.py) shares Gaussian elimination
across insertions and records its work and resource exits. Its polynomial
bound is in the explicit input size and total local-table size; bounded
or logarithmic arity provides the intended polynomial-size interface.

This makes the next arithmetic requirement concrete: construct an exact
polynomial-size representation of each proper-factor prefix count in
this class, or another class with a proved evaluator. The
[gauge classification](affine-gauge-compiler.md) supplies such a compiler
for its stated gate networks, but excludes the unfused standard
multiplier and one particular fused tensor under that gauge interface.
Those local exclusions are not a bound against other rewritings.

The [reciprocal elimination](arithmetic-parity-frontier.md) gives a
separate acquired representation. For odd
$`d=a+\sum_{j\in J}2^j x_j`$ with $`j\ge1`$ and $`m\le n+1`$, write
$`Nd^{-1}\bmod2^m=\sum_S c_S x_S`$. Its coefficients satisfy

$$
 c_\varnothing=Na^{-1},\qquad
 \left(a+\sum_{j\in S}2^j\right)c_S
   =-\sum_{j\in S}2^j c_{S\setminus\{j\}}\pmod{2^m}
   \quad(S\ne\varnothing).
$$

Only subsets with $`\sum_{j\in S}j\lt m`$ need be retained, and the diagonal
coefficient is always odd. This constructs the coefficient table in
$`\mathrm{poly}(n)e^{2\sqrt{n+1}}`$ bit work, with no hidden factors
or coefficient oracle. It is a subexponential representation algorithm,
not a subexponential or polynomial algorithm for the associated interval
count: the upper-bit tests still contain carries. The proposed
fixed-degree linear-consequence procedure has polynomial work at each
fixed degree, but its completeness on the arithmetic family is unproved.

A randomized representation finder would also suffice with an appropriate
cost-to-success theorem; it need not succeed quickly on every seed.
The accounting remains the same $`\mu_N/s_N`$ expected-work ratio described
above, including failed searches, verification and evaluation. No such
general representation-acquisition law is established here.

## A sharper parity target with only two unary pins

The newest reduction no longer requires the full prefix count modulo
four. On the distinct-semiprime promise, proper ordered factors give two
solutions with first-factor bit vectors $`p,q`$. Define, in $`\mathbb F_2`$,

$$
 a_i=p_i+q_i,\qquad b_{ij}=p_ip_j+q_iq_j.
$$

Some $`a_i`$ is one, and then the row $`b_{ij}`$ is one factor's bit vector.
At most $`n`$ one-pin queries find such an $`i`$, followed by $`n-1`$ two-pin
queries to read the other bits. The second stage is nonadaptive. These
finite parity and isolation statements are checked in
[TwoPointIsolation](../formalization/Wimmelbilder/TwoPointIsolation.lean);
the [reduction note](parity-isolation.md) supplies the arithmetic and
expected-work composition.

This weakens the required representation theorem to parity preservation
for the original multiplication network with at most two unary pins.
The [shared-residue compiler](shared-residue-network.md) now builds actual
networks for bounded exact contraction, and the
[Boolean consequence procedure](boolean-linear-closure.md) computes a
specified fixed-degree closure on actual multiplication equations.
Neither has a proved polynomial expected completion bound on general
inputs. The implementations distinguish exact completion, degree stalls
and resource exits.

A useful probabilistic target is a bound on expected candidate size.
If a sound sampled presentation leaves affine dimension $`R`$, checking
all candidates costs a polynomial factor times $`2^R`$. Thus polynomial
$`\mathbb E[2^R]`$ suffices even with rare large residual dimensions.
Merely randomizing pivot order or applying invertible affine coordinates
cannot change the full fixed-degree closure space; a proposed sampler
must vary something that can change its mathematical outcome, and its
acquisition and evaluation costs remain charged.

The next refinement projects the affine candidate space onto first-factor
bits before enumeration. If that image has dimension $`r`$, only $`2^r`$
distinct divisors are tested: the partner and every internal gate value
are uniquely determined when a divisor is valid. Internal dimension can
decrease without changing $`r`$. The new direct-adder/tree controls record
both quantities; their bounded projected completions do not establish a
uniform small-rank probability.

This also permits direct factor acquisition. A public trial can sample a
length class and a presentation, then enumerate only sufficiently small
projected images. Its useful event is a factor-containing class with a
small candidate image. It need not solve every pinned count or every
empty class. The expected-cost condition is again the complete trial's
$`\mu_N/s_N`$, or a suitable expected projected-size bound.

There is now an actual packed implementation of the two moment passes,
with coefficient costs charged, and a separate public compiler for
quadratic multiplication columns with $`O(n\log n)`$ Boolean variables
and $`O(n^2)`$ nonzero terms. The latter has been streamed at the actual
large input sizes. Its arithmetic modulus has $`O(\log n)`$ bits and
cannot simply be replaced by count parity. These constructions acquire
representations and readouts; the polynomial expected evaluation or
useful-presentation law is still missing.
