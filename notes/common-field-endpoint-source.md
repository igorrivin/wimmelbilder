# Acquiring a common field for an arbitrary list of unit images

The unit images can now be acquired together in one field. For an odd
integer $`N\ge3`$ and $`k\ge1`$ distinct unit residues
$`R_i\ne1`$, the construction below either returns a proper factor
or acquires a one-real field of degree $`2k+1`$, a simple evaluation
map modulo $`N`$, and $`k`$ global norm-one units with images
$`R_1,\ldots,R_k`$. All construction work is deterministic polynomial
in the written input. No prime labels, integer factorizations or
unproved admission event are needed.

The field has unit rank exactly $`k`$. Thus this is a common-field
acquisition theorem, not a guarantee of a useful relation. In particular,
a rank count at equality does not supply a square-event probability.

## 1. The public input and the two endpoint tests

Write $`n`$ for the bit length of $`N`$. Unit tests use gcds.
For the main construction, put

$$
 w_0=1,\qquad w_i=[R_i]_N\quad(1\le i\le k).
$$

All weights are positive $`N`$-units, less than $`N`$, and distinct.
Let $`m=k+1`$ and $`d=2m-1`$. The minimum is $`w_0=1`$;
write $`w_b`$ for the maximum. Since
$`0<w_b-w_0<N`$, its gcd with $`N`$ is either one or a proper
factor. Return a proper factor if found.

For either endpoint $`e\in\{0,b\}`$, compute

$$
 P_e=w_e\prod_{j\ne e}w_j^2,\qquad
 S_e=w_e^{-1}+2\sum_{j\ne e}w_j^{-1}\pmod N.
$$

Every inverse here has already been justified by the weight unit gates.
The two residues satisfy

$$
 S_0-S_b=w_b^{-1}-w_0^{-1}
          =\frac{w_0-w_b}{w_0w_b}.
$$

Their difference is an $`N`$-unit on the remaining branch. Test
$`\gcd(S_0,N)`$. If it is one, use the minimum endpoint. If it
is proper, return that factor. If it is $`N`$, then $`S_0=0`$
modulo $`N`$, so $`S_b`$ is a unit and the maximum endpoint
can be used. This acquires a simple map; it does not assume one.

For a general supplied list of distinct positive $`N`$-unit
weights, the same argument applies under the explicit guard
$`w_{\max}-w_{\min}<N`$. The canonical-residue choice above
satisfies that guard automatically.

## 2. Exact values, irreducibility and signature

Define

$$
 h_e(T)=(T-w_e)\prod_{j\ne e}(T-w_j)^2,\qquad
 f_e(T)=1+C_e h_e(T).
$$

Chinese remaindering acquires

$$
 C_eP_e\equiv1\pmod N,\qquad C_e\equiv2\pmod4.
$$

Use the positive representative $`0<C_e<4N`$ at the minimum
endpoint, and the negative representative $`-4N<C_e<0`$ at
the maximum. Since $`N`$ is odd, both choices are available.
The constant coefficient is $`1-C_eP_e`$, and hence

$$
 f_e(0)\equiv0\pmod N,\qquad f_e(w_i)=1\quad\text{for every }i.
$$

The leading coefficient $`C_e`$ is an $`N`$-unit. Differentiating
the actual product gives

$$
 f_e'(0)\equiv S_e\pmod N,
$$

which is a unit by the endpoint selection.

The reciprocal polynomial $`T^d f_e(1/T)`$ is Eisenstein at two.
Its leading coefficient is the odd integer $`1-C_eP_e`$;
every other coefficient is divisible by two; and its constant
coefficient $`C_e`$ is not divisible by four. The original
polynomial is primitive: a common coefficient divisor would divide
both $`C_e`$ and $`1-C_eP_e`$. Eisenstein and reversal therefore
prove irreducibility over $`\mathbb Q`$. No field rejection loop
is present.

The [actual irreducibility proof](endpoint-field-algebra-formalization.md)
is now formalized over both $`\mathbb Z`$ and $`\mathbb Q`$;
the coefficient congruence, rather than irreducibility, is its premise.

For the minimum endpoint, $`h_e(T)\ge0`$ when $`T\ge w_e`$,
so $`f_e(T)\ge1`$ there. For $`T<w_e`$,

$$
 -h_e(T)=(w_e-T)\prod_{j\ne e}(w_j-T)^2
$$

is positive and strictly decreasing as $`T`$ increases. It decreases
from infinity to zero. Thus $`f_e`$ increases from negative infinity
to one and has exactly one real root, lying to the left of all nodes.
For the maximum endpoint, $`h_e(T)\le0`$ to its left and
$`C_e<0`$, so again $`f_e\ge1`$ on that side. To the right,
$`h_e`$ is positive and strictly increasing from zero to infinity;
$`f_e`$ decreases from one to negative infinity. This also gives
exactly one real root.

Let $`K=\mathbb Q(\alpha)`$, where $`f_e(\alpha)=0`$.
It has degree $`d=2k+1`$ and signature $`(1,k)`$.

## 3. The actual global units and their images

For $`i>0`$, set

$$
 \eta_i=\frac{w_i-\alpha}{w_0-\alpha}.
$$

These are global units even though $`f_e`$ need not be monic.
To prove this without maximal-order computations, form the integer
polynomial

$$
 A_i(Z)=(1-Z)^d
           f_e\left(\frac{w_i-Zw_0}{1-Z}\right).
$$

Expansion clears the denominator. Its constant coefficient is
$`f_e(w_i)=1`$, and its coefficient of $`Z^d`$ is
$`(-1)^d f_e(w_0)=-1`$. Hence $`-A_i`$ is monic with
constant coefficient $`-1`$ and annihilates $`\eta_i`$.
The inverse of $`\eta_i`$ is also integral, by that constant
coefficient. Since $`w_i\ne w_0`$, solving the displayed ratio
for $`\alpha`$ shows that $`\mathbb Q(\eta_i)=K`$.
Its minimal polynomial therefore has degree $`d`$ and equals
$`-A_i`$. In particular,

$$
                       \mathrm{Nm}_{K/\mathbb Q}(\eta_i)=1.
$$

All these polynomials and inverse certificates can be expanded in
polynomial written work. Evaluation at $`\alpha=0`$ gives the
desired images:

$$
                       \eta_i\longmapsto w_i/w_0=R_i.
$$

The [global-unit formalization](endpoint-field-algebra-formalization.md)
now derives integrality of this actual ratio and its inverse from the
two value-one equations and the field root. It constructs a unit in
the actual integral closure. The norm-one identification above remains
an ordinary proof.

For general weights, it gives their actual ratios. If
$`w_i=p_i z_i^2`$ arose from the
[known-square parent construction](known-square-parent-lifts.md),
the public correction $`z_i/z_0`$ preserves the original saved
roots as already proved there.

## 4. An integral model and legal square readout

An explicit monic model avoids any assumption about specializing a
nonmonic order. Write $`C=C_e`$, $`f=f_e`$, and put

$$
 \gamma=C\alpha,\qquad G(Y)=C^{d-1}f(Y/C).
$$

The leading term of $`G`$ is $`Y^d`$. For each other coefficient,
the power of $`C`$ is nonnegative, so $`G\in\mathbb Z[Y]`$.
It is irreducible and

$$
 G(0)\equiv0\pmod N,\qquad
 G'(0)=C^{d-2}f'(0)\pmod N.
$$

Thus $`G'(0)`$ is an acquired unit. The unit coordinates are
$`(Cw_i-\gamma)/(Cw_0-\gamma)`$; their displayed denominators
map to the units $`Cw_0`$.

More generally, if a subsequent exact square test acquires
$`\beta^2=\prod_i\eta_i^{a_i}`$, then $`\beta`$ is an algebraic
integer. The usual trace-dual formula for the monogenic order gives
$`G'(\gamma)\beta=B(\gamma)`$ for an acquired
$`B\in\mathbb Z[Y]`$ of degree less than $`d`$. Evaluating
$`B(0)/G'(0)`$ therefore gives the required modular root.
No factorization of $`C`$, the discriminant or the order index
is needed to legalize this evaluation.

For completeness, the numerator can be written coefficientwise as

$$
 B(T)=\mathrm{Tr}_{K/\mathbb Q}
          \left(\beta\,\frac{G(T)}{T-\gamma}\right).
$$

Synthetic division gives integral coefficients inside the trace, so
$`B`$ has integer coefficients. In the sum over embeddings,
evaluation at $`T=\gamma`$ kills every term except the one
equal to $`\beta G'(\gamma)`$. This also proves the trace-dual
identity directly. Acquisition and evaluation have polynomial cost
in the written field and the supplied square-root certificate.

This is a readout after an actual square certificate. It does not
acquire a nonzero square parity by itself. In particular, the cost of
an entire square-kernel computation must still be charged when the
degree grows.

## 5. Complete construction cost and private choices

For canonical residue weights, $`W=\max_iw_i<N`$,
$`|C|<4N`$, and the expanded coefficients of $`f`$ have
$`O(n+d\log(1+W))=O(kn+n)`$ bits. The monic model and all
unit coordinate and inverse descriptions also have polynomial
bit length in $`k,n`$. Integer arithmetic, extended gcd,
Chinese remaindering and polynomial expansion pay the entire
deterministic construction.

For a source initially expressed through $`E=(r,Q)`$ with
$`1\le r<Q`$ and $`\gcd(r,Q)=1`$, extended gcd supplies
an integer $`V`$ with $`\det(E,V)=1`$. Replacing its points
by $`E+w_iV`$ retains $`G(P_i)=-w_i`$. Pulling the
homogenized $`f`$ back through the unimodular basis $`[V,E]`$
gives common value one at those points and the required root at
$`E`$. Point coordinate bits are $`O(\log Q+\log W)`$;
form coefficient bits are
$`O(n+d\log W+d\log Q)`$. This general-weight application retains
the guard $`w_{\max}-w_{\min}<N`$ from Section 1. For the
known-square scale, the stronger check $`B^2L<N`$ suffices.
With that scale chosen
with this same $`d=2m-1`$, this is
$`O(n+d\log(m+2))`$ for the coefficients. This replacement
does not retain the earlier three-candidate denominator parity law.
The monic integral model can have larger coefficients, still with
polynomial bit length. The short point bound does not assert that
every subsequent field operation is a smaller-input factoring call.
Without the width guard one can instead use canonical residue ratios
as in Section 1; that does not retain the short point-height estimate.

Every choice above uses only the public residues and public integer
data. If $`N=pq`$ with distinct odd primes and the supplied
$`h_i^2=R_i`$ retain their full joint root fibers, those same
$`4^k`$ choices remain uniform conditional on a successful
public construction. No root is used to select a field coefficient.
Gcd exits are themselves verified factors.

Repeated residues can be handled before constructing the field.
$`R_i=1`$ gives the public square certificate on row $`i`$;
$`R_i=R_j`$ gives
$`R_iR_j=R_i^2`$ on rows $`i,j`$. With independent retained
root directions, either certificate factors with probability one half
under the ordinary saved-root comparison. Such comparisons must use
the original incidence rows when the inputs were products of a
smaller list of saved roots.

The norm-one unit group of a one-real degree-$`2k+1`$ field is
torsion-free of rank $`k`$. Our construction supplies exactly
$`k`$ units. This closes common-field acquisition at rank equality;
it does not prove either an extra independent unit or a favorable
square-parity rate.

## 6. The first square condition is explicit

For two weights $`a<b`$, use the minimum-endpoint field and write
$`D=b-a`$, $`c=CD^3`$, and
$`\eta=(b-\alpha)/(a-\alpha)`$. Its minimal polynomial is

$$
 H(Z)=Z^3-(c+3)Z^2+3Z-1.
$$

The element $`\eta`$ is a square in its cubic field if and only if
there is an odd integer $`t`$ with

$$
              4c=(t+1)^3(t-3).
$$

Indeed, a norm-one square root has minimal polynomial
$`Y^3-sY^2+tY-1`$. Comparison after squaring gives
$`s^2-2t=c+3`$ and $`t^2-2s=3`$. Eliminating
$`s=(t^2-3)/2`$ gives the displayed equation. Conversely,
those integer equations imply

$$
 (sZ+1)^2-Z(Z+t)^2=-H(Z),
 \qquad
              \sqrt{\eta}=\frac{s\eta+1}{\eta+t}.
$$

The denominator is nonzero because $`\eta`$ has degree three.
For example, $`D=4,C=54,t=11,s=59`$ gives a genuine global
square; rank equality does not forbid every favorable specialization.

But the public calibration $`Cab^2\equiv1\pmod N`$ eliminates
the small determinant from the condition. For $`R=b/a`$, it becomes

$$
             4(R-1)^3=R^2(t+1)^3(t-3)\pmod N.
$$

On the branch where $`D`$ and $`f'(0)`$ are units,
$`H'(R)=D^2 f'(0)/a`$ is a unit. The preceding identity
shows that $`R+t`$ is then a unit as well: a prime dividing it
would divide $`sR+1`$ and, by differentiation, $`H'(R)`$.
Consequently the acquired parameter $`t`$ itself supplies the
public root $`(sR+1)/(R+t)`$. Factoring the small determinant
alone does not acquire that parameter.

One rational parametrization illustrates the private-choice issue.
Set

$$
 h=(q^2+1)/2,\qquad
 t=\frac{1+(h+1)q}{h},\qquad R=h^2,
$$

on the unit-denominator branch. It satisfies the modular equation,
but its reader returns $`h`$ itself. Publishing the certificate
therefore fixes the target relative sign. This parametrization is
not a replacement for the retained full-fiber input law.

These calculations identify the next arithmetic question for this
particular family. The common field and its unit images are acquired;
a useful square relation still needs its own proved frequency or
construction. No complete factoring exponent follows from the
rank-equality source alone.

The [formal scope](common-field-endpoint-formalization.md) separates
the five finite Lean statements from these ordinary field, cost and
source-law proofs.
