# Checked next-bit arithmetic for the dyadic logarithm

`formalization/Wimmelbilder/DyadicLogBitLift.lean` proves three actual
natural-number statements supporting
[the binary lifting algorithm](dyadic-logarithm-bit-lift.md).

`nine_pow_two_odd_coefficient` constructs an odd $u$ with
$9^{2^j}=1+2^{j+3}u$ by induction for every natural $j$.
`nine_pow_two_next_bit` derives the exact residue
$1+2^{j+3}$ modulo $2^{j+4}$.
`odd_mul_nine_pow_two_next_bit` proves that multiplying any supplied odd
current value by this power preserves the lower bits and adds
$2^{j+3}$ at the next-bit precision. It is an actual modular equality,
not a supplied valuation or group-order assumption.

The iterative logarithm algorithm, its finite-loop invariant,
inverse-of-three acquisition, base-three endpoint conversion and runtime
are the separate ordinary proof. No implementation or numerical call is
part of this module, and no claim about useful catalogue acquisition or
conditional expected work follows from the three arithmetic identities.
The pinned target and current umbrella check completed with exit zero in
session `30308`. All three declarations use only the standard Lean
axioms reported by the checker; there are no placeholders or numerical
observations. After registration with the low-slope and finite-atom
modules, the 164-module umbrella passed in session `51803`. That final
integration check recompiled only the renamed low-slope module and the
umbrella against the other checked cached proof objects.
