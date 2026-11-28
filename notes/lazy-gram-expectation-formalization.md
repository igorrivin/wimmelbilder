# Checked finite distinct-pair and tail accounting

[LazyGramExpectation.lean](../formalization/Wimmelbilder/LazyGramExpectation.lean)
contains six finite rational statements:

* A natural count is the sum of its threshold indicators over any
  supplied finite bound.
* Its finite weighted mean is exactly the sum of the corresponding
  finite weighted tail masses.
* A finite used-key cardinality is the sum of membership indicators
  over any supplied finite containing catalogue.
* The weighted number of used keys equals the sum of their inclusion
  masses. Every key is counted once; requests may depend on the same seed.
* A supplied pointwise work bound $C\le A+BP$, nonnegative weights and
  $B\ge0$ give $\mathbb E_w C\le a+Bp$ from separate bounds on the two
  weighted moments.
* A finite tail-sum bound may supply the pair-count moment directly.

The equalities do not need normalized or nonnegative weights; the work
inequalities explicitly require nonnegative weights. The catalogue and
count bounds need not be polynomial in size, and no procedure that
enumerates them is asserted. Their role is finite exact accounting.

The first target and then-current umbrella check passed in session
25867, exit zero, with six reports containing only propext,
Classical.choice and Quot.sound. No custom axioms, sorry or native_decide
are used; there were no warnings, dependency builds or numerical calls.
The module is registered. The later target and registered 155-module
umbrella check passed in session 64729, exit zero.

The [ordinary application](lazy-gram-expected-work.md) supplies the
actual carry-orbit pair cost and composes these identities with the
existing successful-profile cap and retry lemmas. Cache lookup,
recomputation, failed entries, helpers, coefficients and all other work
remain separately charged. This module does not construct a probability
space, prove conditional independence, acquire an arithmetic catalogue,
implement a cache or formalize an infinite expected running time.
