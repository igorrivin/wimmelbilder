# Checked separated-prime product counting

The source is [SeparatedPrimeProducts.lean](../formalization/Wimmelbilder/SeparatedPrimeProducts.lean).
It checks the finite counting mechanism used in
[Square-relation density from separated prime products](separated-prime-product-density.md).
It does not formalize the sampling algorithm or its asymptotic cost.

Let $J$ be a finite index type and let $\mathcal F_i$ be finite sets of
natural primes. A word is an actual dependent function choosing one
prime from each bin. For a pair of words $u,v$, the source defines the
integer product

$$
                 P(u,v)=\prod_{i\in J}u_iv_i.
$$

The seven reported statements establish the following facts.

1. If the bins are pairwise disjoint, equality of two such integer
   products forces the two primes at each coordinate to match, possibly
   after swapping. The proof derives cross-bin coprimality, then mutual
   divisibility of corresponding coordinate products. Prime divisibility
   and cancellation give the match-or-swap conclusion.
2. The explicitly defined map that swaps a word pair at each coordinate
   selected by a Boolean function preserves $P$.
3. Every pair with the same product as a supplied pair is obtained by
   that map for some Boolean function. Coordinate equality is derived
   from the first statement; it is not a hypothesis.
4. Consequently every full integer-product fiber has cardinality at
   most $2^{|J|}$. The proof bounds the fiber by the image of the actual
   swap map. Repeated primes within one coordinate can cause different
   swap choices to have the same image, which only decreases the bound.
5. The number of words is $M=\prod_i|\mathcal F_i|$.
6. For an arbitrary map $\mathrm{cls}:\mathbb N\to\mathrm{Fin}(4)$,
   classify each word by the label of its integer product. The actual
   set of ordered word pairs with equal labels has cardinality at least
   $M^2/4$, in the division-free form $M^2\le4\,\#\mathrm{pairs}$.
   A finite fiber partition and finite Cauchy inequality prove this.
7. Let $V$ be the image of that same-class pair set under $P$. Summing
   the derived bounds on its actual product fibers proves

$$
                         M^2\le4\cdot2^{|J|}\,|V|.
$$

Empty bins and an empty index type are included. No population estimate,
positive word count, or square-class interpretation is assumed by these
finite statements. Products are natural integer products, not merely
equal residues modulo an unspecified modulus. In particular, the source
does not assume a product-fiber cardinality bound or supply its desired
conclusion as a premise.

The ordinary application identifies the four labels with the square
classes of units modulo a distinct odd semiprime. That interpretation,
the fact that same-class products are quadratic residues, the four-root
law, and the window bound $w<H$ remain ordinary. The geometric choice of
prime bins, their Chebyshev population estimates, the public integer
parameter schedule, base acquisition, proposal sampling, batching,
linear algebra and all expected bit costs are also outside this module.
The finite sets and Boolean swap maps are counting objects; the
algorithm is not claimed to enumerate their elements.

## Validation

Source SHA-256:
`ad073385b5850cf80fbe7fe8d2ae9fe154a87d6ad8f4c14078a470bccfd0d7b7`.
The pinned cached checker ran this target followed by the unchanged
registered 241-module umbrella; final session `68772` completed with exit
code zero. The target produced seven axiom reports,
all using only `propext`, `Classical.choice`, and `Quot.sound`, with no
warnings. The durable log is
`/private/tmp/wimmelbilder-separated-prime-products-final-check.log`.
No fresh dependency was built and no numerical observation was executed.

After registration, the 242-module umbrella alone was checked in session
`91801`, with exit code zero. Its log is
`/private/tmp/wimmelbilder-separated-prime-products-umbrella-check.log`.
Unchanged module targets were not rebuilt.
