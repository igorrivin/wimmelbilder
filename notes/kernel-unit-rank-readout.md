# One known kernel unit supplies an additional rank direction

The [power-of-two relation readout](two-primary-relation-readout.md)
now processes the acquired relation directly, without using the
house-based order bound below. Its polynomial expected processing
also applies to polynomially many helpers. The rank and source
conditions remain necessary inputs to this application.

Suppose a supplied number field contains $s$ global units with saved
private square roots modulo an odd semiprime, together with a non-torsion
global unit $V$ whose public image is $1$. The extra unit has no fresh
private root. Nevertheless, it raises the sufficient free-rank bound
from $s-1$ to $s$: divide an acquired relation by the gcd of its **seed
coordinates only**. The resulting public product has polynomially
bounded order when the degree and the logarithmic house of $V$ are
polynomially bounded. The existing repeated-image readout then applies.

The proof acquires no fundamental unit, saturated unit basis, algebraic
root or modular discrete logarithm. It is a supplied-model readout and
a conditional expected-work theorem. It does not acquire a useful
distribution of the supplied models.

## 1. Supplied data and the exact rank hypothesis

Fix $N=pq$ with distinct odd primes and an integer $s\ge1$.
An admitted model supplies a number
field $K$ of degree $d\le D$, explicit global units
$U_1,\ldots,U_s,V$, and a valid multiplicative specialization on the
subgroup they generate such that

$$
       U_i\longmapsto R_i=h_i^2\pmod N,
       \qquad V\longmapsto1\pmod N.
$$

Here $h_i$ are the saved private unit roots. The specialization must
preserve actual algebraic equalities, including negative powers.
An actual ring evaluation on the units and their integral inverses
suffices. It need not be defined on every element of the maximal order.

Assume that $V$ is non-torsion and that

$$
 \mathrm{rank}\langle U_1,\ldots,U_s,V\rangle\le s,
 \qquad
 \mathrm{house}(V):=\max_{\sigma:K\hookrightarrow\mathbb C}
                  |\sigma(V)|\le2^B,
$$

where $B\ge1$ and $D\ge1$ are public integers, uniformly bounded for
every model that this run may admit. An upper bound $s$ for the whole
field's free unit rank is sufficient, but the theorem needs only the
displayed subgroup rank. The rank counts all $s+1$ actual units; it is
not a count of independent private roots.

All field coordinates, structure constants, atoms and certificates
have their full explicit input length charged. Global-unit membership
and the rank bound must follow from the construction or supplied exact
certificates; they are not granted by a field or unit-group oracle.
Non-torsion can be checked in polynomial work: a root of unity in a
degree-$d$ field has order at most $2d^2$, so test $V^j\ne1$ for
$1\le j\le2d^2$ by exact arithmetic. These are polynomially many
polynomial-size powers.

A house cap is also acquired from explicit coordinates. The conjugates
of $V$ are eigenvalues of its rational multiplication matrix. If its
entries have absolute value at most $2^{L_V}$, the maximum row-sum
bound gives $\mathrm{house}(V)\le d2^{L_V}$. Thus
$B=\max(1,L_V+\lceil\log_2 d\rceil)$ suffices. Constructing the
matrix and this integer cap costs polynomial work in the expanded
input. Across adaptive calls, use a common cap from the permitted
input size, not an unbounded sequence of per-call caps.

The source law is the same full-history law as in
[torsion-image pooling](torsion-image-pooling.md). Conditional on every
preceding history and on all current public data, the $h_i$ are
independent uniform choices from their four-element root fibers.
Model selection and every algebraic computation use only the public
images and independent public coins. The $R_i$ themselves may be
correlated and need not be uniform. No root of $V$ is counted as a
fresh random variable.

## 2. Acquire a relation, then divide only the seed part

The exact integer relation lattice is

$$
 \mathcal L=\{(a,b)\in\mathbb Z^s\times\mathbb Z:
                      \prod_iU_i^{a_i}V^b=1\}.
$$

It has positive rank: the source lattice has rank $s+1$, while its
image has free rank at most $s$. Finite torsion does not change this
calculation. A nonzero relation is acquired in deterministic polynomial
time in the complete explicit input by
[Lenstra--Silverberg, Theorem 1.11(i)](https://arxiv.org/pdf/1509.08843),
which computes the kernel for a finite system of units in an explicitly
presented rational algebra. Its dimension is part of the input; it
need not be fixed. This theorem does not solve modular logarithms.

Every nonzero $(a,b)\in\mathcal L$ has $a\ne0$: otherwise $V^b=1$
and the non-torsion hypothesis forces $b=0$. Set

$$
 q=\gcd_i|a_i|>0,
 \qquad e_i=a_i/q,
 \qquad U=\prod_iU_i^{e_i}.
$$

Thus $e$ is a nonzero primitive vector and

$$
                              U^q=V^{-b}.
$$

There is no assertion that $q$ divides $b$. Dividing the entire
$(s+1)$-coordinate vector would not establish the required primitive
seed direction. Conversely, the present division need not make $U$
an algebraic root of unity. The next section controls its modular
image without asserting either property.

The algorithm computes only

$$
                 \omega=\prod_iR_i^{e_i}\pmod N,
                 \qquad Z=\prod_i h_i^{e_i}\pmod N.
$$

The acquired exponents have polynomial binary length, so these signed
modular powers cost polynomial bit work. The possibly large expanded
algebraic product $U$ is used only in the proof. A shared-atom
representation can instead use the exact lattice pullback in
[the shared-atom readout](s-unit-relation-readout.md), with its atom
table and integer-kernel costs charged.

## 3. The saturated line bounds the public order

Let $E=O_K^\times$ and let $\mu_K$ be its finite torsion subgroup.
Dirichlet's theorem makes $E/\mu_K$ a free abelian group. The
intersection of this lattice with the rational line through the
nonzero class of $V$ is a rank-one saturated subgroup. Choose its
primitive generator and a unit representative $\varepsilon\in E$,
orienting it so that

$$
               V=\zeta_0\varepsilon^k,
               \qquad U=\zeta_1\varepsilon^l,
               \qquad k\ge1,\quad l\in\mathbb Z,
               \quad\zeta_0,\zeta_1\in\mu_K.
$$

The second representation follows from $q[U]=-b[V]$ in the free
quotient. The unit $\varepsilon$ is non-torsion. Its existence is a
lattice fact used for a bound; neither it nor the integers $k,l$ are
computed by the algorithm.

[Dimitrov, Theorem 1](https://arxiv.org/pdf/1912.12545) states that a
monic irreducible noncyclotomic integer polynomial of degree $m>1$
has a root of modulus at least $2^{1/(4m)}$. Apply this to the minimal
polynomial of $\varepsilon$. Its degree is at most $d$ and cannot be
one, since the rational global units are torsion. All its conjugates
occur among the embeddings of $K$. Roots of unity have modulus one,
so

$$
       2^{k/(4d)}
          \le\mathrm{house}(\varepsilon)^k
          =\mathrm{house}(V)\le2^B,
       \qquad k\le4dB.
$$

Put $w=|\mu_K|$. This group is cyclic and $\varphi(w)\le d$.
The elementary bound $\varphi(t)^2\ge t/2$, proved in the pooling
note, gives $w\le2d^2$. Killing the two torsion factors now yields
the exact equality

$$
                             U^{kw}=V^{lw}.
$$

Both sides belong to the originally supplied subgroup, on which the
specialization is defined. It is therefore legitimate to specialize
this equality even if no evaluation of $\varepsilon$ or the
$\zeta_j$ has been acquired. Since $V$ maps to one,

$$
                         \omega^{kw}=1\pmod N,
                         \qquad kw\le8d^3B\le T,
                         \qquad T:=8D^3B.
$$

This order bound is independent of the numerical size of the relation
gcd $q$. Bounding the binary length of $q$ alone would not suffice.
No order computation or root extraction is performed here.

## 4. Fresh-root pooling and complete charged work

Use the same dictionary algorithm as in
[torsion-image pooling](torsion-image-pooling.md), with keys $\omega$
and stored roots $Z$. Initialize with the known root $1$ of key $1$
if desired. The fixed set containing every possible key is

$$
 \Omega_T(N)=\bigcup_{1\le t\le T}
       \{z\in(\mathbb Z/N\mathbb Z)^\times:z^t=1\},
 \qquad |\Omega_T(N)|\le M_T:=\sum_{t=1}^Tt^2.
$$

The bound follows by counting at most $t$ roots over each prime field.
It holds even when the characteristic divides $t$. The algorithm
does not know $p,q$ and does not enumerate $\Omega_T(N)$; it stores
only encountered residues. Uniform caps $D,B$ keep the same finite
set valid for adaptively changing fields and relations.

Conditional on all previous history, current public data and the
chosen primitive $e$, write $h_i=b_i\tau_i$ for fixed reference
roots $b_i$. The $\tau_i$ are independent uniform elements of
$C_2\times C_2$. At least one $e_i$ is odd, so
$\prod_i\tau_i^{e_i}$ is uniform in that group. Thus $Z$ is uniform
over the four roots of $\omega$. This remains true after conditioning
on the public event that its key has appeared before. Comparing with
the stored root by $\gcd(Z-Z_{\rm old},N)$ succeeds with probability
exactly $1/2$, conditional on the complete past.

At most $M_T$ models introduce new keys. For repeated-key comparisons,
iterated conditional expectation bounds the chance that the first
$j$ repeats all fail by $2^{-j}$. Hence at most two repeats are
needed in expectation, and the expected number of admitted models
is at most $M_T+2$. This argument assumes neither independent keys
nor independence between the work and outcome of a model acquisition.

More explicitly, suppose every reached call, conditional on its full
history, returns a verified factor or a fresh model satisfying these
conditions, with expected charged work at most $C(n)$. This charge
includes every rejected proposal, construction and validation step.
Let $L(n)$ uniformly bound explicit model input length, and let
$P(n,L,D,B)$ bound its deterministic processing work, including the
relation engine, modular powers and dictionary. Then

$$
       \mathbb E[\text{total work}]
          \le(M_T+2)\bigl(C(n)+P(n,L(n),D,B)\bigr).
$$

Each call is charged on its past-measurable event of being reached.
The same new-key/repeat accounting permits early factor exits, so
the bound includes acquisition calls as well as admitted models.
If $D,B,L,C$ are polynomial in $n$, this is polynomial expected
work. An unproved admission cost is not supplied by the readout.

If $V$ is torsion, the rank-$s$ hypothesis gives no such extra
direction: an acquired nonzero relation could involve only $V$.
In that case use the original pooling theorem only when the $s$
seed units themselves have free rank less than $s$, or return an
explicit rejection. Similarly, odd field degree does not by itself
give the old three-model bound here. The primitive seed product $U$
can be non-torsion even in odd degree; its image order is bounded by
$kw$, not just by $w$.

## 5. Component extraction and the adaptive coordinate unit

Suppose a supplied monic $F\in\mathbb Z[Y]$ has $F(0)=\pm1$,
$F(1)=0\pmod N$, and $\mathrm{Res}(F,h_i)=\pm1$ for each of the
$s$ actual seed atoms. Factor $F=\prod_j f_j^{m_j}$ over
$\mathbb Q$. The factor-or-field algorithm in
[the extraction note](factor-or-field-extraction.md) either finds
a proper gcd or selects a component with $f_j(1)=0\pmod N$.
All component constants and atom resultants are $\pm1$.

In a selected component set $V=Y\bmod f_j$. It is a global unit
with an inverse already in $\mathbb Z[V]$, and evaluation $V\mapsto1$
is a valid unital ring map. Test that $V$ is non-torsion. If it is,
the sufficient component signature inequality is now

$$
                   d_j+r_j\le2s+2,
$$

because the field's free unit rank is $(d_j+r_j)/2-1\le s$.
Here $r_j$ is the number of its real embeddings. If $V$ is torsion,
the original inequality $d_j+r_j\le2s$ still suffices for the old
seed-only readout. The algorithm can check these alternatives for
every full-gcd component and reject if none qualifies. If all
components satisfy the applicable alternatives, a proper factor or
eligible component is guaranteed. Repeated factors cause no problem.

In particular, every component passes one of these two alternatives
under either whole-polynomial signature condition:

* $\deg F=2s$ and $F$ has at most two distinct real roots;
* $\deg F=2s+1$ and $F$ has at most one distinct real root.

The degree and real-root counts give $d_j+r_j\le2s+2$ in each
case. If the coordinate $V$ is torsion, its minimal polynomial $f_j$
is cyclotomic. A cyclotomic factor of degree greater than one has
even degree, no real roots, and in both cases degree at most $2s$.
Its free unit rank is therefore at most $s-1$. The degree-one
cyclotomic cases have rank zero and also satisfy the old bound.
Thus the torsion fallback is valid for these two particular
whole-polynomial conditions. In the general component test, a
cyclotomic factor of degree $2s+2$ has rank $s$ and does not supply
that fallback; it must be rejected unless an additional seed-rank
deficiency is established.

These conclusions still require all the initial unit-resultant,
constant-term, modular-root and fresh-source conditions. They relax
the sufficient signature tests, without acquiring polynomials that
satisfy them.

If the coefficients of $F$ have absolute value at most $2^{H_F}$,
Cauchy's bound puts every root of $F$ inside $|z|\le1+2^{H_F}$.
One may therefore use the explicit uniform cap $B=H_F+1$, without
computing the house or a fundamental unit. Rational factorization,
real-root counting, component evaluation and the non-torsion test
are polynomial in the full input. Component selection uses only
public data and preserves the original private fibers.

For the adaptive family put $k_i=Y^2+C_iY-1$, $H=\prod_i k_i$
and $F=H-A$, with $\deg A<2s$. Monicity of $A$ is unnecessary. The coordinate-unit
application additionally requires $F(0)=\pm1$; it must be checked
and is not automatic for an arbitrary interpolant. The common-power
choice $A=-Y^{2e}$ has that property when $e>0$.
The known image $Y\mapsto1$ is an arithmetic kernel direction,
not an extra independent seed.

There is a paid way to supply this coordinate unit when the adaptive
interpolant has two degrees of slack. If $\deg A\le2s-3$, replace it
by $A'=Y^2A$. This preserves integrality and $A'(1)=A(1)$, changes
every remainder from $-Y^{2e_i}$ to $-Y^{2(e_i+1)}$, and preserves
the unit resultants because $\mathrm{Res}(Y^2,k_i)=1$. The new
completion

$$
                  F'=H-Y^2A
$$

is monic of degree $2s$ and has $F'(0)=(-1)^s$. Thus it supplies
the actual coordinate unit and retains the same modular root at
$Y=1$ in polynomial work. This multiplication does not preserve
signature; the component and real-root tests must be run on $F'$.
For a top-degree interpolant the degree-slack premise fails, and no
such free normalization is claimed.

Even the cyclic case illustrates the remaining source cost. With
$s=1$ and free unit rank at most one, the theorem is valid, but it
forces the single prescribed square image into $\Omega_T(N)$.
An independently uniform target in $\mathrm{QR}_N$ can meet that
necessary condition with probability at most $M_T/|\mathrm{QR}_N|$.
An adaptive field choice does not remove this particular fixed set
of possible images. The theorem therefore does not turn arbitrary
modular representation or model admission into a polynomial task.

All proofs and bit-cost claims in this note are ordinary mathematics
using the stated primary results. Existing finite pooling and
primitive-fiber companions do not formalize the saturated-line or
Dimitrov arguments. No new complete factoring bound is asserted.
