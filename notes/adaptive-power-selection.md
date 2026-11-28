# An adaptive trace selector with an exact acquisition bound

A parameter chosen from the current sample need not come from a small fixed catalog. That alone does not ensure useful acquisition. This note analyzes one concrete selector drawn from the matrix data proposed in [acquisition-interface.md](acquisition-interface.md). It gives a valid factor-or-positive-relation procedure and a probability bound that retains the dependence between the sample and its selected exponent.

The conclusion is specific: on balanced distinct odd semiprimes, this trace rule is sparse even after retaining both direct scalar gcd exits. It does not bound arbitrary adaptive exponent selectors, coefficient feedback, or a procedure augmented with other sources.

## 1. The public rule and its positive certificate

Given an odd $N\ge3$, sample $u$ uniformly from $1,\ldots,N-1$. Retain a proper $\gcd(u,N)$ before doing other work. For a unit source, set

$$
z=u^N\pmod N,\qquad
w=\mathrm{rep}_N(z+z^{-1})\in\{0,\ldots,N-1\},
\qquad A=w+2.
$$

Equation (1).

Here $\mathrm{rep}_N$ means the least nonnegative representative. This is an actual integer choice of exponent, with $2\le A\le N+1$; it is not a formal field element used as an exponent.

The corresponding small matrix is $T=\mathrm{diag}(u,u^{-1})$. Thus $w$ is the canonical representative of $\mathrm{Tr}(T^N)$, and $u$ is a verified root of $\chi_T$. Taking $(a,b)=(A,1)$ makes the power-spectrum gate genuinely sample-dependent.

For a unit $u$ and integers $a\ge b$, the reciprocal trace satisfies the identity

$$
\bigl(u^a+u^{-a}\bigr)-\bigl(u^b+u^{-b}\bigr)
 =u^{-a}\bigl(u^{a-b}-1\bigr)\bigl(u^{a+b}-1\bigr).
$$

Equation (2).

Since all these matrices have determinant 1, equality of their characteristic polynomials is exactly equality of their traces. Equation (2) turns the matrix gate into a two-channel scalar test.

The public procedure should retain more than the simultaneous gate: compute the gcds of both $u^{A-1}-1$ and $u^{A+1}-1$ with $N$, stopping at the first useful exit. A proper gcd returns a checked factor. A whole-modulus gcd gives a verified positive annihilator $M=A-1$ or $M=A+1$ of the **original** sampled unit. If neither occurs, return a completed miss. Every simultaneous trace collision is captured: if the first factor in the product (2) is a unit, the second must be zero modulo $N$; otherwise its gcd has already supplied a useful exit.

One can share the scalar powering work:

```text
if gcd(u,N) is proper: return that factor
z := u^N mod N
w := least_nonnegative(z + inverse(z) mod N)
A := w + 2
v := u^(A-1) mod N
check gcd(v-1,N), returning a proper factor or the relation A-1
v_plus := v * u^2 mod N
check gcd(v_plus-1,N), returning a proper factor or the relation A+1
otherwise return miss
```

There are two modular powers with $O(\log N)$-bit exponents, one modular inverse, two additional modular products for $u^2$ and $v u^2$, and three gcds including the initial source guard. All returned exponents are positive and have $O(\log N)$ bits. These are polynomial per-attempt costs; the probability of a useful exit is the separate issue below.

[TracePowerSelector.lean](../formalization/Wimmelbilder/TracePowerSelector.lean) proves the reciprocal trace factorization and its power specialization, and proves over a field that equal traces are equivalent to the disjunction of the two scalar root-of-unity conditions. Its hypotheses explicitly require a nonzero base and $b\le a$. The same ring identity follows modulo composite $N$ by clearing only unit denominators; the public gcd and power checks verify their own outputs. The Lean module does not formalize the following probability argument.

## 2. Counting without discarding the source dependence

Assume now $N=pq$ with distinct odd primes

$$
p<q<2p.
$$

Equation (3).

Conditional on $u$ being a unit, write its independent CRT components as $x\in\mathbb F_p^\times$ and $y\in\mathbb F_q^\times$. Let $d=\mathrm{ord}_p(x)$.

The two local trace values in (1) are

$$
w\equiv x^q+x^{-q}\pmod p,
\qquad w\equiv y^p+y^{-p}\pmod q.
$$

Equation (4).

Because $q>p$, the exponent $q$ is coprime to $p-1$. The balanced range also makes $p$ coprime to $q-1$: the only possible positive multiple of the odd prime $p$ strictly below $2p$ is $p$, whereas $q-1$ is even and cannot equal it. Thus both local power maps are permutations of their unit groups.

The map $v\mapsto v+v^{-1}$ has at most two preimages over a field, because its preimages solve $v^2-tv+1=0$. In particular, with $x$ fixed, each value of the $q$-component of the trace in (4) comes from at most two values of $y$.

Let $w_p\in\{0,\ldots,p-1\}$ be the now-fixed $p$-component of the trace. Its canonical global representatives are exactly

$$
w=w_p+p j,\qquad 0\le j<q.
$$

Equation (5).

Each of these $q$ integers has a distinct residue modulo $q$. Hence each value of the integer index $j$ has at most two source preimages $y$. This is the step that handles the canonical CRT carry; replacing $A$ by an independent exponent would not be justified.

The $p$-component of one of the two scalar probes is zero exactly when

$$
d\mid A-1=w+1\quad\text{or}\quad d\mid A+1=w+3.
$$

Since $d\mid p-1$, the step $p$ is invertible modulo $d$. Each of these two congruences selects at most $\lceil q/d\rceil$ indices in (5). Thus, without any independence assumption between the probes or between $u$ and $A$,

$$
\Pr(\text{a $p$-component hit}\mid x)
 \le \frac{4\lceil q/d\rceil}{q-1}.
$$

Equation (6).

The right side may exceed 1 on small orders; it remains a valid upper bound. Duplicate congruences when $d\le2$ only reduce the count.

## 3. A uniform bound for every useful output of this rule

Write

$$
S(h)=\sum_{d\mid h}\frac{\varphi(d)}d.
$$

A cyclic group of order $h$ has $\varphi(d)$ elements of order $d$. Averaging (6), using $\lceil q/d\rceil\le q/d+1$, gives

$$
B_p:=\Pr(\text{a $p$-component hit}\mid u\text{ unit})
 \le \frac{4qS(p-1)}{(p-1)(q-1)}+\frac4{q-1}.
$$

Equation (7).

The same argument with the primes exchanged gives

$$
B_q\le \frac{4pS(q-1)}{(p-1)(q-1)}+\frac4{p-1}.
$$

Equation (8).

Although (3) was used to obtain the two-preimage property, it does not enter the CRT interval counting in any other way.

The elementary inequalities $\varphi(d)/d\le1$ and divisor pairing give

$$
S(h)\le\tau(h)\le2\sqrt h.
$$

Consequently, since $p\ge3$ and $q\ge5$,

$$
B_p+B_q
 \le \frac{22}{\sqrt{p-1}}+\frac8{p-1}.
$$

Equation (9).

Indeed, $q/(q-1)\le5/4$, $p/(p-1)\le3/2$, and $q-1>p-1$.

Every proper factor or global relation from the two scalar probes requires at least one of the component hits counted above. A union bound is therefore sufficient; no independence of the hit events is used. The initial raw gcd succeeds with probability

$$
\nu=\frac{p+q-2}{pq-1}\le\frac1p+\frac1q\le\frac2{p-1}.
$$

Combining this with (9), and using $1/(p-1)\le1/\sqrt{p-1}$, proves the complete raw bound

$$
\boxed{\quad
\Pr(\text{proper factor or positive scalar relation in one attempt})
 \le \min\left(1,\frac{32}{\sqrt{p-1}}\right).
\quad}
$$

Equation (10).

The matrix gate alone is a subset of this event. Thus the bound still holds after replacing the gate by its stronger two-gcd implementation.

For an $n$-bit input, (3) implies $N<2p^2$ and $N\ge2^{n-1}$. Since $p-1\ge p/2$,

$$
\frac{32}{\sqrt{p-1}}<2^{6-n/4}.
$$

Equation (11).

For 2048- and 4096-bit balanced inputs, these analytical bounds are respectively $2^{-506}$ and $2^{-1018}$. No numerical experiment at those sizes was performed for this selector. If independent fresh attempts consist only of this rule, their expected number until a useful output is at least the reciprocal of the upper bound, or infinite if the success probability is zero. This conclusion concerns this specified rule, not the general acquisition target.

## 4. The broader conditional-fiber criterion

The proof isolates a condition that can be checked for another candidate. Suppose an exponent is a fixed integer offset plus the canonical representative of a CRT-local selector, and fix its $p$-source component. If the opposite local map has fibers of size at most $D_q$, while the desired event restricts the exponent to at most $h$ residue classes modulo the order $d$ of the fixed component, then

$$
\Pr(\text{that component event}\mid x)
 \le \frac{hD_q\lceil q/d\rceil}{q-1}.
$$

Equation (12).

Here $h=2$ and $D_q=2$. The corresponding averaged bound is

$$
hD_q\left(\frac{qS(p-1)}{(p-1)(q-1)}+\frac1{q-1}\right).
$$

This is a conditional-fiber criterion, not a general rule for arbitrary adaptive data. A selector with large or concentrated local fibers, a sample-dependent offset not covered by (5), or a genuinely non-CRT-local selection rule needs a new argument. The result does explain why this particular nonlinear but low-fiber trace value does not automatically learn the source's multiplicative order.

## 5. Exact branch controls, not a success-rate experiment

The following elementary computations were checked directly. They are retained together, including the misses; no search grid or large benchmark was run.

| $N$ | $u$ | $w$ | $A$ | $u^{A-1}\bmod N$ | $u^{A+1}\bmod N$ | Output |
|---:|---:|---:|---:|---:|---:|---|
| 77 | 2 | 48 | 50 | 72 | 57 | factor 7 from the second gcd |
| 91 | 9 | 90 | 92 | 9 | 1 | relation $M=93$ |
| 91 | 2 | 69 | 71 | 23 | 1 | relation $M=72$ |
| 143 | 2 | 48 | 50 | 28 | 112 | miss |
| 65 | 8 | 0 | 2 | 8 | 57 | miss |
| 85 | 2 | 40 | 42 | 2 | 8 | miss |

The public procedure and these checks are reproducible with the standard-library-only [trace_power_selector.py](../code/trace_power_selector.py):

```sh
python code/trace_power_selector.py select --N 91 --u 2
python code/trace_power_selector.py check --output code/results/trace-selector-checks.json
```

The saved [trace-selector-checks.json](../code/results/trace-selector-checks.json) includes the six controls, initial-gcd and early-relation branches, public work-cap exits, diagnostic table caps, and malformed-input rejection. The public function takes only $N,u$ and explicit caps. Prime factors are confined to the diagnostic checks.

Two predetermined complete finite models additionally check the correlation argument. For every unit CRT pair $(x,y)$, the checker reconstructs the canonical integer $w$ from the two local traces, predicts both probe gcds using literal multiplicative orders, and compares those predictions with direct modular powers modulo $N$. It checks both conditional fiber bounds separately, with no probe-independence assumption. All 51,720 pairs and 638 conditional source rows passed; the optional third model was not run.

| Diagnostic model | Unit sources | Proper-factor exits | Positive-relation exits | Misses | Simultaneous trace gates |
|---|---:|---:|---:|---:|---:|
| $101\cdot157$ | 15,600 | 2,331 | 67 | 13,202 | 143 |
| $173\cdot211$ | 36,120 | 3,703 | 61 | 32,356 | 119 |

Factor and relation counts use the actual first-useful-exit stopping rule. Trace gates are an overlapping diagnostic category, not an additional success count. The complete joint channel histograms, exact unit/raw fractions, local trace fibers, conditional counts, and first lexicographic public examples of each exit type are retained in the results. These are exact finite checks of the derivation, not estimates of an asymptotic probability. Their fresh runtime was about 0.59 seconds; no historical timing is reused.

The first row shows why useful scalar gcd exits should be retained even when the simultaneous matrix gate fails. The third produces an actual input-dependent annihilator: neither $N-1=90$ nor $N+1=92$ annihilates this source, while 72 does. That individual gain does not contradict (10).

There is also a simple structural sanity check. If $u^2=-1\pmod N$ for odd $N$, then $u$ has order four at every residue prime. Since $N$ is odd, the trace $u^N+u^{-N}$ is zero, so $A=2$. Both probed exponents, 1 and 3, miss at every residue prime. Thus the selector does not force a relation even for every source with a very small known annihilator. A separate small-order prelude can fix this special case; it does not establish a general acquisition law for the remaining sources.

The constructive conclusion is specific. The adaptive rule is explicit, has polynomial work per attempt, and returns only checked factors or positive relations. Its actual source correlation can nevertheless be bounded, showing that it does not meet the required inverse-polynomial acquisition probability on balanced inputs. The next selector must change the mechanism behind this bound, rather than rely solely on the size of its implicit exponent catalog.
