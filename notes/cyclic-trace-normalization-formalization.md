# Checked cyclic coefficient trace and normalization

[CyclicTraceNormalization.lean](../formalization/Wimmelbilder/CyclicTraceNormalization.lean)
checks the finite coefficient-matrix and precision core of the
[normalized-trace construction](singular-section-normalized-trace.md).
It uses an explicit matrix function and its finite diagonal sum, rather
than importing an additional abstract matrix-trace API.

For positive dimension $N$, twist $c$, and coefficient vector
$r=(r_0,\ldots,r_{N-1})$, the matrix entry at row $i$, column $j$ is

$$
M_{ij}=\begin{cases}
r_{i-j},&j\le i,\\
c\,r_{N+i-j},&i<j.
\end{cases}
$$

The finite indices and both index bounds are part of the definition.
In the intended commutative-ring application this is the power-basis
multiplication matrix for $r$ in $z^N=c$. The code does not separately
construct that quotient algebra.

Eight checked statements establish:

1. Every actual diagonal entry equals $r_0$.
2. Summing those entries gives $\mathrm{tr}(M)=N r_0$.
3. Over $\mathbb Z/N\mathbb Z$, this trace is zero.
4. For $N>1$, no function of that ordinary trace alone recovers $r_0$
   for every coefficient vector. The proof compares the actual zero
   and constant-one vectors; it makes no general claim about other
   representations or a restricted special family.
5. The canonical natural residue $(Nx)\bmod N^2$ is divisible by $N$.
6. For $N>0$, its exact integer digit is
   $((Nx)\bmod N^2)/N=x\bmod N$. This is the natural-number precision
   identity; its signed-integer interpretation remains ordinary.
7. With the actual geometric sum $S=\sum_{i<m}y^i$, every commutative
   ring satisfies

   $$
   (1+cyS)(1-cy^m)-cS(1-cy^{m+1})=1-c.
   $$

8. The concrete twist-two certificate is

   $$
   (-1-2yS)(1-2y^m)+2S(1-2y^{m+1})=1.
   $$

The last identities derive from the finite geometric sum, without a
supplied coprimality or cancellation conclusion. Their instantiation
at $y=1+u$ and $m=N-1$, the normalized resolvent, the denominator degree
and minimal-recurrence argument remain ordinary in the linked note.
The module does not prove the power-trace formula, norm determinant,
specialized factor readout or an acquisition-cost bound.

The final pinned target and unchanged registered umbrella passed in
session `29572`, with eight standard or subset axiom reports, no
warnings and no fresh dependency build. The initial six-claim and
twist-two-only checks also passed; the final check includes the added
general-parameter identity. No numerical observation was executed.

The registered umbrella with 209 imports passed in session `96710`,
reusing the separately checked target without a fresh dependency build
or numerical work.
