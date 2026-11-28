# One-hot prefix values and an idempotent semantic readout

The actual semiprime promise gives more than an odd total parity.
Exactly one original source cell contains the smaller prime. This turns
the complete valued relation family into a finite candidate set, and
can determine an upper-prefix answer whose coefficient vector is not
in the acquired linear relation span.

This is a consequence of the actual source partition and nonwrapping
divisor interpretation. It is not a claim that arbitrary binary count
vectors are one-hot, or that a surviving candidate is a certified factor.

## 1. The actual local count vector

Let $N=pq$ with distinct odd primes $p<q$, and
$S=\lfloor\sqrt N\rfloor$. The only divisor of $N$ in $[2,S]$ is
$p$. The retained source cells partition $[2,S]$, including their empty
odd masks. Their cofactor-tightened rectangles satisfy

$$
 z_i:=\kappa_N(D_i)
      =\#\{d\in A_i:d\mid N\}\bmod2
      =[i=i_*]
$$

for the unique cell $i_*$ containing $p$. Thus $z=e_{i_*}$, not just
$\sum_i z_i=1$ in $\mathbb F_2$.

All following relation values refer to these **original** counts.
If an implementation first projects point coordinates or removes known
diagonals, it must restore their scalar corrections before forming the
observations below.

## 2. Exact candidate signatures

Suppose the acquired valued relations are $a_r\cdot z=b_r$.
Define

$$
                  J=\{i:\ \forall r,\ a_r(i)=b_r\}.
$$

Since $a_r\cdot e_i=a_r(i)$, the feasible one-hot vectors are exactly
$\{e_i:i\in J\}$. In particular $i_*\in J$, so $J$ is nonempty
on the promised input with correct acquired values. An empty $J$ signals
inconsistent premises or values; it is not a parity answer.

A basis of the complete valued relation space suffices. Every omitted
relation is a linear combination with the corresponding combination of
right-hand sides, so it gives no additional candidate restriction.
Conversely, testing only individual obligation generators can miss the
readable combinations that would exclude a candidate.

For any query coefficient vector $w$, its original value is $w(i_*)$.
It is determined by the one-hot observations exactly when $w$ is
constant on $J$. If its values differ at two surviving indices, their
two one-hot vectors satisfy all observations and give different answers.
These are formal alternatives in the local count model, not two proved
factorizations or inverse permutations.

The actual upper-prefix query uses the indicator $w_i=[A_i\subseteq
[a,S]]$, with its certified zero-row reduction. Thus all surviving
candidate cells lying on one side of the reached cut suffice to answer
the query. Linear-span readability is a sufficient special case.

The test costs $O(qr)$ binary/index operations for $q$ labelled cells
and $r\le q$ supplied relation-basis rows, plus $O(q)$ per query.
It uses the original relation values, not merely their homogeneous
coefficient rank or the projected right-hand sides.

## 3. All one-hot consequences at once

For nonempty $J$, let

$$
 E_J=\{u\in\mathbb F_2^q:\ u(i)=0\text{ for every }i\in J\}.
$$

This is the span of the coordinate unit vectors at excluded cells.
The complete space of one-hot-readable queries is

$$
 \{w:w\text{ is constant on }J\}
          =\mathrm{span}\{\mathbf1\}+E_J,
 \qquad \dim=q-|J|+1.
$$

Indeed subtract the common value times $\mathbf1$; the remainder
vanishes on $J$. Every excluded original count is zero. The value of
$b\mathbf1+u$, with $u\in E_J$, is $b$. The nonempty condition makes
this common value unique.

Let $L$ be the complete acquired local relation space, with its original
linear value functional $\gamma$. The annular promise supplies
$\mathbf1\in L$ with value one. Every $\lambda\in L$ is constant
on $J$, with common value $\gamma(\lambda)$. Therefore

$$
                       L+E_J=\mathrm{span}\{\mathbf1\}+E_J.
$$

Adjoining all excluded-cell zeros already gives every one-hot consequence
on this same labelled family.

## 4. Why no repeated alignment closure is needed

Let $D:\mathbb F_2^q\to V$ be the actual map of corrected target
coefficients, and let $A\subseteq V$ be the complete acquired alignment
and baseline span. Thus $L=D^{-1}(A)$. For every subspace $E$,

$$
                 D^{-1}\bigl(A+D(E)\bigr)=D^{-1}(A)+E.
$$

No injectivity of $D$ is required. If $Dx=a+De$ with $a\in A$ and
$e\in E$, then $D(x-e)=a$, proving the nontrivial inclusion. The
reverse inclusion follows by applying $D$.

Apply this to $E=E_J$. Adding the excluded local rows cannot produce
other local relations beyond $L+E_J$, which is already the full
one-hot-readable space above. Every remaining $e_i$, $i\in J$, still
satisfies those added zero observations. Hence the candidate set is
unchanged: the semantic readout is **idempotent after one complete
linear-family acquisition**.

The scalar statement must use the same corrections. An excluded full
rectangle $D_i$ has original value zero; if its projected coefficient
row removed a known value $c_i$, that projected row receives value
$c_i$, not automatically zero. Actual-kernel consistency makes the
old and added values agree on their intersection.

The conclusion concerns this fixed target family and fixed alignment
menu. Refining the partition introduces new target directions, and a
new readable family changes $A$; either can supply further information.
Excluded-cell zeros can be retained for those future stages with their
proofs and costs. Repeating the same complete alignment acquisition on
the unchanged family adds nothing after this one-pass readout.

No probability that $J$ fits inside the requested half is proved here.
That is a sharper arithmetic target than requiring the raw query vector
to lie in the original linear span.
