# Closing the retuned descent at its ledger threshold

The fixed algorithm in the
[retuned descent proof](retuned-descent-parameters.md) already admits
the complete expected-work bound

$$
 L_N[1/3,C_{\mathrm{crit}}],\qquad
 C_{\mathrm{crit}}=\frac{32880}{1-2^{-1/3}},\qquad
 159379<C_{\mathrm{crit}}<159380.
$$

In particular $L_N[1/3,159380]$ is an explicit integer-constant
bound. This sharpens the earlier displayed $200000$ by closing
the same proved ledger more tightly. It changes no executable
parameter, source distribution, certificate, recursive call or
readout. It is not a new growth exponent or an improvement
attributed to the order-fiber reader.

A subsequent [parameter audit](minimal-shape-parameter-retuning.md)
changes the actual private-shape constant and the value cap. Its
different ledger gives $L_N[1/3,24120/(1-2^{-1/3})]$.
The present note retains the exact closure of the earlier fixed
$\kappa=16384$ program.

The endpoint notation denotes an upper bound
$\exp((C_{\mathrm{crit}}+o(1))\Lambda(N))$, where
$\Lambda(N)=(\log N)^{1/3}(\log\log N)^{2/3}$. The proof below
obtains it for one fixed algorithm by considering every fixed
strict comparison constant. It does not apply a zero-slack
induction at the endpoint.

## 1. The unchanged complete recurrence

Keep every executable choice of the retuned construction, including

$$
 \kappa=16384,\qquad q_*=8192,\qquad b_0=100,\qquad
 J=2^{m_b^2},
$$

its degree and scale formulas, coefficient windows, search and
storage caps, preprocessing, original character certificate and
algebraic square-root reconstruction. Keep the actual recursive
input caps

$$
 b_s(N)=\lceil\sqrt{2N}\rceil,\qquad
 b_v(N)=\lceil N^{1/4096}\rceil.
$$

Every recursive input is also checked to be strictly smaller than
the current input. The persistent finite backup and outer factor
worklist remain those of the
[all-integer bootstrap](recursive-factorization-bootstrap.md#3-closing-the-recursion-uniformly).

The complete, uniformly conditional ledger already proved in
the retuned note has

$$
 a_0=82244,\qquad a_1=32880,\qquad a_2=82042,
 \qquad \log f_i(N)\le(a_i+o(1))\Lambda(N).
$$

Here $f_0$ charges direct work, and $f_1,f_2$ charge the two
families of actual recursive calls. The ledger includes failed
trees and proposals, retained data, sequential field scans,
character arithmetic, coefficient expansion and root reconstruction.
Epoch success, restarts and the polynomial-size outer worklist
are handled by the existing conditional-cost proof. No relation
oracle, unpriced algebraic root, or unspecified polynomial degree
is substituted for a priced operation.

For a nondecreasing comparison scale $\phi(N)\sim\Lambda(N)$,
the child ratios are

$$
 \frac{\phi(b_s(N))}{\phi(N)}\longrightarrow2^{-1/3},\qquad
 \frac{\phi(b_v(N))}{\phi(N)}\longrightarrow\frac1{16}.
$$

The same strong-induction argument therefore closes for every
fixed real $C$ satisfying

$$
 a_0<C,\qquad a_1+2^{-1/3}C<C,\qquad a_2+C/16<C.
$$

These are precisely the three comparisons being optimized here.
The earlier estimates defining the $a_i$ are not being reoptimized.

## 2. Exact minimization and the least integer constant

The threshold for the three strict comparisons is

$$
 \max\left\{82244,
       \frac{32880}{1-2^{-1/3}},
       \frac{16\cdot82042}{15}\right\}.
$$

For $C>32880$, the middle strict inequality is equivalent to

$$
                      P(C):=2(C-32880)^3-C^3>0.
$$

This equivalence follows by cubing positive quantities; it requires
no decimal approximation to the cube root. Moreover, it is exactly
equivalent to $C>C_{\mathrm{crit}}$. Exact integer arithmetic gives

$$
 \begin{aligned}
 P(159379)&=-18\,830\,937\,941<0,\\
 P(159380)&=976\,328\,000>0.
 \end{aligned}
$$

Thus $159379<C_{\mathrm{crit}}<159380$. The other two thresholds
are smaller than $159379$. At the candidate integer, their strict
slacks can be checked without division:

$$
 159380-82244=77136>0,\qquad
 15\cdot159380-16\cdot82042=1\,078\,028>0.
$$

Hence $159380$ is the least integer satisfying all three ledger
comparisons. No smaller integer can pass the middle comparison.
This is a finite integer calculation, not a numerical factoring
experiment or a new analytic estimate for the source.

## 3. The endpoint belongs to the same fixed algorithm

The comparison constant $C$ occurs only in the cost analysis.
It is not an input to the executable degree, scale, proposal,
certificate, child-call or fallback formulas. In particular,
changing $C$ does not change which fields, rows or roots are
acquired. All analytic source parameters used by the retuned
construction have already been fixed independently of it.

For each fixed $C>C_{\mathrm{crit}}$, the three comparisons
have positive slack. As in the bootstrap proof, first choose a
threshold beyond which that slack absorbs the uniform $o(1)$
terms, epoch factors and polynomial overhead. Then choose a finite
comparison multiplier covering the finitely many smaller inputs.
The same total backup algorithm makes those finite expected costs
finite. Neither threshold nor comparison multiplier is an oracle
used by the program.

Consequently, for this one fixed complete algorithm and every
$\varepsilon>0$, there is a finite $A_\varepsilon$ such that
its expected work $T(N)$ is bounded eventually by

$$
 T(N)\le A_\varepsilon
     \exp\bigl((C_{\mathrm{crit}}+\varepsilon)\phi(N)\bigr).
$$

Divide logarithms by $\Lambda(N)$ and take the limit superior.
Since $\phi/\Lambda\to1$ and
$\log A_\varepsilon/\Lambda\to0$, this gives

$$
 \limsup_{N\to\infty}\frac{\log T(N)}{\Lambda(N)}
       \le C_{\mathrm{crit}}+\varepsilon.
$$

The inequality holds for every positive $\varepsilon$, proving
the stated $C_{\mathrm{crit}}+o(1)$ upper bound. There is no
substitution of an input-dependent $\varepsilon$ into a nonuniform
algorithm, and no assertion of strict slack at $C=C_{\mathrm{crit}}$.

This is the optimal closure threshold of the displayed ledger.
It is not a lower bound on the actual running time, an optimality
claim for all parameter choices, or a claim about all factoring
algorithms. The underlying arithmetic input remains the same
reviewed multilevel source and its previously recorded analytic
repair. The constant sharpening is an ordinary complexity proof,
not a new Lean verification of that source.

## 4. Why the new readout is not the cause of this improvement

The [order-fiber reader](order-fiber-square-readout.md) is polynomial
on an explicitly supplied field and enough independent global square
roots. The retuned descent does not currently supply that package:
its original character certificate and elimination acquire the
square products used by its existing reconstruction, not the required
independent root-bearing directions in one common acquired order.
Thus the new reader is not a drop-in replacement at a proved source
rate.

Even granting deletion of the old character routines and root
reconstruction would not change the present three dominant
coefficients. With $r=101$, $s=32879$ and $v=49162$, their separate
direct-work coefficients are $28$ and $12r+100=1312$, whereas
the dominating direct term is $s+v+2r=82243$. The two recursive
call coefficients remain unchanged.

The [signed S-unit variant](s-unit-relation-readout.md) already
avoids the original character certificate and algebraic square-root
expansion. It retains the paid source searches and uses a published
relation algorithm whose polynomial degree is not numerically priced
in this ledger. It therefore does not justify replacing a ledger
entry by a new explicit smaller constant.

The binding comparison is the rational-coordinate recursive term
$32880+2^{-1/3}C<C$. A further improvement of this fixed ledger
must reduce its charged coefficient or the proved child scale, or
reprove how those calls are counted. The coefficient contains the
actual private-shape attempt count; improving that acquisition
law while retaining its private-root and child-incidence guarantees
would affect a charged bottleneck.

For a growth-exponent improvement, the separate
[algebraic-value analysis](algebraic-value-acquisition-scale.md)
still applies even after removal of the square certificate. Its
concrete open operation is joint acquisition of the rational
smoothness, modular-window, roughness and actual field-value
smoothness predicates for the same prescribed parent and field.
It requires a paid joint sampler or exact counts, not a fresh
unrelated smooth integer. Neither that operation nor a new
global-root source is acquired by the constant calculation here.
