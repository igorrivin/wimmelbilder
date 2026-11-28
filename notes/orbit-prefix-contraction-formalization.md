# Checked finite orbit-prefix contraction

[OrbitPrefixContraction.lean](../formalization/Wimmelbilder/OrbitPrefixContraction.lean)
contains six finite theorems. For an arbitrary sequence $w$ in a
commutative ring, it defines the actual sum
$$
 H_w(n)=\sum_{0\le q<\lfloor n/2\rfloor}w(2q+(n\bmod2)).
$$
The first four statements prove the zero and one cases, the two-step
recurrence $H_w(n+2)=H_w(n)+w(n)$, and
$H_w(n)+H_w(n+1)=\sum_{i<n}w(i)$. These are ordinary finite-sum
identities and do not need characteristic two.

In characteristic two the main theorem proves
$$
 \sum_{i<r}\sum_{j<s}w(i+j)=H_w(r)+H_w(s)+H_w(r+s)
$$
for arbitrary natural $r,s$, including zero. It follows by induction and
the proved adjacent-prefix identity; the rectangular contraction is not
a supplied hypothesis.

The final theorem substitutes $w(n)=t^n$ and proves the actual ring
identity
$$
 \left(\sum_{i<r}t^i\right)\left(\sum_{j<s}t^j\right)
 =H_{t^\bullet}(r)+H_{t^\bullet}(s)+H_{t^\bullet}(r+s).
$$
Thus the checked statement can be instantiated in a polynomial ring or
a cyclic group algebra. No assumption that the prefix lengths are less
than a group period is needed.

The first target check and then-current registered 152-module umbrella
passed in session 99561, exit zero. All six axiom reports contain only
propext, Classical.choice and Quot.sound; there is no custom axiom,
sorry or native_decide. Two harmless linter messages refer to the
same unnecessary tactic-sequencing operator. No dependency was built and
no numerical observation was executed. The module is now registered;
the later integration check includes it in the 155-module umbrella.

The [ordinary application](carry-orbit-prefix-contraction.md) identifies
$w$ with an actual inverse-kernel row sequence and uses the existing
transport/involution identities to acquire its selected prefixes from
two dyadic root sets. The carry cocycle, mask compiler, finite-field
sampling interpretation, representation acquisition and runtime bounds
are not claimed as part of these six statements.
