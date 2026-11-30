# Mixed class powers and a square-norm decoder

The [fixed split-prime source](fixed-split-prime-class-source.md)
returns an order of discriminant $`D=-4\nu N`$, a public square class
$`Y`$, and a known nonsquare class $`P_3`$. Here $`\nu`$ is one or an
odd prime coprime to $`N`$, and $`\nu N\equiv5\pmod {12}`$.
The source retains a private half of $`Y`$.

This note allows a finite list of **all** mixed powers

$$
                         C_j=Y^{e_j}P_3^{f_j},
                         \qquad e_j,f_j\in\mathbb Z.
$$

In particular, the helper exponents need not be even individually.
An odd target incidence in the rational squareclass kernel gives an
actual public class half. The decoder uses no factorization of the
norms and no enumeration of subsets. Its algebraic core is checked in
[MixedNormIdealHalf.lean](../formalization/Wimmelbilder/MixedNormIdealHalf.lean).
No bound on the number of rows needed for a useful relation is asserted.

## Acquire and select the rows

Compute each mixed power by binary composition and proper reduction.
Retain its primitive proper integral ideal $`B_j`$ and positive norm
$`a_j`$, the leading coefficient of the reduced form. In the source,

$$
              0\lt a_j\le\sqrt{|D|/3}\le\sqrt{92N/3}\lt N.
$$

The last inequality holds for $`N>31`$, including the active source
inputs. Test $`\gcd(a_j,N)`$. A value greater than one is a proper
factor; otherwise keep the row. A factor of the known integer
$`2\nu`$ is permitted. Do not change an individual ideal representative
after selecting a norm dependency: its rational norm squareclass can
change.

Apply the existing
[gcd-free rational squareclass kernel](quadratic-squareclass-kernel.md)
to
the positive integers $`a_j`$. Test the linear functional

$$
                         x\longmapsto\sum_j e_jx_j\pmod2
$$

on a kernel basis. If it is nonzero, a basis vector already selects a
product

$$
              \prod_{j\in S}a_j=z^2,\qquad
              E=\sum_{j\in S}e_j\text{ odd}.
$$

Take the positive integer square root $`z`$ by an exact square-root
operation. Write $`F=\sum_{j\in S}f_j`$. We will derive that $`F`$ is
even; it is not a separate selection assumption.

If the functional vanishes on the kernel, the supplied list has no
certificate of this kind. This is an exact negative answer for that
list, not a statement about later proposals.

## Extract the square root ideal

Multiply the selected ideals using integer Hermite normal forms:

$$
                B=\prod_{j\in S}B_j,\qquad {\rm N}(B)=z^2.
$$

In the order basis $`1,\omega`$, write the column HNF as

$$
                    \begin{pmatrix}u&v\\0&w\end{pmatrix},
                    \qquad u,w>0.
$$

Stability under multiplication by $`\omega`$ gives $`w\mid u`$ and
$`w\mid v`$. Thus the integer content is $`g=w`$. Since
$`z^2=uw`$, we have $`g^2\mid z^2`$ and hence $`g\mid z`$.
The primitive quotient is

$$
       I=B/g=(t^2,\tau),\qquad t=z/g>0,
       \qquad \tau^2-b\tau+t^2c=0,\qquad b^2-4t^2c=D.
$$

It remains in the same order; dividing an ideal by a rational integer
does not change its class.

The norm gates give $`\gcd(t,N)=1`$. The two known ramified factors
also disappear from this primitive square norm:

- If $`2\mid t`$, the discriminant equation would give
  $`b^2\equiv D\equiv12\pmod {16}`$, impossible.
- If $`\nu>1`$ and $`\nu\mid t`$, reduction modulo $`\nu`$ gives
  $`\nu\mid b`$. Then $`\nu^2\mid D`$, contradicting
  $`D=-4\nu N`$ and $`\gcd(\nu,N)=1`$.

Consequently $`\gcd(t,D)=\gcd(t,b)=1`$. Acquire integers
$`r_0,s_0`$ with $`r_0t+s_0b=1`$, and set $`J=(t,\tau)`$.
The quadratic equation gives $`J^2\subseteq I`$. The reverse
inclusion follows from the literal identity

$$
             \tau=r_0(t\tau)+s_0\tau^2+s_0ct^2.
$$

Every term on the right belongs to $`J^2`$, and $`t^2\in J^2`$.
Therefore

$$
                     J^2=I,\qquad J\overline J=(t).
$$

For the second equality, use
$`\tau(b-\tau)=t^2c`$ and the same Bézout identity.
It supplies the fractional inverse $`t^{-1}\overline J`$, so $`J`$
is proper and invertible even when the order is nonmaximal.
There is no maximal-order or conductor-factorization step.

## Recover the original half

We have constructed

$$
                         [J]^2=Y^E P_3^F.
$$

Since $`Y`$ is a square class, $`P_3^F`$ is a square class.
If $`F`$ were odd, cancelling an even power of $`P_3`$ would make
$`P_3`$ a square, contrary to the acquired norm-three class.
Thus $`F`$ is automatically even. Return

$$
               H=[J]\,Y^{-(E-1)/2}P_3^{-F/2}.
               \qquad H^2=Y.
$$

Both exponent corrections are integral. Negative exponents and
$`t=1`$ cause no exception. Binary class powering and a final
comparison of reduced forms verify the result.

## Cost and retained distribution

For a written finite exponent list, all operations above have polynomial
bit cost in $`\log|D|`$, the list length, and the total exponent bit
length. The accumulated ideal HNFs have
$`O(\log|D|+\sum_{j\in S}\log a_j)`$-bit entries. Exact square roots,
content removal and Bézout coefficients have polynomial cost. The
rational squareclass algorithm needs gcds and square tests, not prime
factor records.

The rows and their selection may depend on earlier public rows and fresh
public randomness. They must not use the retained private half.
Then the unpreempted source's conditional private-half law is unchanged.
The source's existing ambiguous-class comparison gives a proper factor
with probability at least $`1/3`$ after a public half is acquired.
Earlier proper-factor exits are handled by that source's coupling
argument.

This removes an extra acquisition requirement from the mixed-power
proposal: neither individual roots for odd-$`f_j`$ rows nor factored
norms are needed. It does not give a useful-relation rate. Uniform
polynomial acquisition work and total exponent bit length, with a
polynomial row budget and inverse-polynomial success probability, would
already give polynomial expected factoring through this route, without
a recursive factoring call. A bootstrap using shorter factoring inputs
must instead show how those calls change subsequent arithmetic proposals
and pay the number of such calls.

## A strict finite-list example

Take $`N=559`$, $`\nu=11`$, $`D=-24596`$ and
$`\theta^2=-6149`$. Use the plus convention
$`(a,B,c)\leftrightarrow(a,\theta+B/2)`$. The actual menu chooses
$`\nu_0=(5N)\bmod12=11`$. Put

$$
 \begin{aligned}
 P_3&=(3,2,2050),&
 Y&=(38,22,165),\\
 YP_3&=(75,52,91),&
 H&=(15,-8,411).
 \end{aligned}
$$

These class equalities have explicit proper reductions:
the product $`YP_3`$ has primitive form $`(114,98,75)`$;
the substitution $`(x,y)\mapsto(-y,x+y)`$ gives
$`(75,52,91)`$. Squaring $`H`$ gives
$`(225,-98,38)`$ before reduction, which reduces to $`Y`$.
Thus $`Y`$ is indeed a square class.

On the grid $`e,f\in\{0,1\}`$, the even-$`f`$ rows have norms
$`1,38`$ and no odd-$`e`$ square relation. The two odd-$`f`$ rows
have norms $`3,75`$, with

$$
                       3\cdot75=15^2,\qquad E=1,\quad F=2.
$$

The literal ideal decoder is

$$
 (3,\theta+1)(75,\theta+26)=3(25,\theta+1),
 \qquad (5,\theta+1)^2=(25,\theta+1).
$$

Here the content is three and $`t=5`$. Dividing the class of
$`(5,\theta+1)`$ by $`P_3`$ gives the displayed half $`H`$.
All used norms are coprime to $`N`$. This is a strict enlargement of
the usable rows of this finite grid. It is not evidence for an
asymptotic relation rate or a complete complexity improvement.

## Formal scope and verification

The Lean module proves exactly three statements:

- `mixed_norm_ideal_half` derives the actual equality
  $`(t,\tau)^2=(t^2,\tau)`$ from the quadratic equation and a
  Bézout certificate.
- `mixed_norm_ideal_conjugate_product` derives the actual product
  $`(t,\tau)(t,b-\tau)=(t)`$.
- `mixed_norm_class_half` derives the final correction in a
  commutative group, including both integer exponents.

HNF acquisition, the integer coprimality argument, order interpretation,
automatic even helper incidence, bit costs and the source probability
law are ordinary proofs above. The module does not assume an
ideal-square conclusion or a supplied class half, and does not prove
any useful-relation frequency.

All three claims passed Lean 4.35.0 with the repository's nine pinned
dependencies, without warnings or dependency builds. The first two use
only the standard `propext`, `Classical.choice` and `Quot.sound`;
the group correction uses only `propext`. The checked source SHA-256 is
`6fea58db854be5841d9b110927f0f4344520bffe5ae387a4fea3f4786bb5e3e8`.
The target-check log SHA-256 is
`8fe5dc332df2c5cfc5d9eae4ce0932e6ed93f9ce17e3a8d212cf190511b70249`.

The 385-module registry and umbrella then passed with all nine pins
verified, reusing the checked artifacts without dependency builds.
The umbrella-check log SHA-256 is
`ccc20dd5701c5c57c643097b09788d492aea632f4697785fd2b945b3c5bb5743`.
