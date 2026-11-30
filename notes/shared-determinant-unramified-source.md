# A polynomial source with an everywhere-unramified square class

The acquired [square-ideal source](shared-determinant-even-ideal-source.md)
admits a further polynomial-cost correction. It produces a totally
positive aggregate $`\gamma`$, an explicit invertible ideal
$`I\subseteq\mathbb Z[\alpha]`$ with $`I^2=\gamma\mathbb Z[\alpha]`$,
and a quadratic algebra $`K[Z]/(Z^2-\gamma)`$ unramified at every
finite place and split at every real and dyadic place. This applies
already to two nodes and a quintic field.

The construction does not assert that $`\gamma`$ is a square in $`K`$.
The remaining quadratic character belongs to the ordinary ideal
class group. Its vanishing probability under the actual source is
not proved.

## 1. The sixteen-cell source, including all failed epochs

Let $`N=pq`$ for distinct odd primes, let $`n=\mathrm{bitlength}(N)`$,
fix even $`m\ge2`$, and put $`k=m-1`$, $`d=2m+1`$. Require

$$
                    N\ge2^{200},\qquad N\ge256n(k+1).
$$

If the first guard fails, trial division is a fixed finite fallback.
If the second fails, it tries fewer than $`16\sqrt{n(k+1)}`$
candidate divisors. Both branches have polynomial bit work in
$`(n,k)`$, including the fixed finite constant.

In the guarded range the interval
$`\mathcal P=\{a\text{ prime}:N/2<a<N\}`$ has

$$
                         S=|\mathcal P|\ge N/(8n).
$$

This is the same explicit prime-interval estimate as in the
[full-size prime source](full-size-prime-seed-source.md).
Every such prime is an $`N`$-unit. The interval is never listed.
Acquire $`v`$ uniformly in $`\mathcal P`$ by uniform integer
rejection with exact primality testing; its mean number of proposals
is at most $`4n`$.

For each reached row $`i=1,\ldots,k`$, make at most

$$
             L_{\rm cap}=128n\,\mathrm{bitlength}(2k)
$$

fresh uniform private proposals $`h\in\{1,\ldots,N-1\}`$.
Accept precisely when the least residue $`u=vh^2\bmod N`$ is
a prime in $`(N/2,N)`$, differs from all previous labels, and
satisfies $`u\equiv v\pmod8`$. Retain $`h`$ privately.
On a row timeout discard the whole epoch and restart with a new
denominator. Do not preempt this version by a gcd of $`h`$:
nonunit $`h`$'s cannot produce an eligible prime and are rejected.

For the proof only, partition $`\mathcal P`$ by its four square
classes modulo $`N`$ and its four odd residue classes modulo eight.
A largest one of these sixteen cells has at least $`S/16`$ primes.
A uniform $`v`$ belongs to this cell with probability at least
$`1/16`$. The finite guard gives $`S\ge32(k+1)`$; conditional
on any reached row with such a denominator, at least

$$
                         S/16-k\ge S/32
$$

new primes remain. Each has exactly four preimages under
$`h\mapsto vh^2`$, so the proposal probability is at least
$`1/(64n)`$. The conditional timeout probability is at most

$$
 \exp\bigl(-2\,\mathrm{bitlength}(2k)\bigr)<1/(2k).
$$

Consequently a good denominator completes every row with probability
at least $`1/2`$, and each epoch returns a batch with probability
at least $`1/32`$. Bad denominators have the same finite caps.
This is a direct source proof; there is no post-rejection of an
entire old batch and no prime equidistribution in residue classes.

If $`P(n)`$ bounds the polynomial bit work of primality testing,
modular arithmetic and exact range sampling, the unconditional
mean epoch work is

$$
 O\left(nP(n)+kn\log(2k)\bigl(P(n)+kn\bigr)\right).
$$

Fresh epochs multiply this by at most $`32`$. This charges every
rejection, including unsuccessful epochs. Subsequent public gcd
exits can only reduce time to a batch or factor.

For fixed $`v`$, conditional on completion, the public labels are
uniform ordered distinct samples from the joint square/residue cell
of $`v`$, excluding $`v`$. The returned $`v`$ has its actual
completion-weighted law. Conditional on the entire public transcript,
the saved roots retain all $`4^k`$ independent equally likely
choices: replacing any accepted root by another root of the same
public square changes no acceptance decision. All later operations
below are public.

Set $`a_1=v,a_{i+1}=u_i`$. Thus every $`a_i\equiv a_1\pmod8`$.
Test each nonzero difference by gcd with $`N`$. A nonunit yields
a proper factor because its absolute value is less than $`N`$.
On continuation all differences are $`N`$-units.

## 2. Even CRT lifts and the monic field

Define

$$
 L(X)=\prod_i(X-a_i),\quad L_i=L/(X-a_i),\quad D_i=L_i(a_i).
$$

Acquire the auxiliary odd prime $`\ell>144d^2`$, avoiding $`N`$
and every difference, using the polynomial sieve of the
[determinant source](shared-determinant-target-source.md).
Its bit length is $`O(\log(n+1)+\log(m+1))`$.
The [irreducible square-value sampler](irreducible-square-values.md)
returns a monic irreducible $`h\in\mathbb F_\ell[X]`$ of degree
$`d`$, and $`\bar s_i\ne0`$, with

$$
                            h(a_i)=D_i^2\bar s_i^2.
$$

It has acceptance at least $`1/(2d)`$, with polynomial work per
proposal. In particular its character expansion is a proof, not
an exponentially enumerated implementation.

Let $`t_i^0=[(\bar s_i-1)N^{-1}]_\ell`$. Of
$`t_i^0,t_i^0+\ell`$, choose the odd integer $`t_i`$, and set

$$
                              s_i=1+Nt_i.
$$

Then

$$
 0<s_i<2N\ell,\qquad s_i\equiv1\pmod N,\qquad
 s_i\equiv\bar s_i\pmod\ell,\qquad 2\mid s_i.
$$

These conditions are compatible because $`N,\ell`$ are odd.
Every $`s_i`$ is a unit modulo $`N\ell`$. No $`s_i`$ is factored.
Use the exact positive targets $`D_i^2s_i^2`$, and put

$$
 F_*=\sum_i D_i s_i^2L_i,\qquad S_*=\sum_i s_iL_i,\qquad
 R=(S_*^2-F_*)/L.
$$

Monic division gives $`R\in\mathbb Z[X]`$, $`\deg R\le m-2`$:
the remainder has degree below $`m`$ and vanishes at all $`m`$
distinct nodes.

Lift $`(h-F_*)/L`$ to a monic degree-$`m+1`$ polynomial $`Q_0`$
with all other coefficients in $`[0,\ell-1]`$. As in the
square-ideal source, add $`\ell c_0L`$, $`0\le c_0<N`$,
to arrange a root at zero modulo $`N`$. This is possible because
$`\ell L(0)`$ is an $`N`$-unit. A proper gcd of the derivative
with $`N`$ is a factor exit; if that gcd is $`N`$, add $`\ell XL`$.
This changes the derivative at zero by the unit $`\ell L(0)`$.

The resulting $`F_{\rm pre}=F_*+LQ`$ is monic of degree $`d`$;
$`Q`$ has nonnegative coefficients, exact degree $`m+1`$, and
leading coefficient one. It has the exact targets, reduces to
$`h`$, and has a simple root at zero modulo $`N`$.

## 3. The negative-unit prescription and the real correction

Set

$$
 P=\prod_{i<j}|a_i-a_j|,\qquad s=\prod_i s_i,\qquad M=Ps.
$$

Here $`\gcd(M,N\ell)=1`$, even though $`M`$ is even. Divide
the following polynomial, with the indicated plus sign:

$$
                             Q-R+1=LT+E,\qquad\deg E<m.
$$

Using the acquired inverse of $`\ell N\bmod M`$, choose the
coefficients $`0\le U_j<M`$ such that $`E_j+\ell NU_j`$ is
divisible by $`M`$, and put $`V=(E+\ell NU)/M`$.
Then

$$
 F_0=F_{\rm pre}+\ell NLU=S_*^2+LJ_0,\qquad
                            J_0=-1+LT+MV.
$$

This preserves the targets, monicity, reduction modulo $`\ell`$,
and all coefficients modulo $`N`$. Its quotient
$`Q_1=Q+\ell NU`$ remains coefficientwise nonnegative.
The correction degree is at most $`2m-1<d`$.

For the real correction use the actual residue amplitudes

$$
 C=\max_i |D_i|s_i^2,\quad B=mC,\quad c=\ell NM,\quad
 \nu=1+\left\lfloor\frac{Q_1(N)+B}{c}\right\rfloor.
$$

Define

$$
 F=F_0-c\nu L=S_*^2+LJ,\qquad
 J=-1+LT+MV_1,\qquad V_1=V-\ell N\nu.
$$

Every earlier target and congruence is preserved. Moreover
$`Q_1(x)-c\nu<-mC`$ for $`x\in[0,N]`$.
After sorting the nodes, an interval on which $`L<0`$ is
$`(a_j,a_{j+1})`$ with odd $`j`$. In

$$
                    F_*(x)/L(x)=\sum_i D_i s_i^2/(x-a_i)
$$

the two adjacent terms are negative. Every other denominator
has absolute value greater than one, so the remaining sum is
at most $`(m-2)C`$. Thus $`F>0`$ wherever $`L<0`$.
No node is a root, and $`L>0`$ outside the node hull.

The final $`F`$ is monic and irreducible over $`\mathbb Q`$
because its reduction is $`h`$. For $`K=\mathbb Q(\alpha)`$,
$`F(\alpha)=0`$, and $`\mathcal O=\mathbb Z[\alpha]`$, set

$$
                  \gamma=L(\alpha)=\prod_i(a_i-\alpha).
$$

The equality uses even $`m`$. This nonzero integral element is
totally positive. The nonzero polynomial $`S_*`$, of degree
below $`d`$, also has $`S_*(\alpha)\ne0`$. The root identity is

$$
                    S_*(\alpha)^2=-\gamma J(\alpha).
$$

## 4. An acquired square ideal with the adjusted sign

The exact norm and integer relation remain

$$
 D=\mathrm{Norm}_{K/\mathbb Q}(\gamma)=P^4s^2,\qquad M^4=Ds^2.
$$

The multiplication matrix of $`\gamma`$ in the written order
and its adjugate acquire $`w\in\mathcal O`$ with $`\gamma w=D`$.
Put $`W=ws^2`$, so $`\gamma W=M^4`$, and abbreviate
$`T_\alpha=T(\alpha)`$, $`V_\alpha=V_1(\alpha)`$,
$`J_\alpha=J(\alpha)`$. With

$$
                Z=MV_\alpha,\qquad B_0=1+Z+Z^2+Z^3,
$$

the geometric sum gives the literal certificate

$$
                1=-J_\alpha B_0+
                      \gamma(T_\alpha B_0+WV_\alpha^4).
$$

Together with $`S_*(\alpha)^2=-\gamma J_\alpha`$, this proves

$$
 I=(\gamma,S_*(\alpha))\mathcal O,\qquad
                              I^2=\gamma\mathcal O.
$$

The ideal is invertible with inverse $`\gamma^{-1}I`$.
An integer HNF of the two multiplication matrices gives its
actual basis. No maximal order, factorization of $`M`$, or
class-group computation is part of this acquisition.

## 5. Every finite place, with both dyadic cases included

Use the maximal order only for the proof of local properties.
Let $`\mathfrak p`$ divide $`\gamma`$, with underlying rational
prime $`p`$. Some $`a_i-\alpha`$ lies in $`\mathfrak p`$, so
$`p\mid F(a_i)=D_i^2s_i^2`$, whence $`p\mid M`$.
The identity for $`J`$ therefore gives $`J_\alpha\equiv-1`$
modulo $`\mathfrak p`$; in particular it is a local unit and

$$
               v_{\mathfrak p}(\gamma)
                         =2v_{\mathfrak p}(S_*(\alpha)).
$$

If $`p`$ is odd, $`-J_\alpha\equiv1\pmod{\mathfrak p}`$
is a square in the completion by Hensel's lemma. The root
identity makes $`\gamma`$ a local square there. At any odd
place not dividing $`\gamma`$, the polynomial $`X^2-\gamma`$
has unit discriminant $`4\gamma`$, so its quadratic algebra
is either split or the unramified quadratic extension.

Now let $`\mathfrak p\mid2`$, put $`e=v_{\mathfrak p}(2)>0`$,
and normalize the valuation to take integer values. First suppose
$`\mathfrak p\mid\gamma`$. Write $`x_i=\alpha-a_i`$ and
$`r=\min_i v_{\mathfrak p}(x_i)`$. All $`x_i`$ are integral
and nonzero. Because $`8\mid a_i-a_j`$, if $`r<3e`$ the
ultrametric inequality forces every $`v_{\mathfrak p}(x_i)=r`$.
The even $`s_i`$ then imply

$$
 v_{\mathfrak p}(S_*(\alpha))\ge e+(m-1)r,\qquad
 mr=v_{\mathfrak p}(\gamma)
        =2v_{\mathfrak p}(S_*(\alpha)).
$$

This would give $`0\ge2e+(m-2)r>0`$, impossible for
every $`m\ge2`$. Consequently

$$
 v_{\mathfrak p}(\gamma)\ge3me>2e,\qquad
 v_{\mathfrak p}(M)
       \ge\left(3\binom m2+m\right)e>2e.
$$

It follows from $`J_\alpha+1=\gamma T_\alpha+MV_\alpha`$
that $`v_{\mathfrak p}(J_\alpha+1)>2e`$. Thus
$`-J_\alpha`$ is a square and so is $`\gamma`$.

If instead $`\mathfrak p\nmid\gamma`$, every $`x_i`$ is a unit.
The same node congruence gives

$$
 \frac{\gamma}{x_1^m}
       =\prod_i\left(1+\frac{a_1-a_i}{x_1}\right)
                                \in1+8\mathcal O_{K_{\mathfrak p}}.
$$

As $`m`$ is even and $`3e>2e`$, this also makes $`\gamma`$
a square in $`K_{\mathfrak p}`$.

The precise Hensel input used in both dyadic cases is
$`v(u-1)>2v(2)\Rightarrow u\in K_{\mathfrak p}^{\times2}`$.
It follows by applying [Conrad, Hensel's Lemma, Section 9,
Theorem 9.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf)
to $`X^2-u`$ at $`1`$; this theorem covers arbitrary complete
nonarchimedean fields, including ramified dyadic completions.
No completion or local square root is computed by the source.

Thus $`K[Z]/(Z^2-\gamma)`$ is unramified at every finite
place and split above two. Total positivity makes it split at
every real place as well. These assertions include index primes
and require no squarefree discriminant or computed maximal order.
For $`m=2`$, the dyadic bounds are respectively $`6e`$ and
$`5e`$, so the same construction already works in degree five.

## 6. Bit work, exact private readout and the remaining class

Put $`H=n+\log(2m)+\log\ell`$. The even CRT lifts add only
one bit to the previous bounds. The integer $`M`$ has
$`O(m^2H)`$ bits; all coefficients of the final degree-$`2m+1`$
polynomial have the conservative $`O(m^2H)`$ bit bound.
Monic divisions, coefficientwise inverses, the floor shift,
adjugates and HNF have polynomial dimensions and bit lengths.
The seed source and finite-field sampler have the finite
probability and work bounds proved above. The complete
source-or-factor mean work is therefore $`\mathrm{poly}(n,m)`$.
No determinant, discriminant, target or order index is factored.

The polynomial rational-algebra square test and extraction from
the [square-ideal source](shared-determinant-even-ideal-source.md)
still apply to this explicit expanded $`\gamma`$. If
$`\beta^2=\gamma`$, integrality and the trace-dual identity give
$`A(\alpha)=F'(\alpha)\beta\in\mathbb Z[\alpha]`$.
The acquired derivative unit makes $`A(0)/F'(0)`$ a legal
public square root of

$$
                       \psi(\gamma)=v^m\prod_{i=1}^k R_i.
$$

Divide by $`v^{m/2}`$ and compare with the saved
$`\prod_i h_i`$. Its parity is the nonzero all-ones vector on
the original seeds, so the full private fibers give factor
probability exactly $`1/2`$, conditional on a public square
certificate. Neither the mod-eight predicate nor any field
correction uses the saved roots beyond their public squares.

If $`\gamma`$ is not a global square, $`K(\sqrt\gamma)/K`$
is a nontrivial everywhere-unramified quadratic extension, with
the real places included. By [Kedlaya, Class Field Theory,
Definition 2.1.2 and Theorem 2.1.3](https://kskedlaya.org/cft/sec_hilbert.html),
it corresponds to a nonzero character of the ordinary ideal
class group,

$$
             \mathrm{Cl}(K)/2\mathrm{Cl}(K)\longrightarrow\{\pm1\}.
$$

Its possible character rank equals the rank of $`\mathrm{Cl}(K)[2]`$.
In particular odd class number would force the tested class to
vanish. This character is not asserted to be the class of the
displayed ideal $`I`$, and no class number, maximal order or
class-group character is acquired or sampled uniformly here.

Let $`\mu_{N,m}`$ be the complete trial mean, including a negative
square test, and let $`\sigma_{N,m}`$ be its raw probability of
returning a globally square aggregate before the private comparison.
Earlier factor exits are excluded from that event and only help
termination. Fresh repetitions give work at most
$`2\mu_{N,m}/\sigma_{N,m}`$ when $`\sigma_{N,m}>0`$.
The proved improvement is a polynomially acquired source whose
remaining square class is everywhere unramified, with every
dyadic and real place split. No lower bound on this particular
source's global-square probability or improved complete factoring
bound is asserted.

The [Lean companion](determinant-local-square-formalization.md)
checks the actual negative prescription, its square-ideal certificate,
the factor-product identity modulo eight, and the equal-depth
valuation contradiction. Hensel lifting, class field theory,
the source law and complete expected work remain ordinary proofs.
