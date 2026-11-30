# Lean scope for the endpoint dyadic calculation

[EndpointDyadicSquareclasses.lean](../formalization/Wimmelbilder/EndpointDyadicSquareclasses.lean)
checks four finite parts of the
[local classification and CRT variation](endpoint-dyadic-squareclasses.md).
All public declarations belong to `SemiprimeDiscussion`.

| Theorem | Checked conclusion |
| --- | --- |
| `endpoint_dyadic_odd_product` | The actual product for weights of the form $`1+2z_i`$ equals $`1+2tK`$ for an acquired ring element $`K`$. |
| `endpoint_dyadic_square_removal` | The defining equation and exponent equality give the exact denominator-cleared square-removal identity. |
| `endpoint_dyadic_weight_comparison` | An actual difference divisible by four and a supplied denominator inverse give the exact comparison identity. |
| `endpoint_dyadic_chain_terminates` | The actual transitions $`2k=d+j`$, made only at odd exponents, reach a positive even exponent below the odd degree. |

The first three statements are ring identities. The last constructs a
finite transition chain by strong induction on the positive difference
from the degree. It does not replace termination by an assumed bound.

The construction of the dyadic completion, its valuation normalization,
the strict Hensel square test and the valuation proof of nonsquareness
remain ordinary mathematics. So do Chinese remaindering, preservation of
the original images and private fibers, polynomial bit work, and the
unramified class-field interpretation. The exact formula for the final
exponent is proved in prose; the Lean theorem proves the properties of
the endpoint needed in the argument.

The separate [random-lift bound](endpoint-random-lift-square-bound.md)
is an ordinary theorem using effective Hilbert irreducibility. Its
resultant construction, degree and height bounds and probability
conclusion are not formalized by this module. It applies to fresh
uniform scalar lifts with fixed weights, not to the canonical scalar
choice or arbitrary adaptive choices.

All four statements passed the first pinned Lean 4.35.0 target check,
with no warnings or proof repairs. The product and termination
statements use only `propext`, `Classical.choice` and `Quot.sound`.
The two identities use only `propext` and `Quot.sound`.

| Artifact | SHA-256 |
| --- | --- |
| `EndpointDyadicSquareclasses.lean` | `f8084de9690a2b1d786bd755d879b97bf6db57aabadaf7fd34e5be5b2e55cd63` |
| First target log | `8319caac36dbfeb21dd6ee9abac2e9940dac55f116a57f3b60a6d067ad26488a` |

The target check used the existing pinned dependency cache. It compiled
only this new module; no numerical observation or dependency build was
performed.

The 367-module registry agrees with the umbrella imports. The umbrella
passed using the individually checked artifacts, and the cache checker
verified all nine dependency revisions. The umbrella log has SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
Its fresh-module count is zero because this last pass checked the
umbrella; it did not rebuild all 367 modules.
