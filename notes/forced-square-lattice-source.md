# Short norm values with an explicit square correction

Let $`Q(X,Y)=aX^2+bXY+cY^2`$ be a primitive positive definite integer
form, with discriminant $`D=b^2-4ac\lt 0`$. An acquired ideal of odd norm
$`s`$, coprime to $`2aD`$, gives a public operation producing a reduced
form $`G`$ of the same discriminant and an integer point $`P`$ such that

$$
                 Q(P)=s^2G(1,0),\qquad
                 0\lt G(1,0)\le\sqrt{|D|/3}.
$$

The operation uses Euclid's algorithm and quadratic-form reduction. It
does not need the factorization of $`s`$. The supplied ideal is essential:
an arbitrary integer $`s`$ is not a supplied square root of the
discriminant modulo $`s`$.

This gives short candidate values for the
[odd norm-relation decoder](quadratic-form-odd-norm-relations.md).
It does not supply a frequency of useful relations. In particular,
reduction does not preserve a Jacobi sign imposed on an earlier point.
The identities below specify the actual operation whose joint
distribution needs to be studied.

The [fixed split-prime source](fixed-split-prime-class-source.md)
acquires an explicit norm-three correction ideal in every returned
order, preserving the class-source bounds. Choosing a fixed correction
does not by itself establish the useful-relation frequency here.

## Lift the acquired discriminant root

Represent the supplied primitive unramified ideal by a form
$`(s,b_0,c_0)`$ of discriminant $`D`$. Thus

$$
                    b_0^2-D=4sc_0.
$$

Since $`\gcd(s,D)=1`$, also $`\gcd(b_0,s)=1`$. Use an extended gcd to
choose $`k`$ satisfying $`b_0k+c_0\equiv0\pmod s`$, and write
$`b_0k+c_0=s\ell`$. The explicit lift

$$
       \delta=b_0+2sk,\qquad
       \delta^2-D=4s^2(\ell+k^2)
$$

is a discriminant root modulo $`4s^2`$, including when $`s`$ is composite.
The calculation has not solved a new square-root problem.

Both $`b`$ and $`\delta`$ have the parity forced by $`D`$. Since
$`\gcd(a,s)=1`$, another extended gcd chooses $`0\le r\lt s^2`$ with

$$
                    ar\equiv(\delta-b)/2\pmod {s^2}.
$$

The identity

$$
          4aQ(r,1)=(2ar+b)^2-D
$$

and $`\gcd(4a,s^2)=1`$ then give $`s^2\mid Q(r,1)`$. Compute the exact
integer quotient $`c'=Q(r,1)/s^2`$.

## The actual lattice and its reduction

Define

$$
 F_r(X,Y)=as^2X^2+(2ar+b)XY+c'Y^2.
$$

There are two exact identities:

$$
 \begin{aligned}
 Q(s^2X+rY,Y)&=s^2F_r(X,Y),\\
 (2ar+b)^2-4(as^2)c'&=D.
 \end{aligned}
$$

The pullback matrix has determinant $`s^2`$. It is not a unimodular
change of variables. The form $`F_r`$ is positive definite because its
pullback is positive definite over the reals.

It is also primitive. If a prime $`p\mid s`$ divided all three
coefficients, it would divide $`2ar+b`$ and therefore $`D`$, which is
excluded. If $`p\nmid s`$, the pullback is invertible modulo $`p`$;
divisibility of all coefficients of $`F_r`$ would contradict
primitivity of $`Q`$.

Reduce $`F_r`$ by proper integral substitutions, retaining the actual
matrix $`U\in{\rm SL}_2(\mathbb Z)`$:

$$
                    F_r(U(X,Y))=G(X,Y).
$$

If the first column of $`U`$ is $`(u,v)`$, set
$`P=(s^2u+rv,v)`$. Then

$$
                        Q(P)=s^2G(1,0).
$$

For a reduced positive form $`G=(A,B,C)`$, the inequalities
$`|B|\le A\le C`$ imply
$`|D|=4AC-B^2\ge3A^2`$. This proves the displayed short-value bound.
The explicit substitution matrix, not just the reduced coefficients,
is part of the output.

In ideal language, use the convention
$`I_Q=(a,(b+\sqrt D)/2)`$. The selected lift specifies an ideal
$`J=(s,(\delta+\sqrt D)/2)`$, and the pullback lattice represents
$`I_QJ^2`$: its basis is $`(as^2,ar+(b+\sqrt D)/2)`$.
Thus the operation changes the class by a known ideal square. It can
be applied publicly without using the retained private square root
of the original class.

All written coefficients and the reduction certificate have bit length
polynomial in the supplied form and ideal. If $`|D|\le12N`$ and
$`n=\mathrm{bitlength}(N)`$, the resulting positive integer
$`A`$ has at most $`n/2+O(1)`$ bits.

Changing only the integer representative of the same root is not a new
class proposal. For $`r'=r+s^2t`$, its quotient coefficient is

$$
                   c''=c'+(2ar+b)t+as^2t^2,
$$

and the literal forms satisfy

$$
                   F_{r'}(X,Y)=F_r(X+tY,Y).
$$

This determinant-one shear leaves the canonical reduced form unchanged.
New ideal orientations or new correction ideals can change the proposal;
repeated representatives of one root do not.

The point $`P`$ need not be primitive. It can be retained as written
for the odd norm decoder. If it is divided by
$`g=\gcd(P_1,P_2)`$, its value becomes $`(s/g)^2A`$. This preserves the
rational squareclass, but the correction need not be an integer square.
Any desired unit or Jacobi condition must be checked on the value
actually used; it cannot be inferred after cancelling a factor of a
character modulus.

## Why a sign selected before reduction is insufficient

This exact example uses a nonsquare value, so a prior square test does
not already finish the calculation. Take

$$
 Q(X,Y)=2X^2+XY+3Y^2,\quad D=-23,\quad s=3,\quad r=6.
$$

Then

$$
 F_r=(18,25,9),\quad
 F_r(2,1)=131,\quad Q(24,1)=9\cdot131=1179.
$$

Both $`131`$ and $`1179`$ have Jacobi symbol $`+1`$ modulo $`5`$.
But the proper substitution

$$
              U=\begin{pmatrix}1&-2\\-1&3\end{pmatrix}
$$

has determinant one and gives $`F_r\circ U=(2,-1,3)`$, already reduced.
Its leading value is $`2`$, with Jacobi symbol $`-1`$ modulo $`5`$.
The returned point is $`(3,-1)`$, with $`Q(3,-1)=18=3^2\cdot2`$.

Thus, starting with the squareclass column $`[2]`$, the earlier
sign-$`+1`$ value adds another column, whereas reduction returns the
old column. A probability estimate for the unreduced values does not
give the required probability for the reduced ones.

## The next probability statement

For a supplied list of positive values, an odd square-product relation
is tested by the existing gcd-free rational squareclass kernel, without
factoring the values. Write its augmented columns as $`([q_i],1)`$.
The required event is that the acquired columns span $`(0,1)`$.

For the present construction, that kernel can use the short values
$`A_i`$ directly. If an odd selected product satisfies
$`\prod_i A_i=z^2`$, the retained original points satisfy
$`\prod_i Q(P_i)=(z\prod_i s_i)^2`$. Multiplying by the explicit
$`s_i`$ therefore supplies the integer square root required by the
decoder; the large point values need not be factored.

A Jacobi character that is negative on every old column can witness
absence of that event. Finding a new value with positive sign creates
an odd relation immediately precisely when its squareclass lies in the
old span. Otherwise it adds an independent column and leaves the odd
relation absent, although it can affect later proposals. Shortness bounds
the written size, not the dimension of all possible new squareclasses.

Factoring a short residual $`A`$ can nevertheless change the next
arithmetic proposal: together with the reduced middle coefficient, its
prime factors coprime to $`2aD`$ specify admissible split prime ideals
and their orientations. This gcd gate is checked explicitly; ramified
or conductor primes are not silently used as unramified corrections.
Those are actual smaller integer inputs. A bootstrap through this
operation needs a bound on the number and cost of such calls before a
useful odd relation appears, uniformly for the fixed original input.
That bound is not supplied by the lattice identities.

The proposed source should therefore be tested on its **reduced**
values, with their actual history-dependent ideal choices. Replacing
them by independent uniform class samples changes the distribution.
Multiplying already acquired norm identities or cancelling known square
factors preserves the augmented span, as proved in the decoder note.

## Formal scope

[ForcedSquareLattice.lean](../formalization/Wimmelbilder/ForcedSquareLattice.lean)
proves five statements:

- `forced_square_composite_lift` checks the actual linear correction
  from modulus $`4s`$ to modulus $`4s^2`$.
- `forced_square_discriminant_root` constructs a form root and its
  integer quotient from a supplied discriminant root and
  $`\gcd(2a,s)=1`$. The form root is not a premise.
- `forced_square_quotient_form` derives both the discriminant identity
  and the square-index pullback.
- `forced_square_unimodular_primitive` proves that an actual
  determinant-one substitution preserves primitive coordinates. It
  does not assert this for the square-index pullback.
- `forced_square_residue_shear` derives the new quotient and actual
  shear when the same root is represented by $`r+s^2t`$.

Positive definiteness, primitivity, proper ideal interpretation, Gauss
reduction, certificate bit lengths and the discussion of distributions
are ordinary proofs here. No probability of an odd relation or complete
factoring bound is asserted by the finite Lean identities.

All five statements passed Lean 4.35.0 against the repository's nine
pinned dependency revisions, with no dependency builds or warnings.
Their axiom reports use only subsets of the standard `propext`,
`Classical.choice` and `Quot.sound`. The checked source SHA-256 is
`04f6a19de2c0f965dce5afa01d8cb15bd623853aeabd1661af0a31996aae7232`;
the target-check log SHA-256 is
`e87b78e087cc619e3cd6524d4d4fd2f03f049d6710d1e4c6201b02dc6522e016`.

The 382-module registry and umbrella then passed with all nine pins
verified, reusing the checked module artifacts. The umbrella-check log
SHA-256 is
`7e001f6f6b1e95d9d74e56440f097f8f0a3d183aafdf15660344b3aa27042f26`.
