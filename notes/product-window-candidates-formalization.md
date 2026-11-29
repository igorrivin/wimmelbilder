# Checked candidate counts in a positive product window

[`ProductWindowCandidates.lean`](../formalization/Wimmelbilder/ProductWindowCandidates.lean)
checks the actual divisor-fiber injection behind the candidate bound for
the [tangent–secant collars](tangent-secant-fourier-collars.md).
No counting oracle is a hypothesis.

For a natural pair $x=(P,Q)$ the source defines

$$
 E(P,Q)=(PQ,P),\qquad D(m,d)=(d,m/d).
$$

The encoded type is a sigma of a product value $m$ and a divisor label
$d$. For natural endpoints $L,U$, the actual finite target is

$$
 \mathcal D_{L,U}
 =\coprod_{m=\max(1,L)}^U \{d:d\in m.\mathrm{divisors}\}.
$$

Here `Nat.divisors` is mathlib's finite set of natural divisors; membership
means $d\mid m$ and $m\ne0$, and consequently $d>0$. Six checked statements
establish:

1. `product_divisor_parameters_decode`: if $P>0$, natural division gives
   $D(E(P,Q))=(P,Q)$, including the formal $Q=0$ case.
2. `product_divisor_parameters_injective`: the actual encoding is
   injective on all pairs with positive first coordinate.
3. `product_divisor_parameters_mem`: if $P,Q>0$ and $L\le PQ\le U$,
   then $E(P,Q)\in\mathcal D_{L,U}$. Positivity excludes the zero
   product; divisibility is witnessed by the original $Q$.
4. `product_window_divisors_decode`: every member $(m,d)$ of this target
   decodes to a positive pair with product exactly $m$ in the same
   window, and re-encoding returns $(m,d)$. Positivity of $m/d$ and the
   reconstruction follow from actual divisibility, not supplied factors.
5. `product_window_divisors_card`: the cardinality of the defined sigma
   is exactly

   $$
   |\mathcal D_{L,U}|=\sum_{m=\max(1,L)}^U |m.\mathrm{divisors}|.
   $$

6. `product_window_candidates_card_le`: for any finite set $S$ of
   positive physical pairs with products in $[L,U]$, the encoding and
   its decoder prove

   $$
   |S|\le\sum_{m=\max(1,L)}^U |m.\mathrm{divisors}|.
   $$

Distinct ordered pairs sharing a product remain distinct divisor labels.
The source uses physical finite sets, so it does not bound arbitrarily
many duplicate copies of an identical pair. Empty windows and empty
candidate sets are included. There is no semiprime, primality, or
factorization premise in these six statements.

For the ordinary collar application, take $L=N-h$, $U=N+h$, with natural
subtraction and $h=\lfloor N/(4K^2)\rfloor$. The preceding maximum with
one gives the desired positive window even if the lower endpoint
truncates to zero. Deriving this window from the real collar inequalities
remains ordinary.

The sigma is a counting object, not an instruction to enumerate divisors
or factor every integer in the window. The source does not construct
polygon counts, unrank or sample candidates, prove unique factor-pair
membership, bound the divisor function, or establish an expected work
bound. In particular, the ordinary bound on the candidate population
and the cost of acquiring or sampling that population are separate
claims; this module checks their finite arithmetic counting step only.

Validation: pinned cached target plus unchanged registered umbrella
session `8285` completed with exit 0 and no warnings. The decoder and
injectivity axiom reports contain only `propext`; the other four contain
exactly `propext`, `Classical.choice`, and `Quot.sound`. No numerical
observation or fresh dependency build was performed.
