# The integral leading coefficient excludes complementary nonnegative completions

The positive integer coefficient of the trace-one interpolant gives a
stronger height restriction than the cross-product bound alone.
For the actual repaired interleaved source, including its prime-filtered
version, this restriction excludes every natural complementary
nonnegative completion when $k\ge3$. It holds for every positive
multiplier and every compatible positive translation.

The source construction, support-budget theorem and public
height-conditioned sampler remain valid. The new conclusion concerns
their subsequent complementary signature test: making the span small
cannot make that family nonnegative. Other exponent patterns, smaller
actual generated-unit ranks and the direct square-product event are
separate questions.

## 1. Source hypotheses and the integral coefficient

Use the [repaired source](interleaved-gcd-repair-source.md), optionally
with the [prime filter](interleaved-prime-support-budget.md). Write

$$
 s=2k,\qquad
 A_i=M+aw_i,\qquad B_i=A_i+1,
 \qquad \ell=A_1,\quad D=B_k-A_1,
$$

where $a,Q,M$ are positive and

$$
 w_i=Q\bigl(r_i'+4N[i+(2k+1)i^2]\bigr),\qquad
 1\le r_i'<N.
$$

The unfiltered case has $Q=1$. The source preprocessing ensures
$N>256k^4$. Its compact ruler gives

$$
 w_j-w_i>24NQk\quad(i<j),\qquad
 w_k<16NQk^3.
$$

Set

$$
                         \alpha=12aNQk.
$$

Then every gap between distinct $A_i$ exceeds $2\alpha$, and

$$
 D<16aNQk^3=\frac43 k^2\alpha,\qquad
                         \alpha>3072k^5.
$$

Let $\mathcal M(Z)=\prod_i(Z-A_i)(Z-B_i)$.
The actual integral block certificate supplies an integer polynomial
$R_1$ of degree below $s$ with

$$
                         R_1(A_i)=0,\qquad R_1(B_i)=B_i.
$$

This is the trace-one interpolant already acquired by the source.
Interleaving gives $\mathcal M'(B_i)>0$, so its leading
coefficient satisfies

$$
 c_1=[Z^{s-1}]R_1
          =\sum_i\frac{B_i}{\mathcal M'(B_i)}>0.
$$

Since $R_1$ has integer coefficients, $c_1\ge1$.
This conclusion uses the acquired integer certificate; it is not
an assumed lower bound on an arbitrary real interpolant.

## 2. A stronger lower bound for the translation height

In $\mathcal M'(B_i)$ the factor from its own paired node
$A_i$ is one. For every $j\ne i$, the other two factors are
$B_i-A_j$ and $B_i-B_j$. Their absolute values exceed
$\alpha$, because $|A_i-A_j|>2\alpha$ and $\alpha>1$.
They have the same sign, so their product is positive. Hence

$$
                         \mathcal M'(B_i)>\alpha^{2k-2}.
$$

Using $B_i\le\ell+D$ in the literal sum gives

$$
 1\le c_1<\frac{k(\ell+D)}{\alpha^{2k-2}},
 \qquad
                         \alpha^{2k-2}<k(\ell+D).
$$

This replaces the weaker lower bound obtained only from
$K\mid\prod_i A_i,\prod_i B_i$. In particular, its exponent
in the spacing scale is $2k-2$ rather than approximately $k$.

## 3. Comparison with the nonnegative envelope

Consider natural complementary exponents

$$
 e_A=(s+1+r)/2,\qquad e_B=(s+1-r)/2,
 \qquad 3\le r\le s+1,\quad r\text{ odd}.
$$

The [nonnegative-envelope proof](interleaved-complementary-nonnegative-bound.md)
shows that a nonnegative monic constant-one completion of degree
$2s+2$ would require

$$
 \ell\le C_kD^{k-1/2},\qquad
                         C_k=\sqrt{24k^3}\,5^k.
$$

Its derivative and small-$\ell$ cases together give this bound
without an additional hypothesis on $\ell$. Its span guard
$D\ge2s^3$ follows here from the actual ruler and preprocessing.
The proof includes the endpoint $r=s+1$, where the Laurent
trace polynomial has a different leading term.

Since $D\ge1$ and $C_k>1$, this would imply
$\ell+D<2C_kD^{k-1/2}$. Combining it with the integral
coefficient bound and $D<(4/3)k^2\alpha$ gives

$$
 \begin{aligned}
 \alpha^{2k-2}
 &<2kC_kD^{k-1/2}\\
 &<2kC_k\bigl((4/3)k^2\alpha\bigr)^{k-1/2}.
 \end{aligned}
$$

After dividing by the positive power of $\alpha$ and squaring,

$$
                  \alpha^{2k-3}
                   <72k^{4k+3}(400/9)^k.
$$

But the source has $\alpha>3072k^5$. For every $k\ge3$,

$$
 \frac{(3072k^5)^{2k-3}}{72k^{4k+3}(400/9)^k}
   =\frac{3072^{2k-3}}{72(400/9)^k}\,k^{6k-18}>1.
$$

Indeed the power of $k$ is at least one, $400/9<64$, and
$3072^{2k-3}>72\cdot64^k$: this holds at $k=3$, and
incrementing $k$ multiplies its left side by $3072^2$ and
its right side by $64$. This contradicts the required inequality.

## 4. The adjacent labels and exact scope

For $r=1$, the earlier paired-midpoint argument already excludes
nonnegativity. Its Laurent trace polynomial is
$2\mathcal M+1$. At $A_1+1/2$, the first pair contributes
$-1/4$ to $\mathcal M$, while each other pair contributes
at least $15/4$. Thus that trace polynomial is negative for
$k\ge2$, contradicting the nonnegative envelope.

Exchanging the complementary labels changes the sign of the
other Laurent component and preserves these necessary inequalities.
All natural complementary labels are therefore covered.
The exclusion applies even to real completion parameters; it does
not rely on their modular residue or integrality.

The [interior irreducibility proof](interleaved-conic-block-source.md#7-what-the-changed-geometry-does-and-does-not-acquire)
is a different statement. Combining nonnegativity exclusion with
irreducibility rules out the corresponding one-helper field-signature
criterion, but does not rule out a smaller actual generated-unit
rank. The [endpoint irreducibility](interleaved-complementary-endpoints.md)
and [additional-helper search](translated-completion-helper.md)
are treated separately.

The necessary span certificate $D<T_k$ remains mathematically
correct, as does its expected acquisition bound when the public
certificate passes. It is no longer a promising sufficient route
to complementary nonnegative admission: the integral leading
coefficient supplies an incompatible additional requirement for
this entire source. No general factoring lower bound follows.

All statements in this note are ordinary proofs. No numerical
experiment or new Lean claim is used.
