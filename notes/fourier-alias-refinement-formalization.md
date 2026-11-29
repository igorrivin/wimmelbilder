# Checked radix-two congruence and odd-frequency refinement

[`FourierAliasRefinement.lean`](../formalization/Wimmelbilder/FourierAliasRefinement.lean)
checks the actual finite alias split used in the
[shared FFT readout](fft-shared-product-readout.md).

Let $I$ be a finite occurrence type, $d_i\in\mathbb Z$ its integer
defects, and $w_i$ its weights in a commutative ring. The source defines

$$
 C_m=\sum_{i\in I}[m\mid d_i]w_i,
 \qquad
 s_m(d)=[m\mid d]\begin{cases}1&2m\mid d,\\-1&2m\nmid d,\end{cases}
 \qquad D_m=\sum_{i\in I}w_i s_m(d_i).
$$

Divisibility is integer divisibility, with the natural modulus cast into
$\mathbb Z$. The weights may be signed. The occurrence labels are never
deduplicated, so equal products retain their separate weights. The
actual multiplication specialization is simply
$d_i=P_iQ_i-N$; no nonnegativity assumption on that defect is needed.

The five checked statements are:

1. `weighted_alias_partition` proves $2C_{2m}=C_m+D_m$ by deriving
   child-to-parent divisibility and then expanding the original finite
   sums. The recurrence is not a hypothesis.
2. `dyadic_alias_partition` specializes that result to $m=2^j$, giving
   $2C_{2^{j+1}}=C_{2^j}+D_{2^j}$ for every natural level $j$.
3. `odd_frequency_alias` derives the actual odd-representative sum

   $$
   \sum_{k=0}^{m-1}\chi\bigl(d(2k+1)\bigr)=m\,s_m(d),
   $$

   where $\chi$ is an additive character of $\mathbb Z/(2m)\mathbb Z$
   with values in a commutative domain and satisfies
   $\chi(x)=1\iff x=0$. The proof derives the finite geometric
   telescope, the condition $\chi(2d)=1\iff m\mid d$, and the
   value $\chi(d)=-1$ on the parent-only class. No orthogonality or
   final packet formula is assumed.
4. `weighted_odd_frequency_alias` exchanges the actual finite sums and
   obtains

   $$
   \sum_{k<m}\sum_iw_i\chi\bigl(d_i(2k+1)\bigr)=mD_m.
   $$

   These are precisely the odd points of the finer grid, including
   every original occurrence and its weight.
5. `weighted_complete_frequency_alias`, for $m>0$, applies the
   [checked finite-character cancellation](bilinear-character-sum-formalization.md)
   to derive

   $$
   \sum_{k\bmod m}\sum_iw_i\chi(d_i k)=mC_m.
   $$

   Here the character is faithful on $\mathbb Z/m\mathbb Z$ and the
   target is again a commutative domain. Composite moduli are allowed.

All identities are division-free: no unit assumption on $m$ or $2$ in
the target ring is made. The algebraic partition and the finite odd
packet also cover the formal $m=0$ case; the latter is an empty sum
with zero prefactor. The actual Fourier application uses positive
dyadic moduli. Empty occurrence types are included.

The source does not construct an analytic complex character, divide to
form a normalized average, prove an FFT implementation or cost bound,
acquire inverse-window counts, or bound random-shift variance. It also
does not assert a small representation for all reached shifted
functions. The ordinary specialization to
$\chi(x)=\exp(2\pi i x/(2m))$ makes the odd-packet identity the shifted
coarse-grid identity; analytic character construction, its numerical
precision, and the complete multiplication readout remain separate.

Validation: pinned cached target plus unchanged registered umbrella
session `85808` completed with exit 0. All five axiom reports contain
exactly `propext`, `Classical.choice`, and `Quot.sound`, with no warnings.
No numerical observation or fresh dependency build was performed.
