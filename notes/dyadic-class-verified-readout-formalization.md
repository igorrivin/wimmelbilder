# Dyadic class selection and verified divisor readout

[DyadicClassVerifiedReadout.lean](../formalization/Wimmelbilder/DyadicClassVerifiedReadout.lean)
checks an actual finite length-class selection and output-verification core.
It reuses the rational finite cost and success sums of
[RetryCostComposition](../formalization/Wimmelbilder/RetryCostComposition.lean).
It does not prove an auxiliary algorithm's conditional success probability.

## Actual factor classes and verification

The public class list is the finite set $\{1,\ldots,n-1\}$, implemented as
`(Finset.range n).erase 0`, and has exactly $n-1$ entries. Class $h$ means

$$
                         2^h\le p<2^{h+1}.
$$

For every $p\ge2$, the actual natural binary logarithm supplies the unique
such $h\ge1$. If $pq=N$, $2\le p\le q$, and $N<2^n$, the module derives
$p\le\lfloor\sqrt N\rfloor$, $1<p<N$, and $N\bmod p=0$ and places that
unique class in the public list. No prime assumption is required for these
statements. The witness $h=\lfloor\log_2p\rfloor$ is used in the proof;
an algorithm selecting a public class is not given the factor or its class.

`verifiedClassDivisor N h d` is an actual conditional output function. It
returns `some d` only after testing the displayed length bounds, $1<d<N$,
and $N\bmod d=0$. Every returned value is proved a proper divisor in its
claimed class. The proof applies to every class and every natural candidate,
including classes on which no success promise is supplied. An actual factor
in its correct class passes the check. This formalizes output soundness; it
does not price powers, remainder computation, input decoding, or verification.

## A finite joint class-and-seed law

Let $H$ be any finite public class set with $L=|H|>0$, and let a finite seed
pool carry class-dependent nonnegative weights $w_h(\omega)$. The actual
joint pool is $H\times\Omega$, with weight $w_h(\omega)/L$. The module
derives its normalization from normalization of every class's seed law.
It also proves the exact identities

$$
 s=\frac1L\sum_{h\in H}\sum_{\omega\in\Omega}
 w_h(\omega)[\text{the actual verifier accepts its candidate}],
$$

$$
 \mu=\frac1L\sum_{h\in H}\sum_{\omega\in\Omega}
                          w_h(\omega)C_h(\omega).
$$

The cost identity includes every class, including unsuccessful and
unpromised classes. A uniform draw pays the selected class's full cost, and
this identity gives its average. An exhaustive pass trying all classes
instead pays the unnormalized sum in the numerator; it must not be priced
as a single selected class or as the correct class alone. Shared preparation
and class-selection costs must be included in the supplied cost or added
separately. No work is made free by the finite averaging identity.

Suppose only the true class $h_*$ has the conditional lower bound

$$
 \sum_{\omega\in\Omega}w_{h_*}(\omega)
       [\text{candidate}(h_*,\omega)=p]\ge\eta.
$$

The correct-class verification theorem embeds this event in actual accepted
outputs. Nonnegative accepted masses from all other classes then give
$s\ge\eta/L$. Instantiating the actual public list yields
$s\ge\eta/(n-1)$. The factor hypotheses already ensure that this class list
is nonempty. No analogous success premise is required at an incorrect
class, and incorrect-class outputs cannot bypass the divisor check.

## Scope

There are twelve reported statements. The class count is exact; it is not
an assumed linear-size catalogue. The success inequality is derived on the
actual class/seed product set, with a concrete verification function.
The finite weights may describe different seed laws in different classes.
Normalization is needed for a probability interpretation and is separately
proved under its explicit premises. Cost and acceptance may be correlated.

The arithmetic promise used by an auxiliary solver, generation of its
candidates, its within-class distribution and lower bound $\eta$, and its
all-outcome cost envelope remain outside the module. There is no claim that
a public sampler hits the correct factor with inverse-polynomial probability.
Infinite independent retries, expected stopping times, and operational
guard/cap behavior are not constructed here. Existing finite retry identities
can be applied only after their Bellman and cost premises are justified.
No numerical observation, primality test, or factorization experiment is
performed by these proofs.

## Validation

The target and the then-current registered umbrella passed in session
88936, exit 0, against the pinned Lean 4.35.0 binary, existing package cache
and derivative overlay. All twelve reported statements use only standard
axioms (`propext`, `Classical.choice`, `Quot.sound`); there were no warnings
or fresh dependency builds. The invocation set
`check_cached.MODULES=('DyadicClassVerifiedReadout',)` without editing any
registry or umbrella source. An earlier elaboration corrected only an
already-closed impossible branch and the explicit decidability instance.

Root subsequently registered the module and checked the integrated
181-import umbrella in session 48373, exit 0, using the separately
checked source objects. This was not a recompilation of all 181 sources
and executed no numerical observation.
