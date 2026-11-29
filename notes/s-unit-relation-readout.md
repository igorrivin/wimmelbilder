# Exact S-unit relations in place of square-class certificates

This is a constructive replacement for the certificate and square-root
readout in §§5.2–5.3 and Appendix E of the
[reviewed multilevel descent](https://crypto.sjtu.edu.cn/factoring.pdf).
It changes the descent to cancel large ideal valuations **over the
integers**, then uses an acquired integer multiplicative-relation lattice.
The readout uses modular exponentiation, without expanding an algebraic
square root. It removes this route's need for the factorial-size
Chebotarev certificate primes. It does not remove the cost of acquiring
the descent relations, or establish a smaller complete factoring
exponent or a new explicit constant. The previously reviewed algorithm
and its bound remain available independently.

The source paper used here is the November 26, 2026 PDF audited in
[the recursive bootstrap note](recursive-factorization-bootstrap.md).
Its retained rows currently have **even** valuations outside the small
and bad ideals. That property alone does not make them S-units and is
not the premise used below.

## 1. Literal signed descent

Keep the source's public field setup and all candidate predicates. In
field $K_j=\mathbb Q(\alpha_j)$, let

$$
 \xi_P=a_P-b_P\alpha_j,\qquad
 \psi_j(\xi_P)=a_P-b_Pm_j\pmod N.
$$

The leading coefficient, atom evaluations and numerical prime factors
used in denominators have verified unit images modulo $N$. Source
Lemma E.1 supplies the actual ideal label and valuation: at a primitive
point, each good rational prime $\ell$ dividing the primitive norm
occurs at one degree-one ideal, with valuation
$v_\ell(F_j(P))$. Good means that $\ell$ avoids the field's explicit
integer $D_j^*=e_j A_j\mathrm{disc}(f_j)$.

For **every** good prime $\ell>B$ in an atom's cofactor list, request
the source child at the same field and root label. If the atom has
signed multiplicity $c$ and valuation $v>0$ at that label, insert the
child atom with multiplicity

$$
                            c'=-cv.
$$

Pass-through levels introduce no atom. At the eventual active level,
the incoming prime exceeds the next cutoff and the child cofactor is
smooth below that cutoff. Its incoming valuation is therefore exactly
one (source A.3). This cancels $cv$ literally. Its other nonterminal
prime divisors are smaller, so induction down the finite levels cancels
all good primes above $B$. Repeated labels or points cause no problem:
the identity holds separately along every edge and their contributions
add. Bad primes and primes at most $B$ remain terminal.

The modular identity is preserved at each insertion. Source E.6 gives

$$
                  1=\frac{Q}{G(P)}\psi_j(\xi_P)\pmod N
$$

for an internal atom. Raising it to the signed integer $c'$ is valid
because both sides are units. Its rational correction is
$(Q/G(P))^{c'}$. Top atoms retain the source's signed rational
correction. Thus each completed row still has the checked identity

$$
 R_i=q_i\prod_j\psi_j(\gamma_{ij}),\qquad
 \gamma_{ij}=\prod_{P\text{ in field }j}\xi_P^{c_{i,j,P}},
 \qquad R_i=h_i^2\pmod N.
$$

Here $h_i$ is the saved private root, and all row data other than that
root are public. The rational $q_i$ has known signed factorization
supported on primes at most $B$ and the setup prime $Q$.

This is a compatible enlargement of the actual child list, not a new
unproved concentration premise. Source Appendix A.3 explicitly defines
its formal child-incidence count using **every distinct prime** in a
cofactor, including even valuations and primes later declared terminal.
The bad-incidence count gives terminal primes weight zero. Consequently
the same formal majorant and backward good-state argument bound the
enlarged list. The candidate tests, cofactor cutoff, child success
estimates and bound $M_c\le n+1$ on distinct children are unchanged.
One successful child is reused with its signed multiplicity; it is not
searched for $|c'|$ separate times.

The source's enforced value bound is $|F(P)|<2^n$, so each valuation is
less than $n$. With $j=O(\log n)$ levels, the number of occurrences
below one top request is at most $(n+1)^{j+1}$ and each signed
multiplicity has absolute value at most $n^{j+1}$. In particular,
the sum of absolute multiplicities is at most

$$
                [n(n+1)]^{j+1}=\exp(O((\log n)^2)).
$$

These are distinct costs: all actual atom occurrences are charged,
but their multiplicities are stored in binary with $O((\log n)^2)$
bits. The construction below avoids expanding their signed powers
into completed field elements.

## 2. A public rank bound without factoring the bad discriminants

Let $S_j$ contain all prime ideals above rational primes at most $B$
or dividing $D_j^*$. The preceding cancellation gives

$$
                         \gamma_{ij}\in\mathcal O_{K_j,S_j}^{\times}.
$$

The rank bound for this group is
$|S_j|+r_{1,j}+r_{2,j}-1\le |S_j|+d_j-1$. No basis of this group is
required. Its use is solely an existence bound for relations among
the supplied rows. If
$b_j=\lceil\log_2\max(2,|D_j^*|)\rceil$, then

$$
                  |S_j|\le d_j(\pi(B)+b_j).
$$

This upper bound needs the size of $D_j^*$, not its factorization or
the maximal order. The source's exact gcd tests decide whether a
candidate prime is terminal.

Place a row in the explicitly presented product algebra

$$
 E=\mathbb Q\times\prod_{j=1}^J K_j,\qquad
 g_i=(q_i,\gamma_{i1},\ldots,\gamma_{iJ})\in E^\times.
$$

The subgroup $H=\langle g_1,\ldots,g_m\rangle$ has free rank at most

$$
 r_*=\pi(B)+1+\sum_j\bigl(d_j(\pi(B)+b_j)+d_j-1\bigr).
$$

Each $d_j$ is odd, so the only roots of unity in $K_j$ are $\pm1$:
a root of unity of order greater than two has even cyclotomic degree,
which cannot divide $d_j$. Thus the 2-primary torsion of $H$ embeds
in $\{\pm1\}^{J+1}$. In particular

$$
              \dim_{\mathbb F_2}(H/H^2)\le r_*+J+1.
$$

Take $m=r_*+J+2$ rows, retaining repeated rows as distinct indices.
For the actual relation lattice

$$
 \mathcal L=\{e\in\mathbb Z^m:\prod_i g_i^{e_i}=1\},
$$

the quotient $\mathbb Z^m/\mathcal L$ is $H$. The preceding dimension bound implies
that $(\mathcal L+2\mathbb Z^m)/2\mathbb Z^m$ is nonzero. Hence
$\mathcal L$ contains a vector with an odd coordinate. Any integer
generating set of $\mathcal L$ contains such a vector; if every
generator were coordinatewise even, every generated vector would be
even. This is stronger than merely finding a nonzero rational kernel.

The new row count is explicitly paid. The support and rank bounds give
$m\le (J+1)\mathrm{poly}(n)(B+\max_j b_j)$ under the source's
field-size bounds, hence $m=\exp(O(\Lambda))$ at its current
parameters. Recompute the source's row-attempt cap with this $m$ in
place of its old column bound plus one. Its per-attempt row-or-factor
success bound is unchanged: the all-prime formal incidence majorant
already controls the enlarged child list. All failed trees, candidate
factorizations, field scans and retained-row arithmetic are charged
under those enlarged caps. Multiplicity propagation needs no further
random search. The old row cap is not silently reused.

## 3. Acquire atom relations, then pull them back to the rows

[Lenstra–Silverberg, Theorem 1.11(i)](https://arxiv.org/pdf/1509.08843)
gives a deterministic polynomial-time algorithm for the integer
multiplicative-relation kernel of a finite system of units in an
explicit finite-dimensional commutative $\mathbb Q$-algebra. The
algorithm returns integer generators, with their output bit lengths
included in the polynomial bound. Its Proposition 8.2 invokes Ge's
number-field relation algorithm; Algorithm 8.3 intersects the kernels
from the field components. It does not build their compositum or a
splitting field.

The algebra here satisfies that interface. Its dimension is
$1+\sum_jd_j$, not the product of degrees. Each field can use the
source's monic integral generator $\beta_j=A_j\alpha_j$ and its
explicit polynomial. Direct-product structure constants follow by
ordinary polynomial reduction. Even a dense structure-constant table
has size polynomial in this dimension and the field-description
height.

Apply the theorem to the **original atoms**, not to expanded rows.
Use one element of $E^\times$ for every retained atom occurrence:
it has $\xi_P$ in that atom's field coordinate and one in every other
coordinate. Also include the rational atoms $-1$, all used base
primes, and $Q$, each in the rational coordinate and one elsewhere.
Repeated atom occurrences may be retained as separate indices.
Every atom has a polynomial-size coordinate vector from the original
field and point data; no signed power is expanded.

Let $a_1,\ldots,a_s$ be this finite atom system and let

$$
 A:\mathbb Z^s\longrightarrow E^\times,
 \qquad u\longmapsto\prod_{k=1}^s a_k^{u_k}.
$$

The saved signed occurrences and rational prime exponents give an
explicit integer matrix $C\in\mathbb Z^{s\times m}$ with
$A(Ce)=\prod_i g_i^{e_i}$. Its entries are stored in binary. In
particular the field multiplicities have the bit bound above;
rational exponents add at most a factor $n$ per occurrence and
are summed over the charged list. Thus constructing $C$ is polynomial
in the actual list and input sizes. Densely materializing it, if
chosen, is also charged.

Theorem 1.11 supplies a matrix $R_A$ whose integer column span is
$\ker A$. Compute an integer generating set for

$$
 \ker_{\mathbb Z}[\,C\mid-R_A\,]
   =\{(e,z):Ce-R_Az=0\}
$$

by polynomial-time integer kernel/Hermite-normal-form arithmetic,
and project those generators onto their $e$ coordinates. This
produces **exactly** $\mathcal L$: $e$ is a row relation if and only
if $Ce\in\ker A$, equivalently $Ce=R_Az$ for some integer $z$.
The projection of a generating set generates the projection of the
whole kernel. This is an integer kernel, not a rational nullspace
with denominators cleared. The integer-kernel operation is the same
kind used in Lenstra–Silverberg Algorithm 8.3(v), with the
[polynomial integer-kernel algorithm in Lenstra, §14](https://library.slmath.org/books/Book44/files/06hwl.pdf).

The atom group need not consist of S-units. Only the represented row
group needs the rank bound in §2. Scanning the projected generators
therefore finds an odd $e$. The entire acquisition is polynomial
in the number of actual atoms and rows, the field descriptions, and
the **binary** signed-exponent matrix. There is no call to a hypothetical
compact-input version of Ge's algorithm: its input consists of the
small expanded atoms, and integer linear algebra supplies the compact
row-to-atom interface.

We use this published algorithmic theorem, not a fresh implementation
or replay of its proof. Its polynomial degree is not specified here.
Consequently this note does not substitute an unpriced small constant
into the source's explicit $10^{13}$ whole-algorithm bound. With the
source's current parameters, the full new input has
$\exp(O(\Lambda))$ bits, where
$\Lambda=(\log N)^{1/3}(\log\log N)^{2/3}$; polynomial processing
retains that scale with an unspecified constant.

Thus the readout overhead would be polynomial if a future source
supplied polynomially many fields, rows and actual atoms with
polynomial bit lengths. This statement does not make the present
relation source polynomial: its physical child searches and retained
atom counts are still paid at their proved sizes.

## 4. Direct modular readout of an odd exact relation

Choose $e\in\mathcal L$ with an odd coordinate by a deterministic
rule. Define componentwise Euclidean remainder and quotient

$$
 v_i=e_i\bmod2\in\{0,1\},\qquad
 w_i=\lfloor e_i/2\rfloor,\qquad e=v+2w.
$$

The tuple relation means simultaneously
$\prod_iq_i^{e_i}=1$ in $\mathbb Q$ and
$\prod_i\gamma_{ij}^{e_i}=1$ in every field. Applying the source's
localized evaluation maps to these identities and using the checked row identity gives

$$
                         \prod_iR_i^{e_i}=1\pmod N.
$$

Set

$$
 X=\prod_{i:v_i=1}h_i\pmod N,\qquad
 Y=\prod_iR_i^{-w_i}\pmod N.
$$

Then

$$
 X^2=\prod_iR_i^{v_i}
      =\left(\prod_iR_i^{-w_i}\right)^2=Y^2\pmod N.
$$

Only the binary lengths of $e_i$ enter the modular-exponentiation
cost. No element $\gamma_{ij}^{e_i}$, no integer $R_i^{e_i}$, and no
algebraic square root is expanded in this readout. The field relation
is evaluated through the localization generated by the original unit
atoms, not by assuming that every element of $K_j$ maps modulo $N$.
All rational denominators used by that map are already verified
units. Any newly used modular inverse is tested by gcd; a proper gcd
returns a factor. A nonunit with gcd $N$ is not inverted and rejects
the affected object. The existing row and field unit guards ensure
that this last branch does not remove an admitted row in the argument.

The odd coordinate ensures $v\ne0$. The selected vector depends only
on public fields and public rows. Conditional on that public
computation, the private roots at their distinct retained indices
still have the source's independent square-fiber symmetry, including
when public rows coincide. Thus $X/Y$ is uniform on the square roots
of one modulo odd $N$. If $N$ has at least two distinct prime factors,
$\gcd(X-Y,N)$ is proper with probability at least $1/2$. The source's
preprocessing handles even inputs and prime powers separately. No
runtime-based selection or conditioning on the private representatives
has been added.

## 5. What changes in the complete construction

The replacement needs more than a square-membership test: it changes
the rows to S-units, acquires their exact integer relation lattice,
and reads a root directly from an odd relation. The source's uniform
character certificate, its factorial-bit probe primes, and the final
algebraic-root sign search are unnecessary for this route.

Its arithmetic hypotheses and relation-acquisition costs remain. In
particular, rational eligibility and smoothness of the degree-$d$
algebraic values are not supplied by the relation algorithm. This
note does not establish a bound below the one-third scale. The old
proved implementation can be interleaved with this variant, accepting
only verified proper factors, to preserve its previously stated
expected bound without assigning an explicit constant to Ge's
polynomial. The extra variant then costs at most a constant-factor
slowdown to that preserved bound.

The [checked finite companion](s-unit-relation-readout-formalization.md)
proves the actual shared-atom expansion and integral-preimage certificate,
as well as the signed-exponent parity and modular-root identities
displayed above. Literal ideal descent,
S-unit rank, the published relation algorithm, private-root probability
and all complexity statements in this note are ordinary mathematics.
