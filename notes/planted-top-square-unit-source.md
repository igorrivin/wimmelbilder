# Distinct top parents and planted S-unit atoms

The square-target construction can retain the private source's actual
top-prime incidence. Pair two **distinct** top parents, rather than two
points at the same top parent, and prescribe the singleton value pair
$F(P_1)=F(P_2)=D^2$, where $D$ is their odd determinant. These targets
are compatible with the acquired two-value coefficient sampler and
are units at both top primes. Every prime of $D$ is then forced into
the field's bad support, so each integral atom is itself an S-unit.

This is a paid top-atom source. The remaining route requires shared
fields and control of the rational corrections; neither is supplied
by producing more independent fresh fields. We make that distinction
explicit after the construction.

## 1. Why the same-top-parent construction is different

Keep the actual source convention $G=QX-rY$. A top point for $p>B$
satisfies

$$
                   G(P)=-p n_P,
 \qquad n_P>0\text{ is }B\text{-smooth},\qquad p\nmid b.
$$

Its projective residue is $s_p=rQ^{-1}\pmod p$.
For the raw source, $F(r,Q)=(1+2w)N$. Thus if a target at this
point is divisible by $p$, it forces $p\mid1+2w$ when $p\nmid NQ$.
This is not the old top event $p\nmid F(P)$, and the root $s_p$
does not satisfy the internal-parent condition $Qs-r\ne0\pmod p$.
The acquired internal ratio therefore cannot simply replace a top
atom in the existing row.

For two points with this same top parent, $p\mid D$. Targets $D^2$
at both points even force the common root to be nonsimple whenever
the denominators are $p$-units, by the Taylor argument below.
That is a real distinction from the internal target
$\ell\delta^2$, whose incoming valuation is one.

The selected alternative uses distinct parents $p_1\ne p_2$.
It needs no square root of a projective ratio modulo an unfactored
determinant and no change to the denominator distribution.

## 2. Acquiring two rational top points

Fix the retained public environment $g=(r,Q)$, top box $V=Y_0^6$,
and two distinct unit primes in the proved broad range

$$
                Y_0^{1/4}<p_i\le2Y_0,\qquad p_i\nmid NQ.
$$

Use the aligned band endpoints when executing this range, as in
[the broad-parent theorem](broad-band-top-parent-pool.md).
The actual guards give $p_i>B$ and $3V/4<Q$.
For each parent require the usual top congruence and predicates

$$
 a_i\equiv rQ^{-1}b_i\pmod{p_i},\qquad
 t_i=rb_i-Qa_i=p_i n_i,\qquad
 n_i\in\mathcal S_B,\quad P^-(b_i)>B,\quad p_i\nmid b_i.
$$

The last test makes these points primitive. Choose the same separated
rectangles as the [internal pair source](square-target-point-pair-source.md):

$$
 5V/8<b_i\le21V/32,\qquad
 MV/16<t_1\le5MV/64,\qquad
 7MV/64<t_2\le MV/8,
$$

and impose $a_1$ even and $a_2$ odd. They give

$$
 0<a_i/b_i\le11/12,\qquad
 a_1/b_1-a_2/b_2>1/24,\qquad
 D=a_1b_2-a_2b_1>0\text{ odd}.
$$

Here the smooth numerator variable for the original top proof is
$n_i=t_i/p_i$. Its required parity is $r-a_i$ modulo two because
$p_i,Q,b_i$ are odd. The factor-two smooth interval comparison
(B.26)--(B.27), used already in Lemma B.5, gives both parity masses
$\asymp\rho_{p_i}MV/p_i$ in these fixed subintervals.
The rough denominator count remains $\asymp V/\log B$ after
removing multiples of $p_i$; the deletion is at most $V/p_i+1$.

The literal individual-top proof on source pages 40--41 applies to
each of these fixed rectangles and parities. Its product sequence
still has multiplicity at most one: the smooth part of $n_i b_i$
is $n_i$. The phase $\chi_Q(p_i)$ still has absolute value one.
The relative failure bound for a fixed parent is consequently

$$
 \frac{C\log M\log B}{\rho_{p_i}}
                   \left(\frac{p_i}{V^2}+\frac1M\right).
$$

Taking both numerator parities before drawing $r$ and summing over
all parents in the broad range adds only a fixed number of copies
of the old error. An upper bound for the additional exceptional
environment mass is

$$
 \frac{C\log M\log B}{\rho_*}
                \left(\frac{Y_0^2}{V^2}+\frac{Y_0}{M}\right),
 \qquad \rho_*\ge e^{-\Lambda_b}.
$$

It is $o(1)$ at the retained parameters. On this enlarged common
good event, every eligible top parent has the required restricted
point count $\asymp\rho_pV^2/(p\log B)$. Thus the source may
handle labels chosen later from the public private-shape coordinates;
it does not need a numerical-root average at this step.

Uniform geometric lattice sampling followed by the exact rational
tests acquires each point with expected
$O((\log B/\rho_p)\mathcal C_{\rm rat})$ work. Both point costs
add. The fixed proposal-count caps and exact-law qualifications of
the internal pair source apply here too, with $p_i$ in the respective
geometric lattice. Predicate calls are completed exactly, not cut
off at value-dependent work deadlines. This is the retained rational
acquisition rate, not a polynomial-cost smoothness oracle.

Unlike the internal construction, no extra determinant-valuation
test is needed. The identity

$$
                       QD=G_1b_2-G_2b_1
$$

shows that neither parent divides $D$: modulo $p_1$ the right side
is $-G_2b_1\ne0$, since $p_1\ne p_2$, $n_2$ is $B$-smooth,
and $p_1\nmid b_1$. The argument for $p_2$ is symmetric.
Precisely, $\gcd(D,p_1p_2)=1$.

## 3. A singleton target family and its full coefficient cost

At this fixed pair choose

$$
                            F(P_1)=F(P_2)=D^2.
$$

The targets are odd multiples of $D$, so the complete evaluation
lattice and multiplier-period proof in the
[two-point sampler](planted-two-smooth-values.md) applies directly.
Its proof only needs an acquired uniform finite compatible target
family; here the family is a singleton. Every accepted coefficient
tuple still has the same proposal mass. The output is exactly
$\nu_g$ conditioned on these two values, before the later guards.

The central target bounds hold in the executed windows. Indeed
$D\le V^2/2$, so $D^2\le V^4/4$. With $d\ge3$,
$|G_i|\ge MV/16$, $b_i>V/2$, $H\ge2^{d+20}$ and $M>4V$,

$$
 \frac{H|G_i|b_i^{d-1}}{2048}
   \ge\frac{HM V^d}{2^{d+14}}
   \ge64MV^d>256V^4.
$$

All offset and padding guards are unchanged and are tested.
The coefficient acceptance is at least
$p_{\rm acc}=67584^{-128}/4$, with polynomial binary work per trial.
Since $p_i\nmid D$, the output has $p_i\nmid F(P_i)$.
In particular it also has $p_i\nmid1+2w$; the old top
$p_i$-unit condition has not been replaced by an internal root event.

Acquire primitivity by the actual coefficient gcd. As in the
[square-cofactor ideal proof](planted-square-cofactor-ideals.md),
its raw failure probability is at most

$$
 \varepsilon_{\rm cont}
   =\mathrm{bitlength}(D^2)(1/3+1/K)^{d-2}.
$$

For legal specialization also test the leading coefficient $A$ and
the derivative at $m_N=rQ^{-1}$ modulo $N$. First take
$\gcd(b_i,N)$ and $\gcd(D,N)$: the eventual checked point-size
guards give $0<b_i<N$ and $0<D<N$, so every nonunit produces a
verified proper factor. On the continuing branch these integers
are units. The first free index changes $A$ by
$2Qb_1b_2$, a unit modulo $N$. The last free index changes
$F_X(m_N,1)$ by $2G_1G_2/Q$, also a unit. With the actual
finite guard $K<N$, each full-$N$ divisibility event has raw
probability at most $1/K$. A proper gcd is a factor exit, not
a rejection requiring a probability estimate.

Impose $\varepsilon_{\rm cont}\le p_{\rm acc}/4$ and
$2/K\le p_{\rm acc}/4$.
The remaining coefficient trial returns an admitted primitive
field or a proper factor with probability at least $p_{\rm acc}/2$.
These finite guards hold eventually; initial failures use the
retained backup. Every coefficient rejection redraws all its
indices while keeping the acquired point pair fixed. The returned
field law is the original conditional law with the actual content
and modular-unit guards included. All failed work is charged.
No probability theorem for the old unconditioned field pool is
transferred to this new law.

## 4. Actual S-unit atoms and their specialization

Let $f(X)=F(X,1)$ now be primitive and irreducible, and put

$$
 \beta=A\alpha,\qquad
 g(T)=A^{d-1}f(T/A),\qquad
 \mathcal O=\mathbb Z[\beta],\qquad
 \zeta_i=Aa_i-b_i\beta.
$$

Every prime $q\mid D$ divides $A\mathrm{disc}(f)$.
If $q\mid b_1$, the determinant and primitivity imply
$q\mid b_2$ and $q\nmid a_i$, so $F(P_i)\equiv Aa_i^d=0$
forces $q\mid A$. Otherwise both denominators are units.
For $e=v_q(D)$ their affine coordinates differ with valuation $e$,
whereas both values are divisible by $q^{2e}$. Taylor expansion
then forces a common root of $f,f'$ modulo $q$.
When $q\nmid A$, the resultant identity gives
$q\mid\mathrm{disc}(f)$. This is the same actual argument as in
the [determinant S-unit source](planted-determinant-s-unit-source.md),
now with no incoming prime excluded.

Set $T=|A\mathrm{disc}(f)|$. The literal norm is

$$
              \mathrm{Norm}(\zeta_i)=A^{d-1}D^2.
$$

All its prime support lies in $T$. Consequently saturation of
$(\zeta_i)$ by $T$ is the whole order. With
$M_i=\mathrm{bitlength}(|A|^{d-1}D^2)$, integer-kernel/HNF
arithmetic acquires $V_i\in\mathcal O$ such that

$$
                      \zeta_i V_i=T^{M_i}.
$$

This is a polynomial-bit certificate that
$\zeta_i\in\mathcal O[1/T]^\times$. No factorization of $D$,
$A$, $T$, or a norm has been used. The class-group two-torsion
term is absent from this literal S-unit interface.

Do not invert $T$ modulo $N$ merely from this identity. Use the
acquired source map $\beta\mapsto A m_N$, with $A$ and
$g'(\beta)$ having unit images. Moreover
$\psi(\zeta_i)=A G_i/Q$ is a unit. Its allowed localization
therefore contains the original atoms and their inverses, regardless
of whether $T$ is a unit modulo $N$.

Most importantly, each atom has the actual top identity

$$
                        p_i=-\frac{Q}{A n_i}\psi(\zeta_i)
                                                   \pmod N.
$$

The denominator is legal: $n_i$ is known $B$-smooth and the input
has no prime factor at most $B$, while $A$ is a verified unit.
The sign and all original top incidences are retained. Substituting
these identities for the prime factors of a public private-shape
coordinate gives the same saved-square row identity, with the extra
known $A$ scalars explicitly included. Everything uses only the
released square and fresh public coins, so the private roots keep
their full conditional fibers.

The counted near-$k$ shapes already have an even number of distinct
prime factors in each coordinate. One may pair them within a
coordinate, restricting acceptance to those shapes if necessary;
the proved counted-shape lower bound is unchanged. The operation
then supplies genuine top atoms. It does not need to manufacture a
new private root for the internal ratio of two atoms.

## 5. The remaining rational and shared-field budgets

Suppose an actual acquired collection reuses $J$ fields, with atoms
of this kind and complete row-incidence records. Let $T_j$ denote
the respective bad integers. The field-atom subgroup in field $j$
has free rank at most

$$
                    d_j-1+d_j\,\mathrm{bitlength}(T_j).
$$

The paired incidence removes one unnecessary rational cost. If a
pair has occurrence signs $c_1,c_2\in\{1,-1\}$, its leading/setup
prefactor is

$$
 (-Q/A_j)^{c_1+c_2}
       =\bigl((-Q/A_j)^{(c_1+c_2)/2}\bigr)^2.
$$

The square root on the right is public and acquired, without
factoring $A_j$. Multiply these roots over the actual pairs in a
row to obtain $t_i$. Replacing its released square and saved root
by $R_i/t_i^2$ and $h_i/t_i$ preserves the full private-root fiber.
The corrected rational row factor contains only its sign and the
known $B$-smooth $n_i$ factors. These corrections are formed in
polynomial work in the written incidence list, with all inverses
already verified units modulo $N$.

The remaining rational free rank is thus at most $\pi(B)$.
For this corrected paired construction an available total
free-rank bound is

$$
 \pi(B)+
       \sum_{j=1}^J\bigl(d_j-1+d_j\,\mathrm{bitlength}(T_j)\bigr).
$$

The [exact relation reader](s-unit-relation-readout.md) applies to
this supplied atom/row system, with its full input cost and torsion
allowance. The new construction removes the field's small-ideal
base term, but it does not remove the rational $\pi(B)$ term.
Writing only the primes actually encountered avoids an unnecessary
base enumeration; it does not prove that their actual row rank is
small. Moving $n_i$ into the field atom would merely put those
rational primes into that field's support.

There is also no guaranteed benefit from a fresh field for every
pair. Before normalization, a same-sign pair used by only one row
has field component $\zeta_1\zeta_2$ or its inverse. Its norm is
$(A^{d-1}D^2)^2$ or its inverse, and is not one since $D>1$.
In this unnormalized exact-relation system, taking that field's norm
forces every relation coefficient at that row to vanish.

This obstruction has an acquired remedy and is not a restriction on
all source representations. The retained degree $d$ is odd, so each
atom norm $A^{d-1}D^2$ is an explicit rational square. For a written
field component $\gamma$ made from these atoms, acquire a rational
$c\ne0$ with $\mathrm{Norm}(\gamma)=c^2$. Then

$$
             \widetilde\gamma=\gamma^d/c^2,
             \qquad \mathrm{Norm}(\widetilde\gamma)=1.
$$

The rational primes of $c$ already lie in that field's bad support.
Thus normalization preserves the S-unit rank bound. Its modular
denominator is legal because $A$ and $D$ have verified unit images.
For a complete row in fields of the retained common degree $d$,
let $c$ be the product of these known norm square roots. Replace
its released square and saved root by $R_i^d/c^2$ and $h_i^d/c$.
The new rational correction is the old correction raised to $d$,
and every field component is now normalized. Raising to odd $d$
and dividing by a public unit preserves the full conditional sign
fiber. The power $d$, the rational norms and these transformations
have polynomial bit cost in the acquired field and row inputs.
This removes the preceding norm obstruction, but norm-one atoms in
separate fields need not be torsion or satisfy any useful relation.

Even the most direct rational reuse is unavailable in the retained
box. If two distinct parents had $n_1=n_2=n$, their congruences
modulo $Q$ would imply
$p_2b_1\equiv p_1b_2\pmod Q$. The eventual checked size
$2Y_0V<Q$ makes both positive products smaller than $Q$, hence
$p_2b_1=p_1b_2$ as integers. This forces $p_1\mid b_1$,
contrary to the primitive top test. This only rules out identical
cofactor reuse there; it says nothing against another acquired
construction controlling their square classes or rational relations.

The intended continuation is consequently precise: reuse controlled
fields across enough genuinely seed-bearing top atoms, and acquire
the required rational correction relations or their public roots.
The distinct-parent operation closes the top-incidence mismatch and
supplies literal S-units at the retained rational cost. It does not
by itself give either remaining rank gain, a transferred common-pool
theorem, or a smaller complete expected factoring bound.
