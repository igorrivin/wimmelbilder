# Multilevel descent: the concentration input and a conservative tail repair

This is an ordinary mathematical review of Theorem 3.1 and the relevant
parts of Appendix C of [*Provable Integer Factorization via Multilevel
Descent: Approaching Heuristic Bounds*](https://crypto.sjtu.edu.cn/factoring.pdf),
dated 26 November 2026. The inspected PDF is pinned by SHA-256
`2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9`
(local review copy `/private/tmp/sjtu-factoring-2026.pdf`).

The requested character-energy and growing-moment steps have no identified
fatal range mismatch. One displayed intermediate tail estimate, (C.34),
needs a conservative inverse-density factor when justified by the stated
bounded-test argument. The factor is absorbed by the existing choices of
constants, as proved below. This review does not constitute a Lean proof,
a replay of the complete factoring algorithm, or verification of the
paper's other appendices. No numerical experiments were used.

## 1. The input that the recursive route actually needs

Here the source's $D=\log N/\log\log N$ is a size parameter, not a quadratic
discriminant. Write $\lambda=\log\log N$, $d\asymp D^{1/3}$ and
$\Lambda\asymp d\lambda$. There are $O(\log D)$ levels, with
$A=D^{1/48+o(1)}$ and moment order $m=\lceil100A\rceil$.

The experiment first chooses the paper's environment $g=(r,Q)$, restricted
to its common rational-supply event $\mathcal G$. It then samples the
specified raw polynomial, conditioned on one admissible prime-root event.
For its relation count $Z_\ell$ and actual conditional mean $\tau_\ell$,
the required estimates are

$$
 \frac{\|\widetilde Z_\ell-\tau_\ell\|_m}{\tau_\ell}
       \le D^{-5/24+o(1)},\qquad
 \mathbb E_{\mathrm{base}}
       \frac{(Z_\ell-\widetilde Z_\ell)^2}{\tau_\ell^2}
       \le D^{-4A+O(1)}.
$$

The first is uniform in the admitted environment, level and label. The
second averages over a complete dyadic prime band and its admissible
roots, as well as the prescribed environment and polynomial laws;
deterministic mixtures of these complete-band laws are allowed. They give
the stated baseline failure probability $D^{-3A}$ by order-$m$ Markov and
second-moment bounds. Changing this baseline to the distribution of
requested children requires the separate incidence theorem. In
particular, this is not pointwise concentration for an arbitrary fixed
field, nor a direct theorem about our quadratic-order class source.

The proxy is one fixed function of each value: on a predetermined size
cell it is the exact smoothness density conditional on the capped
small-prime valuations, with the specified truncations. It does not
change with a companion point. The program need not evaluate the proxy
or enumerate the enormous capped-prime modulus.

## 2. Primitive character energy and the common determinant

[Harper, Proposition 2, equation (4.1)](https://doi.org/10.1112/S0010437X15007782)
permits one arbitrary common complex coefficient sequence of modulus at
most one. Its relevant conditions are $(\log x)^{21}\le y\le x^{1/100}$,
$x^{-1/1000}<\delta\le1$, and additive frequencies separated by $1/x$.
The primary PDF used in this comparison has SHA-256
`0c7b5ae046c368820cf3d6b0ea713dd8d215e92c935fb7aa0cfe1b16a077c47f`.

Here is the calculation needed for Lemma C.11. On a conductor block
$R<r\le2R$, assume $8R^2\le x^{1/1000}$. Reduced fractions are then
separated sufficiently, and the at most $4R^2$ values below the source's
cutoff contribute at most $4R^2x^{-p/1000}$ to normalized $p$-energy.
Take $p=12/5$, $1-\beta\le1/100$ and the fixed source error parameter
$1/100$. Integrating the large-value bound gives $O(\log^4x)$ additive
$p$-energy. Primitive Gauss sums and character orthogonality bound the
normalized multiplicative energy by $r^{-1}$ times additive quadratic
energy. Consequently Hölder gives the conductor power

$$
 R^{-1}(R^2)^{1-2/p}=R^{-2/3}.
$$

The supremum over endpoints is legitimate. In each dyadic endpoint
range, express a prefix using at most one binary block at each level.
At a fixed level, independent signs on all its disjoint blocks turn the
sum of their quadratic energies into the expected energy of one common
bounded coefficient sequence. Harper's estimate applies before this
expectation. Thus the number of blocks introduces no factor; the levels,
Cauchy--Schwarz, and endpoint ranges cost only the displayed logarithmic
powers. Also $\Psi(X/2,y)\asymp\Psi(X,y)$ on these ranges.

The actual conductor ceiling is $K_{\max}=4Y^{12}$. The lower endpoints
in (C.51) satisfy

$$
 \frac{2\log K_{\max}}{\log x_{-,r}}
 \le \frac{12/\kappa}{1-7/(2\kappa)}+o(1)<10^{-3},\qquad
 \frac{2\log K_{\max}}{\log x_{-,F}}
 \le\frac{6+o(1)}d.
$$

Here $\kappa=10^7$ is fixed. Thus the small-value and separation condition
holds uniformly eventually. The smoothness ranges and saddle guard also
hold uniformly. This proves the applicability of the large-conductor
part of C.11, rather than assuming an endpoint-maximal version of the
primary theorem.

For the small algebraic conductors, the independent primary comparison
of C.10 checks [Drappeau, Propositions 2.9 and 2.13 and Lemmas
2.6--2.8](https://doi.org/10.4153/CJM-2014-036-5). The inspected PDF hash is
`6c2b1e04e8a9e69d5d059ff38fd74317e0bc334896b50d754b11a438a3a23c87`.
It checks the height conditions, the source upper range for $y$, and
the conductor bound at every endpoint. At the exceptional primitive
conductor, setting the additive twist to zero makes the Gauss factor
in the source's $W$ exactly cancel its prefactor. Its remaining decay
$\exp(-c u/\log^2(u+1))$ is stronger than $\exp(-u^{3/4})$ in this
application. No exceptional real character is discarded. In the actual
algebraic envelope, $x_{-,F}\ge x_{+,F}^{1/2}$,
$(\log y)^2/\log x_{+,F}\gg\lambda$, and $u\asymp d\gg\lambda^5$;
these verify C.10's stated range. With $a(r),b(s)$ the respective
normalized primitive energies, the two conductor regimes give

$$
 M_a=\sum_{r\ge2}\sqrt r\,a(r)\le D^C,\qquad
 M_b=\sum_{s\ge2}\sqrt s\,b(s)\le D^C\epsilon_F^{1/24},
 \quad \epsilon_F=e^{-cD^{1/4}}.
$$

The joint summation in C.12 preserves both induction factors $r/k$.
With its notation $H_1=he$, $H_2=\delta f$,
$r'=r/\gcd(r,\ell)$, $s'=s/\gcd(s,2)$, support implies
$H_1r'\mid t$ and $H_2s'\mid t$. After expansion the coefficient is

$$
 \frac12 H_1^{1-2\beta_r}H_2^{1-2\beta_F}
           \frac{rs}{t}\,a(r)b(s).
$$

Put $L=\mathrm{lcm}(H_1r',H_2s')$. The elementary bound
$L\ge\sqrt{H_1r'H_2s'}$, followed by summation of $1/t$ over multiples
of $L$, leaves $\sqrt r\sqrt s$ and the summable weights
$\tau(H_i)H_i^{1/2-2\beta_i}$. The latter converge for a fixed
$\beta_i>3/4$. The extra $\sqrt\ell$ when $\ell\mid r$ is retained
and averaged over the full prime band. The factor two in the algebraic
modulus is retained throughout; only one corresponding conductor factor
is removed. This calculation supports C.12 under its actual hypotheses.

## 3. The finite proxy, its moment range, and the tail repair

The capped-valuation score argument of C.5 is an independent-coordinate
calculation. Its centered logarithm has a bounded exponential moment
after division by $\log(2z)$, where $z=R=D^{8A}$. The pointwise bound
also handles a saddle depending on the size cell; independence of the
cell and the valuations is not required.

Since the entire primorial period is too large, C.7 uses the finite
relative-pattern estimate C.4 instead. Its Bonferroni order is

$$
 \nu=\left\lceil\frac{\log Y}{\lambda}
                     A^4(\log D)^4\right\rceil,
$$

with multiplication by $A^4(\log D)^4$. The relevant comparisons are
$\log B_\nu=O((\log Y/\lambda)A^5(\log D)^5)=o(d\log Y)$ and
$-\log E_\nu\gg mC_\rho\Lambda+\log K$. The retained grid lengths
have logarithm $\gg d\log Y$; the divisor cutoffs have logarithm
$o(d\log Y)$. The direct short-interval smooth-number estimate is
therefore still applicable after these divisions. The normalized moment
error is bounded by

$$
 4m\gamma_{\max}\log(2z)=D^{-1/3+2/48+o(1)},\qquad
 \eta_{\mathrm{FO},U}\le D^{-1/3+6/48+o(1)}=D^{-5/24+o(1)}.
$$

For centering at the actual mean, complete cells cancel exactly, also
separately on each retained valuation pattern. Partial endpoint cells
are controlled by their smooth counts. For discarded values, however,
the stated probability bound and $|f-D^U|\le1$ give an absolute error.
Dividing this crude error by $c_P$ introduces an inverse density.
Thus a sufficient, directly justified replacement for displayed (C.34)
is the following. Put

$$
 B_{\mathrm{tail}}=z^C U^{-1/\log z}+Uz/X_P+y^{-C_X},
 \qquad c_{\min}\ge e^{-C_\rho\Lambda}.
$$

Then

$$
 \frac{|\mathbb Ef_P-\mathbb ED_P^U|}{c_P}
 \ll dD^{C_0}\eta
       +\frac{Cd}{c_{\min}}B_{\mathrm{tail}}
       +\frac{2\epsilon_1}{c_{\min}}.
$$

This does not assert the stronger uncorrected intermediate display.
It proves the same needed conclusion. Indeed,
$\log U=C_U\log(2z)(\Lambda+A\log D)$ gives

$$
 \frac{d z^C U^{-1/\log z}}{c_{\min}}
      \le e^{-(C_U-C_\rho+o(1))\Lambda},\qquad
 \frac{dUz}{X_Pc_{\min}}=e^{-\Omega(d\log Y)},\qquad
 \frac{d y^{-C_X}}{c_{\min}}
      \le e^{-(b_0C_X-C_\rho+o(1))\Lambda}.
$$

Choose $C_U>C_\rho+2$ after fixing $C_\rho$. The source already requires
$b_0C_X>2C_\rho+20$. The endpoint and total-variation terms are also
negligible, so the repaired bound is still
$D^{-9A}+e^{-c\Lambda}$. Centering the C.7 moment at $a_P$ instead of
$c_P$ therefore preserves (C.10). This repair changes neither a program
parameter exponent nor the eventual concentration rate.

## 4. Consequence and limits of this review

The second-moment assembly uses
$D^{1/4}\gg D^{1/6}\lambda^2\gg A(\log D)^2$ to absorb the fixed grid
and thin-pair losses. The finite arithmetic errors above are smaller
than the required principal residual $D^{-4A+O(1)}$. Subject to the
separate rational-supply and two-value comparison inputs from Appendix B,
these inspected steps support the concentration input used by the
paper's recursive epochs, with the explicit C.34 repair.

They do not by themselves establish the incidence change of measure,
algebraic square certificate, nontrivial gcd probability, recursive
cost bound, or termination of the full algorithm. They also do not
replace the arithmetic predicates by freely available density oracles.
The intended use is the source's actual recursive descent construction,
not transplanting this baseline concentration to a different sampler.
