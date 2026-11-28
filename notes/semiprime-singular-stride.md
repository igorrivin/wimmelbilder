# A singular section collapses the thin-band sequence to affine order

Let $N=pq$ with distinct odd primes $p<q$, and suppose

$$
                         p\le B<\min(2p,q).
$$

The public stride $N$ is a nonunit with gcd $N$, so a unit-stride
noncancellation argument does not apply. Here it genuinely collapses a
binomial coefficient sequence to an affine sequence. The recurrence and
its order are explicit; its one unknown slope still carries the factor.
The affine identity and its finite recurrence are Lean-checked; the
series and module descriptions below are ordinary proofs. No scalar
acquisition algorithm or numerical computation is asserted.

## 1. The exact section and its numerator

For every integer $t\ge1$,

$$
 \boxed{\qquad
 (-1)^B\binom{Nt-1}{B}=1-tq\pmod N.
 \qquad}
$$

To prove it, write the normalized coefficient as
$\prod_{j=1}^{B}(1-Nt/j)$. In the ring of rational numbers whose
reduced denominators are coprime to $N$, every factor with $j\ne p$
is one modulo $N$. The remaining factor is exactly $1-tq$. There is
only one exceptional index because $B<2p$ and $B<q$. All rational
congruences therefore involve legal unit denominators after the stated
cancellation; no inverse of $p$ modulo $N$ is taken. Equivalently, the
[thin-band harmonic identity](thin-band-harmonic-product.md) gives the
same formula after multiplying its first-order term by $t$.

For a formal series $F(y)$ define its stride-$M$, offset-$a$ section by

$$
       \mathcal S_{M,a}F(y)=\sum_{j\ge0}[y^{Mj+a}]F(y)\,y^j.
$$

Put $d=B+1$, $a=N-1-B$, and $\sigma=(-1)^B$. The offset is public
and satisfies $0\le a<N$. Since
$[y^k](1-y)^{-d}=\binom{k+B}{B}$, the actual selected sequence is

$$
 s_j=[y^{Nj+a}](1-y)^{-d}
     =\binom{N(j+1)-1}{B}
     =\sigma(1-q(j+1))\pmod N.
$$

Consequently, in $(\mathbb Z/N\mathbb Z)[[y]]$,

$$
 \boxed{\qquad
 \mathcal S_{N,N-1-B}(1-y)^{-(B+1)}
       =\frac{\sigma((1-q)-y)}{(1-y)^2}.
 \qquad}
$$

This offset matters: the numerator is $\sigma((1-q)-y)$ for the
sequence starting at $t=1$. If instead one extends the normalized
product to $g_t=1-tq$ for $t\ge0$, its generating function is
$\bigl(1-(1+q)y\bigr)/(1-y)^2$. The value $g_0=1$ comes from the
normalized product at zero; it is not a natural-number binomial with
upper index $-1$.

## 2. Exact recurrence order over both prime components

Let $R=\mathbb Z/N\mathbb Z$ and let $E$ shift a sequence forward.
The exact identities are

$$
       (E-1)s=-\sigma q\,\mathbf 1,
       \qquad (E-1)^2s=0.
$$

Only the second-difference recurrence is public without the factor.
The first-difference identity does not acquire its unknown value.

Modulo $p$, the numerator at $y=1$ is $-\sigma q\ne0$, so the
denominator $(1-y)^2$ has exact order two. Modulo $q$, one factor
cancels and the series is $\sigma/(1-y)$, of exact order one.
Therefore no normalized degree-one denominator over $R$ represents
the whole series: reduction modulo $p$ would contradict its order two.
A two-state linear realization is available, using state
$(s_j,s_{j+1}-s_j)$ and the public update

$$
             \begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

The precise cyclic shift module is not free of rank two over $R$.
For any $P\in R[X]$, second differences vanish, so

$$
             P(E)s=P(1)s+P'(1)(E-1)s.
$$

Reducing modulo $p$ and $q$ shows this sequence is zero exactly when

$$
                    P(1)=0\text{ in }R,
                    \qquad qP'(1)=0\text{ in }R.
$$

Indeed the affine sequence modulo $p$ has nonzero slope, while the
constant sequence modulo $q$ is nonzero. Since the annihilator of $q$
in $R$ is the ideal $pR$, the full shift-annihilator ideal is

$$
             \bigl((X-1)^2,\ p(X-1)\bigr).
$$

Thus the cyclic module is isomorphic, as an $R$-module, to
$R\oplus R/(pR)$, or through the Chinese remainder decomposition to
$\mathbb F_p^2\oplus\mathbb F_q$. The nonmonic relation
$p(E-1)s=0$ does not give a normalized first-order recurrence; its
coefficient already contains the unknown factor.

## 3. What has and has not been acquired

The section has a public denominator of degree two, independent of the
numerical cutoff $B$. This is a real dimension collapse, not the
unit-stride pole-preservation case. But the numerator retains $q$.
In particular,

$$
             1-\sigma s_0=q\pmod N,
             \qquad s_1-s_0=-\sigma q\pmod N.
$$

Acquiring either the initial scalar or the slope already gives a proper
gcd. Knowing the public second-difference recurrence does not acquire
them. Even the known normalized value $g_0=1$ leaves every slope
$\lambda\in R$ possible in the recurrence solution $1-\lambda t$.
The further value $g_N=1$ is automatic for all those slopes and adds no
constraint. The exact module decomposition above uses $p,q$ in its
proof; it does not publicly construct their unknown components.

More generally, an acquired value $g_t$ at any public unit $t$ modulo
$N$ recovers $q=(1-g_t)t^{-1}\pmod N$. If the unit test instead yields
a proper gcd, it already factors $N$; gcd $N$ supplies neither an inverse
nor a factor. These are sound readouts of acquired values, not ways to
obtain those values.

The useful remaining theorem would compute this singular section's
numerator, or a verified factor, without expanding its original
degree-$B$ data or calling the desired boundary scalar as an input.
Replacing the section by its known recurrence alone leaves exactly that
readout unresolved. The
[factorial-block evaluator](binomial-factorial-block-acquisition.md)
provides a classical paid baseline; this collapse does not yet improve
its cost.

[SemiprimeSingularStride.lean](../formalization/Wimmelbilder/SemiprimeSingularStride.lean)
derives the actual binomial affine identity and first and second
differences by prime cancellation and the finite alternating telescope.
Its [scope note](semiprime-singular-stride-formalization.md) distinguishes
those seven checked statements from the series, module and acquisition
claims here.
