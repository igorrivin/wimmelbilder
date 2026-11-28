# A quadratic feedback map with an exact order model

There is an explicit coefficient-ratio update that becomes a power map after a change of variable. This gives an exact finite-depth hitting law, including examples with a growing absorbing set. It also identifies precisely when this particular update has no useful local zeros. It does not analyze the general $L=6,12$ residual feedback used in the large experiments.

## 1. Full-power reversed-ratio feedback

Fix an integer $E\ge1$. Over an odd prime field, acquire the **full** quadratic power

$$
(1+X)^E=A_E(c)+B_E(c)X\pmod{X^2-c}.
$$

The operation studied here is

$$
\Psi_E(c)=c\left(\frac{B_E(c)}{A_E(c)}\right)^2.
$$

Equation (1).

This reverses the coefficient ratio and does not remove the endpoints. Both differences matter: (1) is not the archived first-two-coefficient rule for $(1+X)^N-1-X^N$. The full power can nevertheless be obtained from that residual by adding back its two known endpoints when $E=N$.

The public version over $\mathbb Z/N\mathbb Z$ first checks the gcds of $c,A_E,B_E$ with $N$. A proper gcd is a factor. A whole-modulus zero coefficient is inconclusive for this factor-only operation and is not inverted. On a complete coefficient-unit miss, (1) is defined with one inverse, a square and products. The quotient dimension is 2; a binary modular power uses $O(\log E)$ quadratic-ring multiplications. No local field or root is needed by this computation.

Choose $x$ with $x^2=c$ in the quadratic splitting field, and suppose $c\ne1$. Define

$$
z=\frac{1+x}{1-x}.
$$

The two evaluations of the quotient give

$$
A_E+B_Ex=(1+x)^E,\qquad A_E-B_Ex=(1-x)^E.
$$

If $A_E\ne0$, take $x'=xB_E/A_E$. Then $(x')^2=\Psi_E(c)$, and

$$
\frac{1+x'}{1-x'}
 =\frac{A_E+B_Ex}{A_E-B_Ex}
 =z^E.
$$

Equation (2).

The hypotheses $1-x\ne0$ and $A_E\ne0$ make every displayed denominator nonzero. The factor $A_E-B_Ex=(1-x)^E$ is nonzero as well. Replacing $x$ by $-x$ replaces $z$ by $z^{-1}$, so the square $c$ identifies inverse pairs. Equation (2) is a semiconjugacy on that quotient, not a mixing assertion.

[CayleyFeedback.lean](../formalization/Wimmelbilder/CayleyFeedback.lean) proves the square update, the rational identity, the power identity under the two coefficient-evaluation hypotheses, and the iterated identity $z_t=z_0^{E^t}$ along admissible steps. It was checked against the pinned Lean/mathlib dependencies without `sorry`, custom axioms or `native_decide`. The coefficient-evaluation hypotheses are explicit; the file does not formalize a polynomial backend or the counting argument below.

## 2. Exact absorbing-set count

Let $\ell$ be an odd prime. If $c$ is a nonzero square other than 1, then $z$ lies in $\mathbb F_\ell^\times$, of order $H=\ell-1$. If $c$ is a nonsquare, then $x^\ell=-x$, hence $z^\ell=z^{-1}$; $z$ lies in the norm-one cyclic group of order $H=\ell+1$.

In either group, $z=1,-1$ are omitted initially. The inverse pair $\{z,z^{-1}\}$ represents one admissible twist, and no other identifications occur. The split twist $c=1$, omitted by this coordinate chart, is a fixed point with

$$
A_E(1)=B_E(1)=2^{E-1}\ne0.
$$

The coefficient $B_E$ vanishes exactly when $z^E=1$, and $A_E$ vanishes exactly when $z^E=-1$. Once a group element reaches $\{1,-1\}$, it remains in that set under subsequent powering. Thus a coefficient zero appears within $t\ge1$ acquisitions exactly when

$$
z_0^{2E^t}=1.
$$

A cyclic group of order $H$ has exactly $\gcd(H,2E^t)$ solutions of this equation. Remove the two excluded elements and identify inverse pairs. For a uniform nonzero local twist, the exact probability of a local coefficient zero by depth $t$ is therefore

$$
\boxed{\quad
b_\ell(E,t)=
\frac{\gcd(\ell-1,2E^t)+\gcd(\ell+1,2E^t)-4}{2(\ell-1)}.
\quad}
$$

Equation (3).

This is an actual basin calculation: it accounts for repeated source-dependent updates, not fresh resampling. For arbitrary $E,N$, it is a *local zero* law. Simultaneous zeros at both prime factors can have gcd $N$, so (3) must not be presented as a general factor-success probability.

The order content is explicit. Repeated application removes precisely the prime-power factors of $H$ supported by $E$; the limiting kernel is the corresponding saturated subgroup. A long walk does not add prime support absent from $E$. This is an exact reduction to familiar order filtering, rather than a new general source-acquisition bound.

## 3. An exact global law when $E=N=pq$

For distinct odd primes $p<q$, neither $p-1$ nor $p+1$ has a common divisor with $N$: the smaller prime $p$ divides neither, and $q>p+1$. Thus

$$
b_p(N,t)=0\quad\text{for every }t.
$$

All smaller-prime coefficients remain units. A local zero at $q$ is consequently always a proper global coefficient gcd. For a uniform initial unit twist, (3) at $q$ is the exact factor probability by depth $t$.

If $p\nmid q^2-1$, that probability is zero at every depth. If $p\mid q-\varepsilon$, where $\varepsilon\in\{1,-1\}$, put $v=v_p(q-\varepsilon)$. An odd $p$ cannot divide both $q-1$ and $q+1$, so the law simplifies to

$$
\boxed{\quad
\Pr(\text{factor by depth }t\mid c\text{ unit})
 =\frac{p^{\min(t,v)}-1}{q-1}.
\quad}
$$

Equation (4).

For $N=5\cdot101$, the rate grows from $4/100$ after one acquisition to $24/100$ after two, then stays there. For $N=13\cdot53$, it is $12/52$ from the first acquisition onward. For $11\cdot17$ and $17\cdot29$, it is zero at every depth. These are predetermined arithmetic controls, not a search for favorable examples or a claim of a new promised factoring class.

Because the smaller-prime zero set is empty, the entire depth-$t$ factor event is already the zero event of the full power with exponent $N^t$ at the original twist. This can replace the intermediate states in this special case, but its exponent has $O(t\log N)$ bits; its binary-power cost is charged accordingly. It supplies no asymptotic speed improvement. For a general exponent with zeros at both primes, collapsing to the final state can lose earlier separating zeros and is not justified by this observation.

Raw initial sampling adds the initial gcd exits in the usual way. Equation (4) itself is conditional on a unit source and includes no such extra opportunity.

## 4. A permanent component for the actual residual rule at $L=2$

A separate exact calculation concerns the endpoint-removed baseline

$$
f_c(X)=(1+X)^N-1-X^N\pmod{X^2-c},
\qquad c'=c(f_0/f_1)^2.
$$

Take $q=p+2$ with $p>3$ prime. This is only a mechanism control: the public identity $N+1=(p+1)^2$ already factors every such input by an integer square root.

At $p$, put $\chi=\left(\frac cp\right)$. Frobenius gives

$$
f_c(X)=(1+2\chi)(c+X)\pmod{p,X^2-c}.
$$

Both coefficients are nonzero for every unit $c$, and the update is exactly $c\mapsto c^3$.

At $q$, for any square $c\ne1$, evaluation in the split algebra gives

$$
f_0=-\frac{c}{c-1},\qquad
f_1=\frac{1}{c(c-1)},\qquad
\frac{f_0}{f_1}=-c^2.
$$

At $c=1$, both coefficients equal $-3/4$, also nonzero. The baseline update on this entire square component is $c\mapsto c^5$. Hence every global unit source whose $q$-component is square remains a coefficient miss forever: an exact half of the unit source space.

There is a stronger controlled statement when $q\equiv1\pmod4$. Then $-c^2$ is a square, as is its inverse. Every update using either ordered coefficient ratio and **any integer exponent** preserves the same square component at $q$. The smaller-prime coefficients remain nonzero for every unit source. Random choice among those ratios and exponents cannot remove this component.

This statement concerns only a quadratic coefficient readout. Conductors with $L=2$ have no genuine rectangular $2\times2$ blocks. It does not apply to the $L=6$ controlled models or the large $L=6,12$ measurements, and it makes no claim about richer algebraic readouts. Its purpose is to identify an explicit invariant component, not infer a general obstruction from missed experiments.

## 5. Bounded checks and the next target

Run

```sh
python code/feedback.py sprint-checks --output code/results/feedback-new-sprint.json
```

The saved [feedback-sprint-checks.json](../code/results/feedback-sprint-checks.json) uses independent pair arithmetic modulo $x^2-c$. It checks 2,070 Cayley identities, 192 exact basin laws on eight small primes and six fixed exponents, twelve semiprime depth laws, and the residual cubic/quintic identities on five fixed twin pairs. No large local table or new large-input experiment is constructed. These computations check the formulas; they are not Lean proofs of (3) or (4).

The useful distinction is now exact. Some coefficient feedback is conjugate to ordinary order filtering, whose basin can be counted without a mixing assumption. Other residual feedback can have an invariant component even under many allowed controls. A productive next candidate should either prove that its target basin has substantial mass outside such components or show a public operation that changes the invariant. The controlled-path probability theorem remains conditional on proving the requisite paths; neither the finite $L=6$ tables nor these quadratic identities supply general reachability.
