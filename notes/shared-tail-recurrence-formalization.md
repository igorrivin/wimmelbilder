# Checked initialized recurrence for the actual shared tail

[SharedTailRecurrence.lean](../formalization/Wimmelbilder/SharedTailRecurrence.lean)
derives the shared-tail coefficient recurrence from the actual finite
polynomials and checks its initialized four-coordinate update and readout.
It reuses the finite-product definitions from
[BinaryCovarianceTail.lean](../formalization/Wimmelbilder/BinaryCovarianceTail.lean).

Over a field, write

$$
u_k=\frac{2^kQ_k(a)}{Q_k(1)},\qquad
v_k=\frac{2^kQ_k(a+m)}{Q_k(1+m)},\qquad
Q_k(x)=\prod_{j<k}(x+j),
$$

$$
U(X)=\sum_{k<m}u_kX^k,\qquad V(X)=\sum_{k<m}v_kX^k,
\qquad H(X)=U(X)V(X),\quad h_k=[X^k]H.
$$

These are actual definitions, with the full polynomial product retaining
both convolution indices. The main recurrence assumes $m>0$ and
$(j:F)\ne0$ for every natural $0<j<2m$. Thus the intended application
to either prime-field component under $2m<p<q$ has every needed integer
denominator nonzero. No coefficient value or recurrence for $h_k$ is
assumed.

Eight public statements establish:

1. The actual progression-coefficient update
   $(k+1)u_{k+1}=2(a+k)u_k$ whenever $k+1$ is nonzero in the field.
2. The actual tail-coefficient update
   $(m+k+1)v_{k+1}=2(a+m+k)v_k$ whenever $m+k+1$ is nonzero.
   Both proofs split the displayed finite products. They never divide
   by the boundary coefficient $u_m$.
3. The actual product has $h_0=1$ for $m>0$.
4. Define the polynomial differential operator

   $$
   \mathcal L_{r,s}(P)
     =X(1-2X)P'+(r-2sX)P.
   $$

   For every $k<m$, the module derives

   $$
   [X^k]\mathcal L_{m,m+2a}(H)=m u_k.
   $$

   The proof first checks that all coefficients below $m$ of
   $\mathcal L_{0,a}(U)$ and
   $\mathcal L_{m,m+a}(V)-m$ vanish. The polynomial product rule gives

   $$
   \mathcal L_{m,m+2a}(UV)-mU
   =\mathcal L_{0,a}(U)V+
      U\bigl(\mathcal L_{m,m+a}(V)-m\bigr).
   $$

   An actual coefficient-convolution argument proves that multiplication
   preserves these vanishing low coefficients. This removes only terms
   beyond the retained cutoff.
5. Taking coefficient $k+1<m$ yields the actual recurrence

   $$
   (m+k+1)h_{k+1}
     =2(m+2a+k)h_k+m u_{k+1}.
   $$

6. For the actual scaled state

   $$
   (F,H_*,P,E)
     =\left(Eu_k,Eh_k,E\sum_{j=0}^{k}h_j,E\right),
   $$

   the initialization at $k=0,E=1$ is exactly $(1,1,1,1)$.
7. Put $A_k=(k+1)(m+k+1)$. The following concrete update takes the
   actual scaled state at $k$ to the actual scaled state at $k+1$
   with denominator $A_kE$:

   $$
   \begin{aligned}
   F'&=2(a+k)(m+k+1)F,\\
   H_*'&=2m(a+k)F+2(m+2a+k)(k+1)H_*,\\
   P'&=H_*'+A_kP,\\
   E'&=A_kE.
   \end{aligned}
   $$

   This statement permits an arbitrary scale $E$, including zero,
   and uses no inversion in the update. It is derived from statements
   1 and 5 and the actual prefix-sum increment.
8. At $k=m-1$, a nonzero scale $E$ gives exactly

   $$
   T_0=P/E,\qquad T_1=(2H_*-P)/E,
   $$

   where $T_b=\sum_{j<m}[X^j](1-2X)^bUV$. The second readout uses
   the previously checked paired-tail telescope for the same $U,V$.

The coefficient fractions use totalized field division, but the retained
recurrence has the explicit nonzero-integer hypotheses above. Neither
those hypotheses nor the scale $E$ are silently replaced by a unit
assumption on $u_m$. The generic update can be written over any
commutative ring; the checked relationship to these fraction-defined
coefficients is stated over a field.

The [ordinary initialized contraction](initialized-shared-tail-contraction.md)
composes the checked updates with
$E_k=k!(m+1)_k$. It derives that this denominator is a unit under
$2m<p$, interprets the updates as an ordered polynomial-matrix product,
and pays for constructing and evaluating its blocks. The matrix block
algorithm, its $\widetilde O(\sqrt m)$ ring-operation bound and storage
cost, and the composite-ring gcd guards remain ordinary. The endpoint
$u_m=2(a+m-1)F_{m-1}/(mE_{m-1})$ follows from the coefficient update;
its proper-gcd application also remains ordinary. No polynomial-bit
acquisition bound for the parent selector is supplied.

The final eight statements and unchanged 215-module registered umbrella
passed the pinned cached check in session `63132`. All eight axiom
reports use only `propext`, `Classical.choice` and `Quot.sound`, with
no warnings. No numerical observation, producer call or fresh dependency
build was performed.

After registration, the 216-module umbrella passed in session `33915`.
The checked source SHA-256 is
`738ddc0bbb62a5e5765cf0692d82c1c2b4001dd59844e9134cc0de75b63a6e4b`.
