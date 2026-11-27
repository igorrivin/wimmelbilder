# Quadratic tori, character conditioning, and local concentration

A fixed discriminant of negative Jacobi symbol gives two different local
quadratic algebras. This supplies an exact public norm-one sampler and
classical $p\pm1$ order filters. It does not, by itself, selectively
concentrate a local collision source. The distinction can be proved
exactly, including after a fixed public exponent and for the individual
coefficient gcd readout.

Throughout, $N=pq$ is a product of distinct odd primes. A public unit
$D\bmod N$ satisfies $\left(\frac DN\right)=-1$. Write
\[
 \varepsilon=\left(\frac Dp\right),\qquad
 \left(\frac Dq\right)=-\varepsilon,\qquad
 H_p=p-\varepsilon,\quad H_q=q+\varepsilon.
\]
The factors and local symbols are proof parameters, never sampler inputs.
The source exponent $E\ge1$ is fixed before each fresh sample; it may
depend on $N,D$ and old history. No statement below permits silently
selecting $E$ from the same sampled element.

## 1. The exact concentration criterion

Let $\pi_{xy}$ be any normalized nonnegative joint law on finite local
label sets, with marginals $\alpha_x,\beta_y$. Draw two samples
independently from this same joint law. Put
\[
 A=\sum_x\alpha_x^2,\qquad B=\sum_y\beta_y^2,\qquad
 Q=\sum_{x,y}\pi_{xy}^2.
\]
The probability that the two samples agree in exactly one coordinate is
\[
                         s=A+B-2Q.                         \tag{1}
\]
This does not assume independence of the coordinates within a sample.

Since $Q\le A$ and $Q\le B$,
\[
                         |A-B|\le s\le A+B.                \tag{2}
\]
For example, the row bound follows by expanding
$(\sum_y\pi_{xy})^2$ and retaining the diagonal squares.
The [checked finite-weight identities](../formalization/Wimmelbilder/LocalCollisionMass.lean)
prove (1) in subtraction-free semiring form and the rational
nonnegativity and concentration inequalities. Their interpretation as
probabilities of independent draws, and the following normalized Cauchy
argument, are ordinary proofs.

If the marginals are uniform on fixed sets of sizes $a,b$, then
$A=1/a$, $B=1/b$, and Cauchy's inequality gives
\[
 Q\ge\frac1{ab},\qquad
 s\le\frac1a+\frac1b-\frac2{ab}.                            \tag{3}
\]
Equality holds precisely for the independent uniform joint law: equality
in Cauchy forces every cell to have mass $1/(ab)$. Thus adding a coupling
while preserving these uniform marginals cannot improve this iid
pair-mismatch rate.

A useful sufficient target is a public source with
$|A-B|\ge n^{-C}$, where $n=\operatorname{bitlength}N$ and $C$ is fixed.
Then one pair already has inverse-polynomial mismatch probability.
This is sufficient, not necessary: a source can have $A=B$ and still
have positive $s$. A proof must establish the actual law of the public
source; its two local distributions are not freely selectable inputs.

There is also a general rejection bound. Fix an acceptance event of
probability $\eta>0$ for one source draw, and fix the output map whose
pair-mismatch event is being tested. For two independent draws from the
accepted law,
\[
                         s_{\rm accepted}\le s/\eta^2.    \tag{3a}
\]
The numerator is the original pair-success mass restricted to both
acceptances; its normalizing denominator is $\eta^2$. Thus inverse-polynomial
acceptance probability cannot turn an exponentially small base mismatch
rate into an inverse-polynomial one by this conditioning alone. This
statement concerns rejection from the fixed base law and a fixed readout.
It does not apply to an altered output map, joint pool selection, or a
different correlated source, and retained raw factor exits are separate.

## 2. An exact public norm-one sampler

Work in the quadratic algebra
\[
 {\cal A}_D=(\mathbb Z/N\mathbb Z)[T]/(T^2-D),\qquad
 \overline{a+bT}=a-bT,\qquad
 \nu(a+bT)=a^2-Db^2.
\]
An element is a unit exactly when its scalar norm is a unit, and then
$w^{-1}=\overline w/\nu(w)$. Draw $w=a+bT$ by two independent uniform
residues. If its norm is a unit, output
\[
             z=\frac{w}{\overline w}=\frac{w^2}{\nu(w)}.    \tag{4}
\]
Every returned element has norm one.
[QuadraticNormCoordinates](../formalization/Wimmelbilder/QuadraticNormCoordinates.lean)
checks norm multiplicativity and the scaled-coordinate identity over any
commutative ring: supplying a scalar $t$ with $t\nu(w)=1$ proves that
$((a^2+Db^2)t,2abt)$ has norm one. Thus the algebraic step in (4) applies
directly modulo composite $N$ under the verified scalar-inverse hypothesis.
The field rational-coordinate theorem is retained. Finding and checking
that inverse by a gcd algorithm, the finite-field descriptions and the
sampling laws here remain ordinary proofs.

At a prime $\ell$, the algebra is $\mathbb F_\ell\times\mathbb F_\ell$
when $\chi_\ell(D)=1$, and $\mathbb F_{\ell^2}$ otherwise. Its norm-one
group $T_\ell$ is cyclic of order $\ell-\chi_\ell(D)$. In the split case,
(4) is $(u,v)\mapsto(u/v,v/u)$; in the field case it is
$w\mapsto w^{1-\ell}$. In either case its kernel is the scalar group
$\mathbb F_\ell^\times$ and its image is all of $T_\ell$.

Consequently, uniform algebra units map to an exactly uniform element of
\[
                           T_p\times T_q.                 \tag{5}
\]
All fibers have the same size $(p-1)(q-1)$. CRT independence follows from
uniform sampling in the product of the two unit groups, not from an
assumption about subsequent arithmetic selection.

The unit-acceptance probability of the raw pair is
\[
 U=\frac{(p-1)H_p}{p^2}\frac{(q-1)H_q}{q^2}.
\]
One component is split and one is a field, so
$U\ge(2/3)^2(8/9)=32/81>1/3$. Rejection therefore gives expected constant
raw proposals per uniform torus element.

There are useful checked exits before acceptance. A proper norm gcd
already factors $N$. If the norm gcd is $N$, the nonsplit component has
$w=0$. In the split component, a nonzero element of norm zero has both
coefficients nonzero. Thus a further $\gcd(a,N)$ is proper unless $w=0$
at both primes. The global zero is the unique remaining raw pair.
One can therefore retain every nonunit proposal except that zero as a
factor. These exits are separate from all conditional torus laws below;
returning factors instead of rejecting does not change the distribution
conditional on a torus element being returned.

The torus cardinality itself is
\[
                   |T_p\times T_q|
                    =N-1+\varepsilon(p-q).                \tag{6}
\]
An exact value would reveal $|p-q|$ and then the factors from
$(p+q)^2=(p-q)^2+4N$. Equation (6) does not compute the cardinality.
Uniform sampling and compact powering do not supply exact counting.

## 3. The publicly testable torus character

For a local norm-one element define its quadratic character by
\[
                  \kappa_\ell(z)=z^{H_\ell/2}\in\{1,-1\}.
\]
There is a useful public source identity:
\[
               \kappa_\ell(w/\overline w)
                   =\left(\frac{\nu(w)}{\ell}\right).     \tag{7}
\]
For the split algebra, the left side is the quadratic character of $u/v$,
which equals that of $uv$. For the field algebra,
\[
 (w^{1-\ell})^{(\ell+1)/2}
   =w^{-(\ell^2-1)/2}
   =\nu(w)^{(\ell-1)/2};
\]
the intervening value is a sign and equals its own inverse.

Thus the public test
\[
                        \left(\frac{\nu(w)}N\right)=-1
\]
conditions (5) exactly onto
$\kappa_p(z_p)\kappa_q(z_q)=-1$. The predicate is constant on the
Hilbert--90 fibers: multiplying $w$ by a scalar changes its norm by a
square. Every local torus has even order, so its quadratic character is
fair under the uniform distribution. The negative product event has
probability $1/2$, and conditional local marginals remain uniform.

This gives an exact public opposite-character torus sampler, with expected
fewer than six raw proposals if all other proposals are rejected. Proper
factor exits may still be retained. The tested scalar is the norm of the
preimage $w$, not the norm of the returned $z$, which is always one.

For two independent samples from this conditioned source, equality of
local torus elements has mismatch probability
\[
 s_-=\frac1{H_p}+\frac1{H_q}-\frac4{H_pH_q}.                \tag{8}
\]
Indeed the joint law is uniform on a half-sized subset, so its squared
mass is $2/(H_pH_q)$. This is smaller than the independent uniform rate
by $2/(H_pH_q)$. Conditioning created correlation but no local
concentration, exactly as predicted by (3).

## 4. An exact law after every fixed exponent

Put
\[
 g_\ell=\gcd(E,H_\ell),\qquad h_\ell=H_\ell/g_\ell.
\]
Without character conditioning, $z_\ell^E$ is uniform in the cyclic
power image of order $h_\ell$, independently at the two primes. With
negative norm-Jacobi conditioning, there are exactly two cases:

1. If at least one of $h_p,h_q$ is odd, the powered joint law is again
   **independent uniform on the two power images**.
2. If both are even, it is uniform on the opposite intrinsic-character
   coset of those two cyclic images.

To prove the dichotomy, write a local torus as
$\langle\zeta\rangle$ of order $H$. Its power kernel has generator
$\zeta^{H/g}=\zeta^h$. If $h$ is odd, the original character is
nontrivial on this kernel and is balanced on every power fiber.
If $h$ is even, the kernel consists of squares, so the character descends
to the image. In this case $E/g$ is odd, and the descended character
is exactly the intrinsic quadratic character of the image generator
$\zeta^g$.

If either fiber character is balanced, the negative product condition has
probability $1/2$ conditional on every powered output pair. Conditioning
therefore changes none of their probabilities. If both descend, it selects
exactly their opposite-character coset. This proves the full distribution,
not just its marginals.

The exact tuple-equality pair rates are consequently
\[
 s_-=
 \begin{cases}
 \displaystyle\frac1{h_p}+\frac1{h_q}-\frac2{h_ph_q},
      &\text{at least one }h_\ell\text{ is odd},\\[6pt]
 \displaystyle\frac1{h_p}+\frac1{h_q}-\frac4{h_ph_q},
      &\text{both }h_\ell\text{ are even}.
 \end{cases}                                             \tag{9}
\]
The local marginals are uniform in both cases. In particular, this
character conditioning never improves fixed-power iid tuple mismatch.

A tuple equality at one prime is publicly detected by taking the gcd
of $N$ and both coefficient differences. That readout is distinct from
testing each coefficient separately, which can find additional factors.

## 5. Why the $N+1$ filter erases this conditioning

For $E=N+1$, both local power kernels have the same order
\[
              g=\gcd(H_p,H_q),\qquad
              h_p=H_p/g,\quad h_q=H_q/g.                  \tag{10}
\]
Indeed $p=H_p+\varepsilon$, $q=H_q-\varepsilon$, so
\[
          N+1=H_pH_q+\varepsilon(H_q-H_p).
\]
Reducing this identity modulo either local order proves both gcd
equalities. The residual image orders $h_p,h_q$ are coprime, hence at
least one is odd.

By Section 4, negative norm-Jacobi conditioning therefore leaves the
**entire pair of powered images unchanged in distribution** for this
filter. Any readout that depends only on fresh independent powered
images has the same law before and after this conditioning. A readout
also using original preimages, intermediate powers, or a sample-selected
exponent is outside this assertion; in particular it does not preclude
a different halving law.

This is classical $p\pm1$ algebra. The useful addition here is an explicit
public sampler with its exact conditioning law. It does not establish a
new general input class or a general acquisition probability. For
orientation, on balanced inputs $p<q$ with $q-p=d$,
\[
                   g=\gcd(p-\varepsilon,d+2\varepsilon).
\]
Except for the zero-difference case $d=2,\varepsilon=-1$, this is at most
$|d+2\varepsilon|$. Merely knowing that the two local signs are opposite
does not make either residual image small.

The existing [quadratic feedback analysis](sprint-feedback.md) already
identifies the local cyclic orders and semiconjugacy to power filtering.
Its repeated $E=N$ law removes only supported prime powers from those
orders. The present sampler and fixed-filter statements should not be
read as a new mixing mechanism for that feedback.

## 6. The individual coefficient readout has a stronger exact law

Let two independent uniform elements of a local power image $C_h$ be
written $z=a+bT$ and $w=c+dT$. Classify their equality pattern as

- $I$: both coordinates agree;
- $R$: the first coordinate agrees and the second does not;
- $S$: the second coordinate agrees and the first does not;
- $O$: neither agrees.

In a quadratic splitting field, norm-one inversion is conjugation.
First-coordinate equality means $w=z$ or $w=z^{-1}$.
Second-coordinate equality means $w=z$ or $w=-z^{-1}$. Therefore
\[
 \begin{split}
 P_h(I)&=\frac1h,\\
 P_h(R)&=\frac{h-\gcd(2,h)}{h^2},\\
 P_h(S)&=
 \begin{cases}
 0,&h\text{ odd},\\
 \displaystyle\frac{h-2\,{\bf1}_{4\mid h}}{h^2},&h\text{ even},
 \end{cases}\\
 P_h(O)&=1-P_h(I)-P_h(R)-P_h(S).
 \end{split}                                             \tag{11}
\]
The $R$ count removes the fixed points of inversion. For $S$, an odd
subgroup does not contain $-1$; in an even subgroup the fixed points of
$z\mapsto-z^{-1}$ solve $z^2=-1$, with two solutions exactly when $4\mid h$.
The split case has the same proof after identifying its norm-one group
with the parameter pair $(z,z^{-1})$.
The first- and second-coordinate collision implications are also checked
in QuadraticNormCoordinates; the cyclic counts and pattern probabilities
in (11) remain ordinary proofs.

When the two local powered images are independent, testing the two
coefficient gcds finds a factor exactly when their local patterns differ.
Its exact success probability is
\[
                1-\sum_{t\in\{I,R,S,O\}}P_{h_p}(t)P_{h_q}(t).
                                                               \tag{12}
\]
This covers the $N+1$ filter both with and without negative-character
conditioning. It includes factors beyond tuple-equality mismatch (9).
The raw source's earlier factor exits are still separate.

The distinction does not conceal a new concentration claim. Since
$P_h(I)+P_h(R)+P_h(S)\le3/h$, differing patterns require at least one
non-$O$ side, giving the valid bound
\[
                \Pr(\text{coefficient-pair factor})
                    \le \min(1,3/h_p+3/h_q).              \tag{13}
\]
For a polynomial iid pool, a union bound over its pairs applies without
assuming that the pair events are independent. Thus this specified
coefficient readout still needs an appropriately small residual image
or another source law for general inverse-polynomial success.

## 7. Full-attempt probability when raw factors are retained

Fix $D$ and retain every raw factor exit described in Section 2. For one
raw coefficient pair, let
\[
 f=1-U-N^{-2},\qquad
 u=\begin{cases}
 U,&\text{without character selection},\\
 U/2,&\text{with negative norm-Jacobi selection}.
 \end{cases}
\]
The remaining proposals are rejected. Consider the mathematical protocol
that draws until either a checked raw factor or one accepted torus source,
repeats for a second source if needed, and then executes a pair readout
with conditional success $c$ on the two accepted sources.

Each stage terminates with source acceptance probability
$a=u/(f+u)$. Conditional on acceptance, its value has the exact law proved
above; fresh stages give independent accepted values. Hence
\[
 \Pr(\text{factor in the full attempt})
       =1-\left(\frac{u}{f+u}\right)^2(1-c),               \tag{13a}
\]
and
\[
 \mathbb E[\text{raw proposals}]
       =\frac{f+2u}{(f+u)^2}\le\frac2{f+u}.               \tag{13b}
\]
The second identity sums the first-stage geometric mean $1/(f+u)$ and
the second-stage mean weighted by the probability $a$ of reaching it.

For $E=N+1$ and a readout using only the powered outputs, $c$ is unchanged
by the character condition. Nevertheless the full-attempt probability in
(13a) can rise: the extra rejections expose more raw draws to a factor
exit. They also increase the expected proposal count. Erasure of the
powered-output conditioning is therefore not equality of the complete
raw protocols. The formulas concern this explicitly specified restart
protocol, not an asserted implementation of an unbounded wrapper.
Discriminant-acquisition exits precede the fixed-$D$ protocol and are
not counted in $f$.

## 8. Charged work and the next target

Let $n=\operatorname{bitlength}N$, $e=\operatorname{bitlength}E$.
Represent an algebra element by two residues. A quadratic multiplication
uses a constant number of modular scalar multiplications. Norm calculation,
a scalar gcd, Jacobi evaluation, and a scalar inverse suffice for the
source tests and (4). With costs $\mu(n),g(n),j(n),i(n)$ for those scalar
operations, one fresh powered sample has expected work
\[
 O\bigl(e\,\mu(n)+g(n)+j(n)+i(n)+n\bigr).                  \tag{14}
\]
The constant expected proposal counts above justify the expectation;
binary powering itself uses $O(e)$ quadratic multiplications.
Two fresh samples and coefficient gcds have the same asymptotic bound.
Schoolbook arithmetic and conservative cubic Euclidean bounds give
$O(e n^2+n^3)$ expected bit work. Values and working group state have
$O(n+e)$ bits, apart from separately retained sample lists. All scalar
gcds and returned factors can be checked directly.

A negative-Jacobi discriminant is also publicly available by rejection
from raw residues, retaining proper gcds. Among units the character is
fair, and the unit fraction is greater than $1/2$, so the expected cost
is constant many raw proposals. Fixing the returned $D$ before the torus
draws gives exactly the hypotheses used above.

These are conditional laws given a returned torus sample and fixed public
parameters. Earlier raw factors add valid exits; they are not included in
(8)--(13). The specified full restart protocol instead has law
(13a)--(13b). An arbitrary history-dependent procedure can use the theorem
at each fresh stage only after fixing its current $D,E$ and establishing
the stated source law. Conditioning on a later selected readout does not
preserve these distributions automatically.

The next sufficient mathematical target is therefore concrete: construct
a public polynomial-cost source or transformation for which the two local
marginal collision masses differ by inverse-polynomial size, or otherwise
prove the exact mismatch rate (1) is inverse-polynomial. A public
opposite-character condition with preserved uniform marginals does not
achieve it; at $E=N+1$ it is even erased by the power map. A smaller local
power image is one valid mechanism, but proving its acquisition remains
additional arithmetic work. Trace extraction or a different derived
readout would need its own law, not an inference from opposite algebra types.

The linked Lean modules check the finite weighted identities, quadratic
norm identities and local coordinate-collision implications. The
finite-field group descriptions, sampler, conditioning, coefficient-pattern
counts and bit-cost analysis are ordinary mathematical proofs. No general
randomized polynomial-time factoring theorem is asserted.

## 9. Reproducible finite and size controls

```sh
python3 code/torus_source.py check
python3 code/torus_source.py large --output code/results/torus-source-replay.local.json
```

The [saved finite checks](../code/results/torus-source-checks.json) cover
30 fixed models and 90 exact conditional laws. Independent local arithmetic
enumerates 5,300 raw pairs and 500 norm-one rows, with 574,920 weighted
ordered pairs in the source-law checks. Literal public routines are
checked on 5,025 raw pairs and 245 image pairs. The cases include image
orders one, two and four, the character-erasure branch, a both-even
non-erased branch after a genuine square, and the whole-norm-zero factor
refinement. Six caps and four malformed inputs are retained.

The [large controls](../code/results/torus-source-large.json) use the
existing 2048- and 4096-bit moduli, the public exponent $E=N+1$, and two
predeclared raw pairs per size. A capped scan of 256 candidate discriminants
found $D=5$ after four candidates and $D=2$ after one, respectively.
This deterministic scan is a finite fixture choice; the theoretical
expected-cost theorem uses randomized discriminant acquisition.

Each raw pair is tested under unfiltered and negative-character variants.
All four declared raw pairs happened to satisfy the negative-character
condition. All eight public powers therefore completed, including
duplicated arithmetic on four identical source/power inputs, and all
four pair readouts missed. The records retain the source and fixture
digests, seeds, all statuses, operation counts and timing scopes. No
factor is supplied to a public routine. These measurements establish
the cost of the declared computations; they do not estimate a general
acquisition rate. All numerical outcomes remain outside the manuscript.

For the general concentration identities, the independent
[weighted-table checks](local-collision-mass.md) include explicit rejection
and second-moment calculations. The classical $p+1$ setting is described
in [Williams, *A p+1 method of factoring*](https://doi.org/10.1090/S0025-5718-1982-0658227-7);
the sampler and conditioning claims used here have been derived explicitly
above and are not asserted as a new general factorization method.
