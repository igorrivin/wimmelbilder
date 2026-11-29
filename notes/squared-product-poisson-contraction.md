# One-coordinate Poisson summation for the squared product defect

The actual terms produced by the coordinate masks in the
[squared-product target](squared-product-gaussian-target.md) have the form

$$
 \mathcal S=\sum_{P,Q\in\mathbb Z}W(P,Q)
 e^{-\pi[\gamma(P-\mu)^2+\eta(Q-\xi)^2+\kappa(PQ-N)^2]},
$$

where $\gamma,\eta,\kappa$ are positive rationals, $\mu,\xi$ are rational, $N$ is an
integer, and $W$ is a rational polynomial of total degree at most two.
This note sums the $Q$ coordinate exactly, including its weights. It
gives a polynomial-bit pointwise evaluator, but does not acquire the
remaining shared sum over $P$ in polynomial bit work.

## 1. Exact completion and normalization

For a fixed integer $P$, acquire the rational quantities

$$
 A=\eta+\kappa P^2,\qquad B=\eta\xi+\kappa NP,
 \qquad c=B/A,\qquad
 R=\frac{\eta\kappa(N-\xi P)^2}{A}.
$$

Then $A>0$, $R\ge0$, and direct expansion gives

$$
 \eta(Q-\xi)^2+\kappa(PQ-N)^2=A(Q-c)^2+R.
$$

All divisions are by the positive rational $A$. Computing $R$ from
its displayed square avoids subtracting large approximate quantities.
The factors $e^{-\pi R}$ and $e^{-\pi\gamma(P-\mu)^2}$ are at most
one; there is no large real exponential subsequently canceled by a
small normalization.

Write the actual polynomial as
$W(P,Q)=w_0(P)+w_1(P)Q+w_2(P)Q^2$. One-dimensional Gaussian Poisson
summation, followed by differentiation or the Gaussian first two
moments, gives the exact formulas

$$
 \sum_{Q\in\mathbb Z}Q^j e^{-\pi A(Q-c)^2}
 =A^{-1/2}\sum_{k\in\mathbb Z}
       e^{-\pi k^2/A+2\pi ikc}\,V_j(k),
 \qquad j=0,1,2,
$$

where

$$
 V_0=1,\qquad V_1=c+ik/A,\qquad
 V_2=(c+ik/A)^2+\frac1{2\pi A}.
$$

The sign convention uses $+2\pi ikc$; changing $k$ to $-k$ gives the
equivalent opposite convention. Thus the full retained contraction is

$$
 \mathcal S=\sum_{P\in\mathbb Z}
 \frac{e^{-\pi\gamma(P-\mu)^2-\pi R(P)}}{\sqrt{A(P)}}
 \sum_{k\in\mathbb Z}e^{-\pi k^2/A(P)+2\pi ikc(P)}
 \bigl(w_0(P)+w_1(P)V_1(k)+w_2(P)V_2(k)\bigr).
$$

No term of $W$, including its mixed $PQ$ term, is discarded. The
inverse $\pi$ in the second moment is an elementary constant evaluated
with the eventual guard precision, rather than a rational parameter
of the original input.

Both the original sum and this transformed double sum are absolutely
convergent. For the latter, $A\ge\eta$ and
$|c(P)|\le |\xi|+|N|\sqrt{\kappa/\eta}/2$ uniformly in $P$.
Gaussian lattice moments in $k/\sqrt A$ therefore bound the absolute
inner sum, including $A^{-1/2}$ and its weight, by a data-dependent
constant times $1+P^2$. Multiplication by the remaining positive
$P$-Gaussian makes that bound summable. Exchanging the two sums is
therefore legitimate; it does not remove their reciprocal dependence.

## 2. Quantitative windows and a paid pointwise evaluator

Let $L$ include the binary input and the supplied integer $P$, and put
$M_P=1+|w_0(P)|+|w_1(P)|+|w_2(P)|$. Rational arithmetic provides an
explicit $H=\mathrm{poly}(L)$ bounding the binary logarithms of
$M_P$, $1+|c|$, $A$, $A^{-1}$ and all required prefactors.

For the primal representation choose a nearest integer $q_0$ to $c$.
For an integer $J\ge1$, elementary Gaussian moment estimates give

$$
 \sum_{|Q-q_0|>J}|W(P,Q)|e^{-\pi A(Q-c)^2}
 \le C M_P(1+|c|)^2(1+A^{-3/2})e^{-\pi A J^2/8},
$$

with an absolute constant $C$. Indeed, writing $Q=q_0+k$ gives
$|Q-c|\ge |k|/2$ for $|k|\ge1$; split the Gaussian exponent in half
and bound the remaining sum of $(1+|k|)^2$ by its Gaussian integral
and maximum. Hence a window

$$
 J=O\bigl(1+A^{-1/2}\sqrt{b+H+1}\bigr)
$$

suffices for absolute error $2^{-b}$, with a fixed error-budget margin.
The two omitted positive outside factors can only reduce this error.

For the dual representation, the same argument gives

$$
 A^{-1/2}\sum_{|k|>J}e^{-\pi k^2/A}
   |w_0+w_1V_1+w_2V_2|
 \le C M_P A^{-1/2}(1+|c|+A^{-1})^2
       (1+A^{3/2})e^{-\pi J^2/(2A)}.
$$

Thus $J=O(1+\sqrt A\sqrt{b+H+1})$ suffices on that side.
Use the primal side when $A\ge1$, and the dual side when $A<1$.
Either choice retains only $O(1+\sqrt{b+H+1})$ terms. Their indices
have polynomial bit length, even when $q_0$ is numerically large.
Evaluate rational phases modulo one, positive square roots, $\pi$ and
exponentials to $b+H+O(\log(b+H+2))$ guarded bits. Large positive real
exponents may be discarded using certified upper bounds. This is a
deterministic $\mathrm{poly}(L+b)$ bit-cost evaluator for the actual
fixed-$P$ weighted sum. It includes $P=0$, where $A=\eta>0$.

This pointwise algorithm is also consistent with the more general
[normalized Gaussian evaluator](rational-gaussian-theta-acquisition.md).
It is a direct one-dimensional construction, not an assumed oracle.

## 3. The remaining shared cost

The outer coordinate Gaussian yields a certified $P$ window of radius
$O(1+\gamma^{-1/2}\sqrt{b+H+1})$ about $\mu$, after increasing $H$
for the polynomial weight and the preceding moment bound. Its number
of integer positions can be exponential in the binary input length.
For the broad coordinate atoms actually used on a factor interval of
width $\Theta(\sqrt N)$, $\gamma^{-1/2}=\Theta(\sqrt N)$.
Enumerating this window and using the paid pointwise evaluator therefore
has an upper bound $\sqrt N\,\mathrm{poly}(n+b)$, not a polynomial
bound in $n=\mathrm{bitlength}(N)$.

For nonzero $P$ in the original target, $A\ge\kappa P^2$. The primal
window is very short, but its center retains the nearest quotient
$c(P)\approx N/P$ in the broad-atom regime. The dual absolute window
has scale $\sqrt A\approx\sqrt\kappa\,|P|$. Summing such dual window
bounds over the broad $P$ window can instead cost
$N\,\mathrm{poly}(n+b)$ explicit terms. For the normalized positive
dual envelope $A^{-1/2}e^{-\pi k^2/A}$, omitting all but a window
$|k|\le c_0\sqrt A$ leaves a positive constant mass for any fixed
$c_0$ as $A$ grows. This explains the width in an absolute-tail rule;
it is not a lower bound for cancellation-based evaluation.

A favorable diagnostic exposes the arithmetic still present. Fix
$P>0$ and remove the $Q$-coordinate Gaussian, so $\eta=0$ only in
this single-coordinate identity. Then

$$
 \sum_Q e^{-\pi\kappa(PQ-N)^2}
 =\frac1{P\sqrt\kappa}\sum_k
   e^{-\pi k^2/(\kappa P^2)}e^{2\pi iNk/P}.
$$

Group $k=r+jP$, $0\le r<P$. Poisson summation of the resulting
periodic Gaussian gives

$$
 \frac1{\sqrt\kappa}\sum_j e^{-\pi(j+r/P)^2/\kappa}
 =\sum_{h\in\mathbb Z}e^{-\pi\kappa h^2}e^{2\pi ihr/P}.
$$

The complete residue sum therefore returns
$\sum_{h\equiv-N\pmod P}e^{-\pi\kappa h^2}$. Its constant mode is
exactly $[P\mid N]$. Grouping the dual frequencies has recovered the
original divisibility condition; it has not acquired its sum over the
factor-prefix interval. Setting $\eta=0$ is not asserted to preserve
the full double sum: its unweighted $P=0$ slice would no longer be summable.

The next missing operation is a shared contraction of the actual
$A(P),c(P),R(P)$ family, with every original coordinate weight retained.
Their rational descriptors have polynomial length, but their phase
and Gaussian coefficients depend reciprocally on $P$ and are not one
fixed quadratic form in $(P,k)$. No polynomial total-cost bound or
new factoring algorithm is proved by this Poisson identity. The window
counts above concern explicit enumeration and absolute-tail control;
they do not exclude a different shared representation or analytic
cancellation algorithm.
