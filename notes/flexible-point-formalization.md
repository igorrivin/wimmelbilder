# Lean scope for the degree-flexible point source

The [ordinary source theorem](degree-flexible-planted-point.md) allows a
polynomial-time computable odd degree schedule with $`d\to\infty`$ and
$`d^2\mathrm{bitlength}(n)=o(n)`$.
[FlexiblePointParameters.lean](../formalization/Wimmelbilder/FlexiblePointParameters.lean)
checks three finite parameter statements used by that construction.

| Theorem | Checked conclusion |
|---|---|
| `flexible_point_adaptive_shell` | For the literal minimum exponent, the cutoff is at most $`2^{e_B}`$ and its prescribed power is at most the supplied endpoint $`X`$. The premise is the elementary dyadic endpoint bound $`2^{k-1}\le X`$. |
| `flexible_point_shell_lower` | Separate integer exponent bounds imply the lower sampling guard for that same minimum cutoff. The desired inequality for the selected cutoff is derived. |
| `flexible_point_operand_bound` | From $`0<d\le n`$, the actual floor $`e_0=\lfloor(n-5)/(9008d)\rfloor-1`$ gives $`6e_0\le\lfloor n/d\rfloor`$ and $`3+\lfloor n/d\rfloor+6e_0\le8\lfloor n/d\rfloor`$. Subtraction is natural truncated subtraction; the program separately checks positivity. |

The cutoff in the first two statements is exactly

$$
  2^{\min\{e_B,\lfloor(k-1)/h\rfloor\}}.
$$

The first theorem uses no positivity assumption on $`h`$; the lower
guard theorem uses $`h>0`$ to pass from multiplication to division.
The ordinary program supplies $`k=\mathrm{bitlength}(X)`$ and
$`h=\mathrm{bitlength}(k)`$. Identifying these bit lengths and proving
the eventual parameter ranges remain ordinary arguments.

The complete source law, rational smoothness estimate, uniform
irreducible-polynomial sampling, coefficient sampler, failed attempts,
finite exceptional-input backup, and expected bit cost are proved in
the ordinary note. These three lemmas do not assert those results.
They also do not assert useful relations in a common field or a
complete factoring recurrence.

The final pinned target check exited zero without warnings. The first
two theorems report only `propext`; the third also uses `Quot.sound`.
There are no custom axioms, placeholders or numerical experiments.
Source SHA-256:
`afdc457c77ae792de2f1e12ad37ba63dcda4035f12ce018025b533bea993c1c4`.
Saved-log SHA-256:
`ad38e5be21c3ff584c0feb3195bebe84723aef800bcf2b59e3bb11e2f6e0ebb3`.

The first target check required one API correction:
`Nat.le_min.mpr` replaces application of an iff as a constructor.
The statements did not change. Independent review checked the final
source against the saved successful log. No dependency build or
numerical experiment was needed.

The integrated 350-module umbrella passed with all nine dependency pins
verified. It imported the already checked targets. The first umbrella
attempt used an incomplete dependency overlay first; using the existing
norm overlay first corrected the lookup, without rebuilding dependencies
or changing any proof source.
