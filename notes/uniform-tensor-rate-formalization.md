# Checked finite estimates for the uniform tensor rate

[UniformTensorRate.lean](../formalization/Wimmelbilder/UniformTensorRate.lean)
checks the finite rational arithmetic behind the improved rate in
[the ordinary source analysis](uniform-tensor-rate.md). It does not import
or recheck the external factoring evaluator. Its input group counts are
an arbitrary rational sequence satisfying the explicit bound

$$
K_j\ge48\,2^j.
$$

All products and sums below are actual finite operations over
$\mathbb Q$. Eleven public statements establish the following.

1. For any finite set and nonnegative increments with sum $s<1$,

   $$
   \prod_j(1+x_j)\le\frac1{1-s},\qquad s=\sum_jx_j.
   $$

   The proof is a finite-set induction. It does not assume an infinite
   product estimate or replace the product by a supplied bound.
2. The actual dyadic majorant has the exact finite sum

   $$
   \sum_{j<n}\frac1{22}\left(\frac12\right)^j
     =\frac1{11}\left(1-\left(\frac12\right)^n\right).
   $$

3. Consequently $0\le x_j\le2^{-j}/22$ gives
   $\prod_{j<n}(1+x_j)\le11/10$, uniformly in $n$.
4. The group-count bound implies the actual inequalities
   $0\le24/(11K_j)\le2^{-j}/22$.
5. For the defined factors

   $$
   \rho_j=\frac{11}{12}+\frac2{K_j}
     =\frac{11}{12}\left(1+\frac{24}{11K_j}\right),
   $$

   the actual product is at most
   $(11/10)(11/12)^n$.
6. Each factor is nonnegative and at most $23/24$ when $K_j\ge48$.
7. The module defines the backward composition of affine steps by

   $$
   A(s,0)=W,\qquad A(s,n+1)=r_sA(s+1,n)+E.
   $$

   For $E\ge0$ and $0\le r_j\le1$, induction gives

   $$
   A(s,n)\le\left(\prod_{j<n}r_{s+j}\right)W+nE.
   $$

   This pays every additive error separately. The statement does not
   require $W$ to be nonnegative; the next multiplication by a product
   upper bound explicitly does.
8. For the actual $\rho_j$, $W\ge0$ gives
   $A(0,n)\le(11/10)(11/12)^nW+nE$.
9. The product bound holds on every contiguous segment:

   $$
   \prod_{j<n}\rho_{s+j}\le\frac{11}{10}
      \left(\frac{11}{12}\right)^n.
   $$

   The proof derives the shifted group-count bound from $K_j\ge48\,2^j$;
   it does not assume a new product estimate for each segment.
10. For any actual width sequence satisfying the finite step inequalities

    $$
    w_{s+j}\le\rho_{s+j}w_{s+j+1}+E\quad(j<n),
    \qquad E\ge0,\quad w_{s+n}\ge0,
    $$

    the module first unrolls those inequalities into the defined affine
    composition and then proves

    $$
    w_s\le\frac{11}{10}\left(\frac{11}{12}\right)^n
       w_{s+n}+nE.
    $$

    The closed width bound is a conclusion, not an input invariant.
11. The level-cost coefficient is bounded by the exact rational estimate

    $$
    \frac{14(11/10)(12/11)^{d+1}}{K_d}
       \le\frac7{20}\left(\frac6{11}\right)^d.
    $$

    Multiplying this by the nonnegative main term
    $(11/12)^\ell X_\ell$ gives the local table-cost estimate used in
    the ordinary analysis. No constant group count replaces $K_d$.

To instantiate the checked core, the ordinary proof reads the pinned
external source's `N_next` and `Kb48_ge`: take $w_d=X_d$, $s=d$,
$n=\ell-d$, and $E=2H$, where $G_j^4\le H$ on the retained levels.
This gives the sharper width bound with error $2(\ell-d)H$, hence also
the looser $2\ell H$ used there. The external table-cost bounds, selector
path counts, modulus handling, top construction, parameter tower,
logarithmic asymptotics and finite-alphabet machine compilation remain
ordinary source instantiations. In particular, this module does not
itself prove the complete factoring-time theorem, or a polynomial-time
factoring algorithm.

The final eleven statements and the unchanged registered umbrella passed
the pinned Lean 4.35.0 cached check in session `53795`, exit zero. Every
axiom report contains only `propext`, `Classical.choice` and `Quot.sound`;
there were no warnings. No numerical observation, external evaluator run
or fresh dependency build occurred. After registration, the umbrella
importing all 217 proof modules separately passed in session `99025`,
exit zero, using the already checked dependency artifacts.

The checked source SHA-256 is
`31b5e7b3f696adf36bd4d61372fcd139e0be0f52da0235ed27741e2641a029bb`.
