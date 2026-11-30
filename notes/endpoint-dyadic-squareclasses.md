# Exact dyadic squareclasses of the endpoint units

For odd endpoint weights, the complete local squareclass information at
two is one explicit bit: two weights give a locally square ratio if and
only if they agree modulo four. This permits a public CRT change of the
weights which removes that local obstruction while retaining the original
modular images. It does not guarantee a global square or a favorable
class-group rank.

## 1. The actual local field

Let $`m\ge2`$, $`d=2m-1`$, and let the $`w_i`$ be distinct odd
integers. Fix any endpoint $`e`$ and any $`C=2c`$ with $`c`$ odd,
of either sign. Write

$$
 f(X)=1+C(X-w_e)\prod_{j\ne e}(X-w_j)^2,
 \qquad K=\mathbb Q(\alpha),\quad f(\alpha)=0.
$$

The reciprocal is Eisenstein at two: its leading coefficient is odd,
its constant coefficient is $`C`$, and its other coefficients are even.
Consequently there is a unique dyadic place of $`K`$. In its completion
$`L`$, put $`\pi=\alpha^{-1}`$ and normalize the integer valuation by

$$
                 v(\pi)=1,\qquad v(2)=d.
$$

The residue field is $`\mathbb F_2`$. The original endpoint source
supplies irreducibility; no distribution assumption about this field is
used here. The odd-weight hypothesis is essential to the calculations
below. It is automatic for odd-prime weights times known odd squares,
but not for arbitrary canonical unit representatives modulo an odd $`N`$.

The strict local square test used throughout is

$$
                 v(u-1)>2d\quad\Longrightarrow\quad u\in L^{\times2}.
$$

It follows by applying the complete-valued-field form of Hensel's lemma
to $`X^2-u`$ at one: see Keith Conrad,
[Hensel's Lemma, Section 9, Theorem 9.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf).

## 2. The one nontrivial local class

Set

$$
 t=\frac{\pi}{1-\pi},\qquad
 J(t)=\bigl(1+(1-w_e)t\bigr)
          \prod_{j\ne e}\bigl(1+(1-w_j)t\bigr)^2.
$$

Then $`v(t)=1`$, and the actual reciprocal equation gives

$$
             t^d=-2cJ(t),\qquad
             v(J(t)-1)\ge d+1,\qquad v(1+cJ(t))\ge d.
$$

The middle inequality uses that every $`1-w_i`$ is even. The last
uses that $`c`$ is odd, so $`1+c`$ is even.

We prove that

$$
                  \Theta=\frac{1+\pi}{1-\pi}=1+2t
$$

is not a square in $`L`$. For odd $`1\le j<d`$, put

$$
       k=(d+j)/2,\qquad u_j=1+2t^j,\qquad V=(1+t^k)^2.
$$

Here $`j<k<d`$. A direct identity, using $`2k=d+j`$ and
$`t^d=-2cJ`$, is

$$
 \frac{u_j}{V}-u_k
 =\frac{2(1+cJ)t^j-2t^k(V+1)}{V}.
$$

We have $`v(V-1)=d+j>d`$ and $`v(V+1)=d`$. The two numerator
terms on the right have valuations at least $`2d+j`$ and
$`2d+k`$, respectively. Thus their sum has valuation greater than
$`2d`$. Since $`V,u_k`$ are units, Hensel gives the equality of
squareclasses

$$
                              [u_j]=[u_k].
$$

Starting at $`j=1`$, repeat $`j\mapsto(d+j)/2`$ while $`j`$ is
odd. The positive difference $`d-j`$ is halved at each such step.
The process terminates at the even integer

$$
                j_*=d-\mathrm{oddpart}(d-1),
                \qquad 1\le j_*<d.
$$

For this terminal unit,

$$
                   v(u_{j_*}-1)=d+j_*
                    =2d-\mathrm{oddpart}(d-1)
$$

is odd and less than $`2d`$. A square unit cannot have that depth.
Indeed, if $`x^2=u_{j_*}`$, its residue is one. If
$`a=v(x-1)<d`$, then $`v(x+1)=a`$, giving
$`v(x^2-1)=2a`$ even. If $`a\ge d`$, the depth is at least
$`2d`$. The case $`x=1`$ is also impossible since
$`u_{j_*}\ne1`$. This proves $`\Theta\notin L^{\times2}`$.

The displayed terminal formula is only arithmetic on $`d`$; its
computation does not require factoring any field discriminant or group
order. There are at most $`\log_2(d-1)`$ square-removal steps.

## 3. Complete classification of the endpoint ratios

For a fixed reference weight $`w_0`$, let

$$
              \eta_i=\frac{w_i-\alpha}{w_0-\alpha}
                     =\frac{1-w_i\pi}{1-w_0\pi}.
$$

Choose $`\sigma_i\in\{1,-1\}`$ with
$`w_i\equiv\sigma_i\pmod4`$. Then

$$
 \frac{1-w_i\pi}{1-\sigma_i\pi}
       \in1+\mathfrak p^{2d+1}\subseteq L^{\times2}.
$$

This uses $`v(w_i-\sigma_i)\ge2d`$ and the fact that both
denominators are units. The remaining ratio is either one,
$`\Theta`$, or $`\Theta^{-1}`$. Therefore, with

$$
                  \delta_i=\frac{w_i-w_0}{2}\pmod2,
$$

we have the exact statement

$$
 \prod_{i=1}^{m-1}\eta_i^{e_i}\in L^{\times2}
       \quad\Longleftrightarrow\quad
             \sum_{i=1}^{m-1} e_i\delta_i=0\quad\text{in }\mathbb F_2.
$$

In particular, there are no additional modulo-eight distinctions in
these local squareclasses. Known odd square multipliers preserve the
weights modulo eight, so changing their exponents cannot change this
one-bit row. For two weights in opposite classes modulo four, the sole
unit is never a global square, for every allowed $`C`$. Its square
admission probability is identically zero. For more weights the global
kernel is contained in the displayed binary kernel; containment need
not be equality.

## 4. A paid public variation removing the dyadic row

Take the original endpoint compiler's odd $`N\ge3`$ and distinct
unit residues $`R_i\ne1`$, for $`1\le i\le k`$. Replace its
canonical-residue choice by the positive CRT representatives

$$
        w_0=1,\qquad 0<w_i<4N,\qquad
        w_i\equiv R_i\pmod N,\qquad w_i\equiv1\pmod4.
$$

These are distinct positive $`N`$-units, and $`w_0`$ remains the
minimum. The maximum $`w_b`$ satisfies
$`w_b\not\equiv1\pmod N`$. Thus the possibly larger integer
$`w_b-1`$ is not a multiple of $`N`$. Its gcd with $`N`$ is
either one or a proper factor. A proper gcd is returned immediately;
on the unit branch the original two-endpoint derivative selection
applies unchanged, since

$$
              S_0-S_b=w_b^{-1}-1
$$

is a unit. A width-less-than-$`N`$ assertion is neither needed nor
made for this variation. The CRT choice of $`C`$, its endpoint sign,
the reciprocal Eisenstein certificate and the simple evaluation map are
exactly those in the
[common-field endpoint source](common-field-endpoint-source.md).

The resulting $`k`$ norm-one global units have their original modular
images $`R_i`$. They are positive at the unique real embedding, because
the unique real root lies beyond the selected endpoint. Section 3 now
shows that every one of them is a square at the unique dyadic place.

The arithmetic remains deterministic polynomial in $`n,k`$, where
$`n`$ is the bit length of $`N`$: the weights have at most
$`n+2`$ bits, $`|C|<4N`$, and expanded coefficient bits are
$`O(n+kn)`$. All choices use public residues only. Consequently, for
$`N=pq`$ with distinct odd primes and supplied independent full saved-root
fibers, the same $`4^k`$ private choices remain uniform conditional on
the public field branch. No private sign is used to force the congruence.
Repeated images or the image one are handled by the original public
collision certificates before this construction.

This variation lifts arbitrary public images. It does not claim to
preserve the separate short-coordinate or known-prime-factor description
of a prescribed integer weight.

## 5. What this proves globally, and what remains unacquired

At an odd finite prime, a quadratic extension generated by the square
root of a global unit is split or unramified: the polynomial
$`X^2-u`$ has unit discriminant there. At two the extension is split
by the actual local square proof; at the real place it is split by
positivity. Thus every squareclass generated by the CRT variation gives
an everywhere-unramified quadratic extension, or the trivial extension.

Let $`r`$ be the actual dimension of the generated global squareclasses
and let $`h_2=\dim_{\mathbb F_2}\mathrm{Cl}(K)[2]`$. The ordinary
unramified class-field correspondence gives

$$
                         r\le h_2,
 \qquad \dim\ker\bigl(\mathbb F_2^k\to K^\times/K^{\times2}\bigr)
                          =k-r\ge k-h_2.
$$

No class group needs to be computed for the construction itself. This
inequality does not supply an upper bound on $`h_2`$ for the fields
actually produced. In particular, it gives no positive global-square
admission probability without additional information about that source.
The earlier entire square-kernel reader can act on the acquired field,
but its work and the useful-kernel event are separate from this polynomial
field acquisition. No transfer from an average over another field family
is asserted. For $`k=O(g(n)\log n)`$, testing all $`2^k`$ products
by exact individual field-square tests already costs $`n^{O(g(n))}`$;
it does not require the entire-kernel algorithm at growing degree.

The [four finite Lean statements](endpoint-dyadic-formalization.md)
check the product, correction and comparison identities and termination
of the actual exponent recurrence. The local-field interpretation and
source cost above are ordinary proofs.
