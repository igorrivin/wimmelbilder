# Checked bounded carry alphabet and run arithmetic

[`BoundedCarryRun.lean`](../formalization/Wimmelbilder/BoundedCarryRun.lean)
checks finite algebra used by the
[exact carry-run counter](bounded-carry-run-counting.md) and its
[one-side boundary-support application](bit-reversed-boundary-support.md).
It defines the actual floor-generated carries and remainder digits;
the local row equalities are not supplied as premises.

Eight statements establish the following facts.

1. For a commutative semiring and any natural base $B$ and length $n$,

   $$
   \sum_{c<B^n}x^c
   =\prod_{j<n}\left(\sum_{d<B}x^{B^jd}\right).
   $$

   The proof decomposes the actual finite range into contiguous blocks
   and inducts on the word length.
2. The inclusive source coefficient alphabet therefore has the exact
   finite generating expression

   $$
   \sum_{c=0}^{B^4}x^c
   =x^{B^4}+\prod_{j<4}\left(\sum_{d<B}x^{B^jd}\right).
   $$

   The exceptional coefficient $B^4$ is retained separately. This is
   not an approximation by four unrestricted base-$B$ digits.
3. If $B\ge2$, $\kappa<2B^4$ and $c\le B^4$, then
   $\lfloor(\kappa+c)/B\rfloor<2B^4$.
4. Induction applies this bound to every actual carry in a run whose
   initial carry and coefficient alphabet satisfy these bounds.
5. Define

   $$
   \kappa_{i+1}=\lfloor(\kappa_i+c_i)/B\rfloor,
   \qquad e_i=(\kappa_i+c_i)\bmod B.
   $$

   For the recursively defined little-endian prefix word
   $W_B(f,n)=\sum_{i<n}B^if_i$, the source derives

   $$
   \kappa_0+W_B(c,n)=W_B(e,n)+B^n\kappa_n.
   $$

6. For $B>0$ and target digits $d_i<B$, every local check $e_i=d_i$
   holds if and only if

   $$
   (\kappa_0+W_B(c,n))\bmod B^n=W_B(d,n).
   $$

   The converse uses a proved uniqueness statement for bounded digit
   words, not an assumed correspondence between the global sum and
   the local path.
7. Adding the actual final-carry condition $\kappa_n=0$ makes these
   checks equivalent to the integer equality
   $\kappa_0+W_B(c,n)=W_B(d,n)$.
8. The concrete digit-column carry bound is also proved: if $B\ge2$,
   $t\le6$, $s\le5(B-1)$ and $e\le2$, then
   $\lfloor(t+s+e)/B\rfloor\le6$. Here $s$ represents the total of
   at most five ordinary digits; $e$ includes the two possible endpoint
   contributions. The column carry is distinct from the run carry
   $\kappa_i$.

The alphabet identities and telescoping formula include their literal
zero-base and empty-word cases. The run range uses $B\ge2$; the target
digit equivalences use $B>0$ and bounded target digits. The integer
equivalences themselves do not require coefficient bounds; those bounds
are separately used to retain the original carry range. The ordinary
source application has $B\ge4$ and satisfies these stronger guards.

The finite generating identities support the ordinary unique
four-digit/endpoint encoding. The source does not formally construct
the 112-state transition matrices, prove their path-count or sampling
algorithm, evaluate stars-and-bars multiplicities, or prove the final
column flush bound. Those, exact prefix unranking, polynomial bit costs,
the source-specific Fourier reconstruction and the whole boundary
support cardinality remain ordinary proofs. In particular, no count,
normalization constant, or complexity bound is assumed by these eight
checked statements.

Validation: pinned cached target plus unchanged registered umbrella
session `13954` completed with exit 0 and no warnings. All eight axiom
reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.
No numerical experiment or fresh dependency build was performed. The
durable log is `/private/tmp/wimmelbilder-bounded-carry-run-final-check.log`.

After registration as module 239, the umbrella-only cached check
`36317` also completed with exit 0, without changing or rebuilding
the new source. Its log is
`/private/tmp/wimmelbilder-bounded-support-umbrella-check.log`.
