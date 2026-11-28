# Checked factorial denominator readout

[BinomialFactorialReadout.lean](../formalization/Wimmelbilder/BinomialFactorialReadout.lean)
checks the arithmetic readout used in the
[shared factorial-block evaluator](binomial-factorial-block-acquisition.md).
Let $N=pq$ for primes $p<q$, let $B<q$, and suppose the acquired natural
number $D$ satisfies $D\bmod N=B!\bmod N$.

Six checked statements establish the following facts.

* A prime larger than $B$ does not divide $B!$. The proof is induction
  on the actual factorial, using prime cancellation in each product.
* The exact gcd is $\gcd(B!,pq)=1$ if $B<p$, and $p$ otherwise.
* Equal residues give the same gcd, so the acquired $D$ has that gcd.
* If $B<p$, the actual coefficient satisfies
  $\binom{pq-1}{B}=(-1)^B\pmod{pq}$. This follows by Pascal
  recurrence and the already checked vanishing of the low coefficients.
* The defined public readout computes $d=\gcd(D,N)$ and returns
  the residue $(-1)^B$ when $d=1$, or the integer $d$ otherwise.
  Its exact output is the stated value below $p$ and the factor $p$
  at or above $p$.
* Consequently its output is either the exact boundary coefficient or
  a proper divisor, with $1<p<N$ and $p\mid N$ explicitly proved.

The code returns a sum type distinguishing factor and scalar. It does
not pretend that a factorial residue has already been acquired: its
correct residue is an explicit input hypothesis. Product trees, monic
remainder trees, bit costs and the early-stop schedule are ordinary
arguments in the linked note. There is no claimed polynomial bound in
the bit length of $N$ for that acquisition.

The pinned target and unchanged umbrella passed in session `91180`,
with six standard or subset axiom reports and no warnings. An initial
check stopped on rewriting a dependent decidability instance; splitting
the two actual cutoff cases resolved it without weakening a statement.
No numerical observation or fresh dependency build was performed.

The registered umbrella with 208 imports passed in session `32463`,
reusing the separately checked targets. No numerical work was executed.
