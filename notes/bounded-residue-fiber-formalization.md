# Checked bounded residue fibers and tight carry ranges

[`BoundedResidueFiber.lean`](../formalization/Wimmelbilder/BoundedResidueFiber.lean)
checks the local integer fibers used in the
[alternating carry join](alternating-carry-join-sampling.md).
The source constructs quotient/remainder bijections on actual finite
integer windows. It does not assume their cardinalities or a transition
count.

The nine reported declarations establish the following facts.

1. For natural $C,q,r$ with $C>0$ and $r<C$, the actual maps

   $$
   x\longmapsto\lfloor x/C\rfloor,
   \qquad k\longmapsto kC+r
   $$

   give a bijection from $\{x:0\le x<qC,\ x\bmod C=r\}$ to
   $\{0,\ldots,q-1\}$.
2. On the inclusive window $0\le x\le qC$, the same maps give a
   bijection to a finite interval of length $q+[r=0]$. The endpoint
   $qC$ contributes precisely to the zero residue class.
3. The half-open fiber therefore has cardinality exactly $q$.
4. The inclusive fiber has cardinality exactly $q+[r=0]$.
5. In particular, every inclusive fiber has size between $q$ and $q+1$.
6. For $B>0$ and $r<B$, the actual coefficient window $[0,B^4]$
   contains exactly $B^3+[r=0]$ integers congruent to $r$ modulo $B$.
7. For $B>0$ and $r<B^2$, the same window contains exactly
   $B^2+[r=0]$ integers congruent to $r$ modulo $B^2$.
8. If $B\ge1$, $\kappa\le C$ and $c\le(B-1)C$, then the actual
   carry update satisfies

   $$
   \left\lfloor\frac{\kappa+c}{B}\right\rfloor\le C.
   $$

9. If $B\ge2$, $\kappa<2LB$ and $c<LB^2$, then

   $$
   \left\lfloor\frac{\kappa+c}{B}\right\rfloor<2LB.
   $$

The finite windows are subtypes of `Fin`, so these statements count
each integer coefficient once. The half-open theorem includes $q=0$;
the inclusive theorem then correctly retains only the possible zero
endpoint. The final range statement does not need a separate $L>0$
assumption: its strict input bounds are impossible when $L=0$.

The general half-open theorem applies directly to the tighter window
$[0,LB^2)$: use $(C,q)=(B^2,L)$ for a paired-digit residue and
$(C,q)=(B,LB)$ for a single-digit residue. These give respectively
$L$ and $LB$ choices. The first carry bound also applies to the
global convolution bounds $\kappa\le L(B-1)$ and
$c\le L(B-1)^2$ after the displayed elementary substitution.

The source does not assert that different carry-pair conditions are
independent. The source-specific pairing, boundary masks, fixed digit
conditions, complete run and first-join cardinalities, Fourier
reconstruction, exact sampling and all acquisition or bit-cost bounds
remain ordinary proofs. In particular, the global join count does not
follow from the local residue count without those additional arguments.

Validation: pinned cached target plus unchanged registered 239-module
umbrella session `15191` completed with exit 0 and no warnings. All nine
axiom reports use only subsets of `propext`, `Classical.choice` and
`Quot.sound`. No numerical experiment or fresh dependency build was
performed. The durable log is
`/private/tmp/wimmelbilder-bounded-residue-fiber-final-check.log`.

After registration as module 240, the umbrella-only cached check
`77956` also completed with exit 0. The checked source was unchanged.
Its log is `/private/tmp/wimmelbilder-alternating-join-umbrella-check.log`.
