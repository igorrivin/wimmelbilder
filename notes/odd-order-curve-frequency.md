# Constant odd-order frequency for the prescribed-point curve

The [full two-Sylow source](full-two-sylow-annihilator-capture.md)
has a readout for smooth point orders of either parity and forces an
order-eight subgroup on every accepted curve. That is a different
source from the uniform-coefficient family below. The constant
odd-order frequency proved here remains specific to this family;
useful smooth-order frequency for the new source is still an explicit
arithmetic obligation.

The [odd-annihilator reader](odd-annihilator-square-certificate.md)
uses a public unit square $R=h^2$ and the curve family

$$
 B=R^{-1}-R^2-AR,\qquad
 E_A:\ y^2=x^3+Ax^2+Bx,\qquad P=(R,1).
$$

This note proves that, for uniform public $A\bmod N$, the point
has odd order at both prime factors with probability at least
$1/64$, after trial division through $11$. On this event an odd
annihilator $m<N$ exists. **Its acquisition is not proved.** The
constant frequency concerns a mathematically specified event, not
an executable test for point order or a new factoring bound.

The [finite companion](odd-order-character-count-formalization.md)
checks the literal torsion translation and the exact indicator
count, including common zeros. The elliptic group argument,
character estimates, Hasse bound and probability law below remain
ordinary proofs.

Throughout, $N=pq$ with distinct primes $p,q\ge13$. The saved
root remains uniform on all four roots of the fixed unit square
$R$, conditional on public information. All field calculations
below are analytical; the source does not receive $p$ or $q$.

## 1. A sufficient local event and its full character proof

Fix a prime $\ell\ge13$ and a nonzero square $R\in\mathbb F_\ell$.
Let $\chi$ be the quadratic character, with $\chi(0)=0$, and put

$$
                \Delta=A^2-4B=(A+2R)^2-4R^{-1}.
$$

Consider the sufficient event

$$
                        \chi(B)=\chi(\Delta)=-1.
$$

It implies that $B\Delta\ne0$, so $E_A$ is nonsingular.
Since the quadratic $x^2+Ax+B$ has no field root, the entire
two-torsion subgroup is $E_A[2]=\{O,T\}$, where $T=(0,0)$.

Define a sign function on the whole finite group by

$$
 \delta(O)=1,\qquad \delta(T)=\chi(B)=-1,\qquad
 \delta((x,y))=\chi(x)\quad(x\ne0).
$$

The chord through $T$ and $(x,y)$ gives the explicit translation

$$
                   x((x,y)+T)=\frac{B}{x}.
$$

Thus translation by $T$ changes the sign of $\delta$ at every
point: it interchanges $O,T$, and $\chi(B/x)=-\chi(x)$ elsewhere.
Exactly half the group has $\delta=1$.

For $Q=(u,v)\notin\{O,T\}$, the acquired doubling identity is

$$
                     x([2]Q)=\frac{(u^2-B)^2}{4v^2}.
$$

Here $v\ne0$, and $u^2-B\ne0$ because $B$ is a nonsquare.
Every such double therefore has $\delta=1$; the doubles of
$O,T$ are $O$ and have the same sign. Hence $2E_A$ is contained
in the positive set. Both have cardinality $|E_A|/2$, since
the doubling kernel has size two, so

$$
                       2E_A=\delta^{-1}(1).
$$

In particular $\delta$ is the actual character of the quotient
$E_A/2E_A$, not an assumed descent map. The point $T$ is not
in $2E_A$. The two-primary subgroup consequently has order two:
if it had larger order, either it would have another nonzero
two-torsion point, or an element of order at least four whose
suitable multiple would double to $T$. Both alternatives contradict
the established properties. It follows that $2E_A$ is exactly the
odd-order subgroup.

Finally $\delta(P)=\chi(R)=1$. By this equality, $P$ has odd order.
This implication uses the actual square status of $R$ and proves
every required group-theoretic step under the sufficient event.

## 2. Exact counts, including the repeated-root case

Write $I_\ell(R)$ for the number of $A\in\mathbb F_\ell$
satisfying the sufficient event. The elementary character sums are

$$
                  \sum_A\chi(B)=0,\qquad
                  \sum_A\chi(\Delta)=-1.
$$

The first is the sum of a nonconstant linear character argument.
For the second, the equation $v^2=u^2-c$, where
$c=4R^{-1}\ne0$, has exactly $\ell-1$ solutions: choose the
nonzero factor $u-v$ of $c=(u-v)(u+v)$, then recover $u,v$
using the inverse of two. Counting instead by $u$ proves the second sum.

If $R^3\ne1$, the cubic $B\Delta$ is separable. Indeed
$\Delta$ has nonzero discriminant as a polynomial in $A$.
A common root of $B$ and $\Delta$ would satisfy $A^2=0$,
hence $A=0$ and $R^{-1}-R^2=0$, contrary to $R^3\ne1$.
The elliptic Hasse bound therefore gives

$$
                 \left|\sum_A\chi(B\Delta)\right|
                                                     \le2\sqrt\ell.
$$

This applies to the nonsingular cubic curve $z^2=B(A)\Delta(A)$,
which has one rational point at infinity. The nonzero leading
coefficient is removed by a linear scaling if needed. The primary
bound used here is [Lenstra, *Factoring integers with elliptic
curves*, Section 1.5, p. 654](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1987c/art.pdf).

There is no zero-value correction in this case. At a zero of
$B$, the other argument is $\Delta=A^2\ne0$, a square. At a
zero of $\Delta$, the other argument is $B=A^2/4\ne0$, also
a square. Consequently the weight
$(1-\chi(B))(1-\chi(\Delta))/4$ is zero at every excluded
zero and is the desired indicator everywhere else. Thus

$$
 I_\ell(R)=\frac{\ell+1+\sum_A\chi(B\Delta)}4
             \ge\frac{\ell+1-2\sqrt\ell}4
             \ge\frac\ell8.
$$

The last inequality holds for every $\ell\ge13$: squaring
the positive sides of $4\sqrt\ell\le\ell+2$ reduces it to
$\ell^2-12\ell+4\ge0$.

If $R^3=1$, the cubic is not separable, so that invocation of
Hasse is replaced by an exact calculation:

$$
 B=-RA,\qquad \Delta=A(A+4R),\qquad
 B\Delta=-RA^2(A+4R).
$$

Removing $A=0$ from the linear character sum gives

$$
 \sum_A\chi(B\Delta)
       =-\chi(-R)\chi(4R)=-\chi(-1).
$$

At the sole common zero $A=0$, the indicator weight is $1/4$.
At the other zero $A=-4R$, the value $B=4R^2$ is a nonzero
square, so its weight is zero. Subtracting the one spurious weight
from the character-sum formula yields

$$
                I_\ell(R)=\frac{\ell-\chi(-1)}4
                                      \ge\frac\ell8.
$$

These two cases cover every nonzero square $R$, with no
generic-parameter exception or unpriced rejection.

## 3. The actual composite-modulus source law

For each fixed public $R\in\mathrm{QR}_N$, uniform $A\bmod N$
has independent uniform residues at $p,q$. The conjunction of
the two sufficient local events therefore has raw probability

$$
                    \frac{I_p(R)}p\frac{I_q(R)}q
                                                     \ge\frac1{64}.
$$

This event is contained in the reader's actual nonsingularity
gate $\gcd(B\Delta,N)=1$. Thus its probability is also at least
$1/64$ under the reference source that retries coefficient draws
until that unit gate passes. An implementation may instead return
any proper gcd encountered; such exits are additional successes.
The source performs the same public operations as before. It
does not evaluate the local characters, test either local point
order, or recognize the sufficient event using the unknown primes.

The estimate is uniform in $R$, so any previously acquired public
law of $R$ with complete saved-root fibers may be averaged over.
All coefficient choices and gates depend only on public data.
The four conditional roots of $R$ consequently remain uniform,
including on the analytically specified sufficient event.

## 4. Short existence is separate from paid acquisition

On the counted event, let $o_p,o_q$ be the two odd point orders.
The odd-order subgroup at $\ell$ has size $|E_A(\mathbb F_\ell)|/2$.
Hasse and $\ell\ge13$ give

$$
 o_\ell\le\frac{\ell+1+2\sqrt\ell}{2}<\ell.
$$

Hence an odd common annihilator exists with

$$
                  m=\mathrm{lcm}(o_p,o_q)
                             \le o_po_q<N.
$$

Its binary encoding needs at most $\mathrm{bitlength}(N)$ bits.
This is an existence bound; neither order, their least common
multiple, nor a useful smooth multiple is supplied to the program.
The earlier reader verifies any acquired candidate and produces
a public square root, or returns an intervening factor. Its
conditional private comparison still succeeds with probability
$1/2$.

The remaining arithmetic task is acquisition of a verified odd
annihilator at a controlled complete mean cost. Constant odd-order
frequency does not imply constant smooth-order frequency, an
efficient order algorithm, or efficient search through all odd
scalars below $N$. No complete factoring bound changes here.
