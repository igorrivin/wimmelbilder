# A finite support container for the actual large-translation catalogue

The public translation $t=S$ for odd $S$, or $S-1$ otherwise, escapes
the small-common-multiple repetition argument. Its particular arithmetic
nevertheless gives a stronger description of all source-supported
functions in this catalogue. They have a publicly acquired polynomial
support container. For the local atom-constant menu, direct arithmetic
on that container reproduces every diagonal relation the catalogue can
add. This is a result about the specified first catalogue, not arbitrary
translations, orbit endpoints or transported rows.

Put $K=2^{\mathrm{bitlength}(N)}>N$, $S=\lfloor\sqrt N\rfloor$,
and assume $S\ge512$. Let $a$ be the first odd argument of the first
upper child and let $c$ range over its entire one-wrap pool. Let $W_0$
be the span of its two guarded carry families, the base-three seeds and
coset guards. The actual proposed space is $W=W_0+T_tW_0$.

## 1. Pullback leaves only slopes of order S

Write $R_t(y)=ty\bmod K$ on canonical odd arguments. Since
$t\le S$ and $cS<2K$, the odd integer

$$
                         \delta_c=2K-ct
$$

is positive. The exact carry composition and reflection identities give

$$
 \epsilon_c(R_t y)=\epsilon_{ct}(y)+\epsilon_t(y)
                   =1+\epsilon_{\delta_c}(y)+\epsilon_t(y)
                   \quad\text{in }\mathbb F_2.
$$

The first identity follows by subtracting the odd multiple
$c\lfloor ty/K\rfloor$ before taking quotient parity. The second
uses $\lfloor(2K-\delta)y/K\rfloor=2y-1-\lfloor\delta y/K\rfloor$;
the product of two odd arguments is not divisible by $K$.
The base seed similarly becomes $\epsilon_{3t}+\epsilon_t$.
Pulling back $T_tf$ gives $f$ itself, while modulo-eight guards remain
modulo-eight guards. Therefore the pulled-back space is contained in
the span of guarded constants and carries with slopes

$$
                       \{c,\delta_c:c\in\mathcal C\}\cup\{t,3,3t\}.
$$

There are at most $m=2q+3\le29$ distinct slopes. If both base-three
and base-five seed families are included, add $5,5t$ and use $m\le31$.
All these slopes are positive odd integers below $28S$. Indeed
$2a-t\le7$, $ca\ge K$, and $K/a<4S$ give

$$
 0<\delta_c\le\frac{K(2a-t)}a<28S.
$$

Also $cS<2K<4(S+1)^2$ gives $c<5S$ for the stated range. In
particular every slope is less than $K/16$ when $S\ge512$.

## 2. The source support has no adjacent points in a residue class

Let $A=[2,S]$ on the odd domain and $A'=R_t^{-1}(A)$. No two points
$y,y+8$ of one modulo-eight class both lie in $A'$. Their images
differ by $8t$ or $8t-K$, whereas two points in $A$ differ in
absolute value by at most $S-2$. The bounds
$8t>S-2$ and $K-8t>S-2$ exclude both possibilities.

On one fixed odd residue class, each pulled-back feature is constant
between consecutive breakpoints of the form $jK/c$, $0<j<c$,
from the supplied slope list. A nonzero function supported on $A'$
can therefore be nonzero only on arrangement cells containing a single
point of that residue class: a cell containing two points contains
adjacent ones, at least one outside $A'$.

Every such interior singleton cell has two distinct rational endpoints
less than sixteen apart. They come from different slopes, since
successive breakpoints of one slope are more than sixteen apart.
The first and last point of each residue class may conservatively be
included separately, giving eight additional candidates. With the
present slope bound, even those edge cells contain multiple points;
retaining the eight extra points avoids a special deletion rule.

## 3. Close rational breakpoints have a short public enumeration

For two distinct slopes $c,d$, let

$$
 B_{c,d}=\left\lfloor\frac{16cd-1}{K}\right\rfloor.
$$

Distinct interior breakpoints $jK/c,kK/d$ less than sixteen apart
satisfy

$$
          0<|jd-kc|\le B_{c,d},\qquad 1\le j<c,\quad1\le k<d.
$$

Let $g=\gcd(c,d)$. Only nonzero multiples $e$ of $g$ with
$|e|\le B_{c,d}$ need be considered. Extended Euclid provides one
solution of $jd-kc=e$, and all others have form

$$
                   (j,k)=(j_0,k_0)+u(c/g,d/g).
$$

Intersect the two explicit integer intervals for $u$. Each nonzero
$e$ has at most $g$ solutions in the interior ranges, so the total
number of pairs is at most

$$
                     2g\left\lfloor B_{c,d}/g\right\rfloor
                         \le2B_{c,d}.
$$

For each pair retain the canonical odd integers between its rational
endpoints, with inclusive endpoint rounding. There are at most eight,
since nine odd integers would span at least sixteen.
This gives a support container $U$ in the $y$ coordinate with

$$
                         |U|\le8+16\sum_{c<d}B_{c,d}.
$$

All intervals and congruences are acquired by division and extended gcd;
there is no enumeration up to a slope or up to $K$. Since the slopes
are below $28S$ and $S^2<K$, each $B_{c,d}<12544$.
The acquisition is polynomial in the bit width, the number of supplied
slopes and their numerical determinant bounds. Its constants can be
large. This is an ordinary algorithmic bound, not a measured runtime.

Finally set $U_A=R_t(U)\cap A$, using the canonical modular product.
Then every $f\in W$ supported in $A$ satisfies

$$
                         \mathrm{supp}(f)\subseteq U_A.
$$

The container is acquired without finding such an $f$, evaluating field
fingerprints, acquiring its kernel, or assuming a successful catalogue.
This containment does not say that its individual point indicators
belong to $W$.

## 4. Consequence for the local diagonal query

Use the actual source partition $A_i$ and target atom partition from
the diagonal-prefix quotient. Assume the known zero and valued rows
are constant on these same atom rectangles and supported on $A\times B$.
An intersection witness has

$$
              T=d(\lambda)-z-p\in W_A\otimes W_B.
$$

It is atom-constant, and its first-coordinate support lies in $U_A$.
If a source atom $A_i$ contains an odd point $x_i\notin U_A$, then
$T(x_i,y)=0$ for every $y$. Constancy on the source atom forces
$T|_{A_i\times B}=0$. Hence only source atoms entirely contained
in $U_A$ can contribute. They contain at most $|U_A|$ points in total.

One can publicly acquire and value every rectangle on these covered
source atoms by evaluating $Nx^{-1}\bmod K$ for their individual odd
points and testing membership in the target atoms, charging the supplied
target-atom count as well. This polynomial
readout contains all the local relations added by the proposed readable
square, even without computing its exact supported subspaces.

For the stated semantic promise menu, valued rows are diagonal modulo
the certified atom-zero rows. The surviving diagonal obligations on
covered atoms can instead be valued directly by checking $x\mid N$
at those finitely many source points. Thus direct candidate-divisor
checks reproduce the local diagonal information this catalogue can add.
This does **not** make arbitrary localized Gram entries zero when no
candidate divides $N$: the broad box can also contain products $N+jK$.
General covered rectangles require the modular inverse readout above.

Global or transported valued rows can fail the common-support or
atom-constant hypotheses; their full intersection remains separate.
No assertion here concerns all semiprime algorithms or arbitrary
randomized catalogue families. For this specified tier, averaging cannot
create information beyond the acquired finite candidate container.
The next acquisition law must either give effective candidate coverage,
use additional structure outside this low-slope family, or exploit the
retained global tensor relations.

The derivation has independent reviews of its arithmetic and
linear-algebra steps. `LowSlopePullback` checks actual quotient
composition, reflection and modular-step spacing; `FiniteSupportAtomReduction`
checks the supported atom-constant remainder and finite fiber cardinality
bounds. Their scope notes separate those statements from the ordinary
breakpoint container, group realization and arithmetic readout. No
numerical experiment has been run for this container compiler.
