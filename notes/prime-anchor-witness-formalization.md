# Finite arithmetic for prime-anchor competitors

[PrimeAnchorWitness.lean](../formalization/Wimmelbilder/PrimeAnchorWitness.lean)
checks four integer-arithmetic steps in the
[shared-prime coordinate source](shared-prime-coordinate-source.md).
The formal statements use arbitrary integer bounds and supplied
finite sets; they do not assume a prime-population or source-count
conclusion.

1. `prime_anchor_multiple_coordinate` starts from the actual lattice
   congruences $N\mid u-Rv$ and $N\mid u'-Rv'$, a multiple last
   coordinate $v'=cv$, and the short bounds
   $|u|\le H$, $|u'|\le2H$, $|c|\le3$, $5H<N$.
   It derives $u'=cu$ by showing that the difference is both divisible
   by $N$ and strictly smaller than $N$ in absolute value.
2. `prime_anchor_quotient_bound` uses the actual integer equation
   $uv'-u'v=Nk$, nonnegative $N,H$, and the four coordinate bounds
   $|u|,|v|\le H$, $|u'|,|v'|\le2H$ to derive
   $N|k|\le4H^2$. No division by a possibly zero modulus occurs.
3. `prime_anchor_coordinate_unique` compares two literal equations
   $uv'-u'v=Nk$ and $wv'-w'v=Nk$. For $v>0$, an acquired Bezout
   certificate $vs+v't=1$, and $|u-w|<v$, it derives
   $u=w$ and $u'=w'$. The supplied Bezout data are the finite
   arithmetic input; primality and their acquisition remain ordinary.
4. `prime_anchor_witness_card` filters an actual finite set of records
   $(u_1,u_2,v,u'_1,u'_2,v',k_1,k_2)$ by membership of
   $(v,v',k_1,k_2)$ in $V\times V'\times K\times K$ and by the
   displayed determinant equations, $v>H/2$, $v>0$,
   $H/2<u_i\le H$, and a Bezout certificate for $v,v'$.
   It derives injectivity of that four-coordinate code using the
   preceding coordinate theorem and proves

   $$
   \#\{\text{admitted witness records}\}
      \le |V|\,|V'|\,|K|^2.
   $$

   No injectivity or cardinality bound is supplied as a hypothesis.
   Empty sets and any integer $H,N$ are permitted in this statement;
   its actual validity conditions determine which records survive.

The first two estimates and the final count have separate hypotheses.
The module does not assert that every filtered record is an independent
lattice competitor, or that a record is acquired for every bad prime
triple. Those links, prime and square-class population estimates,
primality and Bezout acquisition, the exact shortest-vector algorithm,
the optimized choice of $H$, raw acceptance probabilities, private-root
laws and all bit costs remain ordinary mathematics. In particular it
does not formalize the polynomial source theorem or a shared cubic-field
admission rate.

## Validation

The final source SHA-256 is:

```text
9552ebe243ec5a029f4f497dd39e8b174f9f0477cf9e7d816224803325535e65
```

Pinned cached check **81573** exited **0**, checking the changed target
and unchanged **312-module umbrella**. It reused Lean 4.35.0, the pinned
package artifacts and derivative overlay. The imports are the existing
`PointPairArithmetic` module and the already cached
`Mathlib.Algebra.Order.Ring.Abs`. No dependency build, numerical
observation or registry change was performed.

The warning-free successful log contains exactly four reports:

```text
prime_anchor_multiple_coordinate : [propext, Classical.choice, Quot.sound]
prime_anchor_quotient_bound : [propext, Classical.choice, Quot.sound]
prime_anchor_coordinate_unique : [propext, Classical.choice, Quot.sound]
prime_anchor_witness_card : [propext, Classical.choice, Quot.sound]
```

Saved successful log:

```text
/private/tmp/wimmelbilder-prime-anchor-witness-final-check.log
SHA-256 890aa6d8477dab1a57a1fce93bbe376dbdf9cedeef963e6b3d34460787b8b2f2
```

Initial check **67361** failed because the import closure did not expose
the unqualified names `dvd_neg` and `abs_mul`. The repair qualified the
integer lemma and imported the cached absolute-value module; no theorem
statement changed. The initial log remains saved separately:

```text
/private/tmp/wimmelbilder-prime-anchor-witness-check.log
SHA-256 2bcebdadd5a5ea7208de3a7004645d0e261ae96ffb3784c155a6facdddb5aac4
```

Registration is separate from this target validation.

The module was then registered as number **313** in the reference
umbrella and cached checker. Umbrella-only session **36322** exited
**0**; the unchanged target was not rechecked. Its saved log is:

```text
/private/tmp/wimmelbilder-prime-anchor-witness-umbrella-check.log
SHA-256 cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef
```
