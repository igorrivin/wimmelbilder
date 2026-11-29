# Full integral exponent kernels at a verified prime-power period

The [pair-compatible exponent sampler](adaptive-exponent-compatibility.md)
does not decide simultaneous integral interpolation. This note acquires
that missing condition for a supplied or acquired prime-power period whose
**full coordinate periods are verified**. It constructs the entire integer
exponent lattice, its exact finite quotient, and a uniform sampler. It
does not factor the conductor, assume a discrete-log algorithm, or use a
membership oracle as if that oracle supplied a subgroup basis.

The period test itself can fail. No favorable period, modular-value
condition, degree condition, signature, or source admission probability
is asserted. The construction below is an ordinary algorithmic proof.
The [checked principal-unit companion](principal-unit-filtration-formalization.md)
derives the actual power carries, finite-product digits, layer removal,
and geometric inverses used below. It does not formalize the conductor,
complete group presentation, exponent kernel, sampling law, or cost.

## 1. The actual order, exponent map, and period test

Let $s\ge1$, let $C_1,\ldots,C_s$ be distinct positive integers of at most
$L$ bits, and put

$$
 k_i(Y)=Y^2+C_iY-1,
 \qquad H(Y)=\prod_i k_i(Y),
 \qquad R=\mathbb Z[Y]/H,
 \qquad S=\prod_i O_i,
 \quad O_i=\mathbb Z[y_i]/k_i(y_i).
$$

The remainder map embeds $R$ as a full-rank subring of $S$. Use the
$2s$ standard coordinates $1,y_i$ of $S$ and the coefficient basis
$1,Y,\ldots,Y^{2s-1}$ of $R$. The literal remainder matrix $T$ is
acquired by polynomial reduction. Its determinant gives

$$
 \Delta=[S:R]=|\det T|
          =\prod_{i<j}(C_i-C_j)^2,
 \qquad \Delta S\subset R.
$$

For the determinant identity, successively combine two monic coprime
polynomials: the index of their remainder map is the absolute resultant.
Multiplicativity gives the displayed product. Here
$|\mathrm{Res}(k_i,k_j)|=(C_i-C_j)^2$, since
$k_j-k_i=(C_j-C_i)Y$ and the norm of $Y$ in a quadratic component is
$-1$. The containment also follows directly from the integer adjugate
of $T$. Both $T$ and $\Delta$ have polynomial bit length; in particular
$\log(2\Delta)=O(s^2(L+1))$. No prime factors of $\Delta$ are required.

Let $g_i\in S^\times$ have coordinate $y_i^2$ in component $i$ and
$1$ in every other component. Define

$$
 u(e)=\prod_i g_i^{e_i}=(y_i^{2e_i})_i,
 \qquad
 \Lambda=\{e\in\mathbb Z^s:u(e)\in R\}.
$$

The formula $y_i^{-1}=y_i+C_i$ makes all signed powers executable.
Every $u(e)$ has rational norm $1$. If it belongs to $R$, its integer
multiplication matrix on $R$ has determinant $1$, so its inverse also
belongs to $R$. Consequently $\Lambda$ is an actual subgroup of
$\mathbb Z^s$.

Supply a prime $p$ and an integer $a\ge1$, and set $M=p^a$. Perform the
following $s$ exact tests:

$$
                         g_i^M\in R\qquad(1\le i\le s).
$$

These are full interpolation tests, not just pair tests. Acquire each
power in $S/\Delta S$ by binary powering and test membership in the
image of $T$ modulo $\Delta$, using integer normal forms. The containment
$\Delta S\subset R$ makes this equivalent to the exact displayed test.
Thus testing a large binary period does not require expanding $y_i^{2M}$
over the integers. When $\Delta=1$, all these tests are automatic.

The rest of the theorem is conditional on all tests passing. They imply
$M\mathbb Z^s\subset\Lambda$ and, for every integer $e$,

$$
                              u(e)^M\in R^\times.
$$

Primality of the supplied small $p$ can itself be checked in polynomial
work in its numerical value. All acquisition bounds below are polynomial
in $s,p,a,L$. They are therefore also polynomial in $s,M,L$.

### A scalar full-period test for the quadratic-only source

In this particular product of quadratics, even the full coordinate test
has an exact scalar form. Put

$$
       D_i=\prod_{j\ne i}(C_j-C_i),
       \qquad H_i=\prod_{j\ne i}k_j,
       \qquad H_i(y_i)=D_i y_i^{s-1}.
$$

An integer polynomial whose remainders vanish in every component other
than $i$ is divisible by the monic polynomial $H_i$ in $\mathbb Z[Y]$.
Indeed it is divisible by every $k_j$ over $\mathbb Q[Y]$, hence by
their product, and monic division preserves integrality. Conversely,
every $H_i Q$ vanishes in those components. Since $y_i$ is an integral
unit, the possible supported $i$th coordinates are exactly $D_i O_i$.
Consequently

$$
                   g_i^M\in R
       \quad\Longleftrightarrow\quad
                   y_i^{2M}-1\in D_i O_i.
$$

Using the actual Lucas identities in the
[pair-test note](adaptive-exponent-compatibility.md#1-the-pair-test-is-scalar-lucas-divisibility),
this becomes

$$
 g_i^M\in R
 \quad\Longleftrightarrow\quad
 \begin{cases}
    D_i\mid L_M(C_i),&M\text{ odd},\\
    D_i\mid\gcd(C_i,2)F_M(C_i),&M\text{ even}.
 \end{cases}
$$

The recurrences can be evaluated by binary matrix powering modulo
$|D_i|$, or the rank-two quotient power can be tested directly.
The criterion is still polynomial in the binary period length, not
its numerical value. Empty products give $D_1=1$ when $s=1$.
It also constructs a literal supported interpolant when the expanded
coordinate is requested: divide by $D_i y_i^{s-1}$ in $O_i$, retain
its integral linear representative $Q$, and use $H_iQ$ for
$g_i^M-1$, or $1+H_iQ$ for $g_i^M$.
This latter output retains the separate expanded-height charge.
The criterion decides a proposed full period; it does not assert that
a useful one is available for arbitrary prescribed lifts.

### Acquiring the least prime-power period, or certifying its absence

For a fixed prime $p$, the period need not be supplied by another
algorithm. Let $n_S=\mathrm{rank}_{\mathbb Z} S$ and consider the actual
finite abelian group

$$
       Q_\Delta=(S/\Delta S)^\times/(R/\Delta S)^\times.
$$

The denominator is a subgroup of the numerator: any ambient unit in
the finite subring has its inverse in that subring, by injectivity of
multiplication and finiteness. Membership of $g_i^m$ in that subgroup
is exactly $g_i^m\in R$. For $\Delta>1$,

$$
              |Q_\Delta|\le |S/\Delta S|=\Delta^{n_S}.
$$

Put $A=n_S\,\mathrm{bitlength}(\Delta)$. If the class of $g_i$ has
prime-power order $p^{a_i}$, then $a_i\le A$. Conversely, a class
killed by $p^A$ has $p$-power order. Therefore the finitely many tests

$$
                              g_i^{p^A}\in R
$$

decide whether any full $p$-power coordinate period exists. A failed
test certifies that none exists for this prime. If all pass, repeatedly
remove a factor $p$ from each coordinate's exponent whenever the
smaller power still belongs to $R$. This acquires its exact order
$p^{a_i}$ in $Q_\Delta$, and $a=\max_i a_i$ is the least joint
period exponent. The group is used only for this proof; it is neither
enumerated nor supplied by an oracle. The tests use the earlier
modular-power and lattice-membership procedure.

If $\Delta=1$, all coordinates already belong to $R$ and the least
exponent is $a=0$. That value can also occur when $\Delta>1$.
It means $\Lambda=\mathbb Z^s$. If the main sampler's convention
$M\ge2$ is retained, use $a=1$ instead; it is then a verified period.
The same argument applies to the helper extension in Section 8 with
its enlarged $\widetilde\Delta$ and $n_S=2s+m$.

Since $A$ itself and $\log(p^A)$ are polynomially bounded, this is a complete
compact acquisition-or-rejection algorithm in $\mathrm{poly}(s,p,L)$,
or $\mathrm{poly}(s+m,p,L)$ for the helper extension. The acquired
numerical period $p^a$ can nevertheless be exponentially large in
these input sizes. This does not make expanded interpolation affordable
or establish a favorable signature or admission rate.

## 2. Pair compatibility removes every prime other than $p$

Let $\Lambda_{\mathrm{pair}}$ be the exact pair-compatible exponent
lattice. For the pair $(i,j)$ it requires

$$
       y^{2(e_i-e_j)}=1
       \quad\text{in}\quad
       (\mathbb Z/(C_j-C_i))[y]/(y^2+C_i y-1).
$$

The full coordinate-period test implies that the order in every pair
quotient divides $M$. Its exact order $d_{ij}=p^{a_{ij}}$ is acquired by
starting at $p^a$ and repeatedly dividing by $p$ whenever the smaller
power is one. Binary powering suffices, or one can use the scalar Lucas
identities in the earlier note. Thus

$$
       \Lambda_{\mathrm{pair}}
        =\{e:e_i-e_j\in d_{ij}\mathbb Z\text{ for all }i,j\}
$$

is acquired without factoring any $C_j-C_i$. Modulus $1$ imposes no
condition. In this verified-period setting there is no failed-power
replacement by equality: each acquired order is the true order.

Here is the additional fact that makes a single-prime computation
sufficient. For every $e\in\Lambda_{\mathrm{pair}}$ and every prime
$\ell\ne p$,

$$
                              u(e)\in R_{(\ell)},
$$

where the subscript means denominators prime to $\ell$.

To prove it, group the $C_i$ by their residues modulo $\ell$. Pair
compatibility makes the corresponding component values agree within
each group. Distinct groups have comaximal quadratic polynomials over
$\mathbb F_\ell$: their difference is a nonzero scalar times $Y$,
and $Y$ is a unit modulo either quadratic. Polynomial CRT therefore
supplies an $r\in R$ whose image modulo $\ell S$ equals that of $u(e)$.
Every component of that image is a unit. The determinant of multiplication
by $r$ is consequently prime to $\ell$, so its adjugate supplies
$r^{-1}\in R_{(\ell)}$.

If $h=v_\ell(\Delta)=0$, then $R_{(\ell)}=S_{(\ell)}$ already.
Otherwise set $v=u(e)/r\in1+\ell S_{(\ell)}$. The binomial theorem,
iterated $h-1$ times, gives

$$
      v^{\ell^{h-1}}\in1+\ell^hS_{(\ell)}\subset R_{(\ell)}.
$$

This induction is valid also at $\ell=2$: raising $1+\ell^kz$ to
the $\ell$th power increases the guaranteed divisibility from
$\ell^k$ to $\ell^{k+1}$ for every $k\ge1$. It follows that
$u(e)^{\ell^{h-1}}\in R_{(\ell)}$. This element has norm $1$ and is
therefore a unit of that order. The verified period also gives
$u(e)^{p^a}\in R^\times$. Since $\ell^{h-1}$ and $p^a$ are coprime,
an integer Bezout combination of the two powers proves
$u(e)\in R_{(\ell)}$.

This argument quantifies over primes only in its proof. The algorithm
does not find those primes or their valuations. It establishes the exact
identity

$$
        \Lambda=\Lambda_{\mathrm{pair}}\cap\Lambda_p,
        \qquad
        \Lambda_p=\{e:u(e)\in R_{(p)}\}.
$$

Indeed, a rational vector belonging to every localization of an integer
lattice belongs to the lattice itself; this is also immediate in Smith
coordinates for $T$.

## 3. The remaining finite ring is explicitly acquired

Compute $b=v_p(\Delta)$ by repeated division by the known prime $p$.
If $b=0$, then $\Lambda_p=\mathbb Z^s$, and Section 6 applies directly
to the acquired pair lattice.

Assume $b>0$. The actual integral lattice needed for the local computation is

$$
       R^{(p)}=S\cap R_{(p)}=R+p^b S.
$$

For example, if a Smith form of $T$ has diagonal entries $d_j$, the
right-hand lattice has diagonal entries
$\gcd(d_j,p^b)=p^{v_p(d_j)}$, since every $v_p(d_j)\le b$.
This proves the equality and acquires the lattice using integer
normal forms and repeated division by $p$. It is a subring containing
$p^bS$.

Work with the finite rings

$$
          \overline S=S/p^bS,
          \overline R=R^{(p)}/p^bS\subset\overline S.
$$

An element of $\overline R$ that is a unit of $\overline S$ is a
unit of $\overline R$: multiplication is injective on the finite set
$\overline R$, hence surjective. Therefore

$$
        \Lambda_p=\ker\bigl(\mathbb Z^s\longrightarrow
                \overline S^\times/\overline R^\times\bigr).
$$

The quotient in this formula will now be acquired by a concrete finite
abelian presentation. It is not supplied as an oracle.

## 4. A complete presentation of the ambient unit group

Put $n=2s$ and let $e_1,\ldots,e_n$ be the standard additive basis of
$S$. Enumerate the units of each ring $O_i/pO_i$, which has exactly
$p^2$ elements. The norm, or its $2$ by $2$ multiplication determinant,
tests invertibility; all products and inverses can be tabulated. This
works equally for split, irreducible, and nonreduced quadratic rings.
It does not enumerate the product of all component unit groups.

For every nonidentity residue unit $r$ in a component choose its
coordinate lift $t_{i,r}\in\overline S^\times$, equal to $1$ in
the other components. Include these as generators. Include also

$$
                  g_{k,l}=1+p^k e_l
       \qquad(1\le k<b,\ 1\le l\le n).
$$

There is an executable unique normal form in these generators.
First read the residue unit in each component and divide by its chosen
lift. The remainder is in $1+p\overline S$. At level $k$, write the
current remainder as $1+p^kx$ modulo $p^{k+1}S$, read the $n$ digits
of $x$ in the standard basis modulo $p$, and divide by the corresponding
product of $g_{k,l}$ to those digits. The remainder then belongs to
$1+p^{k+1}\overline S$. Continue through $k=b-1$.

Every step uses explicit modular coordinates and inverses. Uniqueness
follows first modulo $p$, then successively in the additive layers
$p^kS/p^{k+1}S$. Thus a normal form consists of one residue-unit
choice per component and one digit in $\{0,\ldots,p-1\}$ for each
$(k,l)$. This proof derives the normal form rather than assuming a
unit-group decomposition.

Construct the following integer relation columns in the free abelian
group on the displayed generators:

* For every product $r r'=r''$ in one residue-unit table, peel the
  actual principal unit $t_{i,r}t_{i,r'}t_{i,r''}^{-1}$ and record the
  resulting relation. The identity lift is $1$ and needs no generator.
* For each $g_{k,l}$, peel its actual $p$th power. It belongs to
  $1+p^{k+1}\overline S$, so the relation has coefficient $p$ on
  $g_{k,l}$ and involves only later principal layers.

These are all needed relations. The table relations reduce every
residue word to one residue lift per component, with a principal
correction. They also handle negative powers by the table inverse.
The triangular $p$-power relations then reduce successive principal
exponents to $0,\ldots,p-1$. Two resulting words cannot represent
the same actual unit unless their normal forms agree, by the previous
uniqueness argument. Hence the resulting integer presentation maps
isomorphically onto $\overline S^\times$.

There are $O(sp^2+sb)$ generators and $O(sp^4+sb)$ relation columns.
The recorded principal digits have at most $\log p$ bits. In particular,
the construction is polynomial in $s,p,b,L$ and $\log p^b$; it does
not enumerate $p^{2sb}$ elements. For $b=1$ the principal layers are
empty, and the residue tables alone give the presentation.

## 5. Generators of the integral subring's unit image

The image of $R^{(p)}$ in $S/pS$ is the image of $R$, because $b\ge1$.
As in Section 2, it is a product of quadratic residue algebras, one for
each distinct value of $C_i\bmod p$, embedded diagonally on that
cluster. Enumerate the units in each such algebra and lift one
component at a time by polynomial CRT over $\mathbb F_p$. Lifting
the polynomial coefficients to integers gives an element of $R$.
Its component residues are units, so its image is in
$\overline R^\times$. These lifts generate every possible residue
of that unit group.

For the principal layers, acquire the lattices

$$
                   I_k=R^{(p)}\cap p^kS
                         \qquad(1\le k\le b)
$$

by integer-kernel and Hermite-normal-form arithmetic. Divide coordinates
by $p^k$ and reduce modulo $p$ to acquire a basis of the vector space
$I_k/I_{k+1}$, of dimension at most $n$. Retain actual lifts
$z_{k,j}\in I_k$ of that basis and the units $1+z_{k,j}$ in
$\overline R$.

These residue lifts and principal units generate exactly
$\overline R^\times$. To see completeness, remove a unit's acquired
residue lift. A remainder in $1+p^k\overline S$ that still belongs
to $\overline R^\times$ differs from $1$ by a vector of $I_k$
modulo $p^bS$. Its class in $I_k/I_{k+1}$ is a linear combination
of the retained basis, and division by the corresponding $1+z_{k,j}$
removes that class. Induction reaches $1$. Inverses stay in the finite
subring by Section 3, so every step is legitimate.

Encode these actual subgroup generators in the ambient presentation by
the normal-form algorithm. If $B_0$ is its relation matrix and $B_1$
contains these subgroup-generator columns, then

$$
                  \overline S^\times/\overline R^\times
                   \simeq \mathbb Z^t/\mathrm{im}[B_0\ B_1]
$$

is a fully acquired abelian presentation. All lattice bases, residues,
and normal forms have polynomial bit size. Only linear algebra modulo
the known prime and integer normal forms are used.

## 6. The full lattice, exact count, and uniform sampling

Encode $g_1,\ldots,g_s$ in the ambient presentation, giving the column
matrix $X$. Put $B=[B_0\ B_1]$. The exact local exponent lattice is
the projection onto the first $s$ coordinates of

$$
                  \ker_{\mathbb Z}[X\ {-B}].
$$

Indeed, the omitted integer coordinates are precisely witnesses to
$Xe\in\mathrm{im} B$. Integer kernel computation followed by
projection acquires the full preimage, including its integral index;
there is no saturation or finite-index assumption. Intersect this
lattice with the explicit pair congruences from Section 2. The result
is exactly $\Lambda$, by the prime-to-$p$ argument.

This uses the same polynomial integer-kernel/projection operation as
the [shared-atom relation construction](s-unit-relation-readout.md),
with the standard integer-lattice algorithms in
[Lenstra, Section 14](https://library.slmath.org/books/Book44/files/06hwl.pdf).
For Hermite and Smith forms with their multiplier matrices, the
[Kannan–Bachem algorithms](https://epubs.siam.org/doi/10.1137/0208040)
bound both the operation count and intermediate binary sizes
polynomially in the input. These forms also perform the finite quotient
and congruence computations here. Their inputs have the polynomial bit
bounds just established.

Let $L_\Lambda$ be a full-rank integer basis matrix of $\Lambda$.
Since $M\mathbb Z^s\subset\Lambda$, the matrix

$$
                     K=L_\Lambda^{-1} M I_s
$$

is integral. Compute a Smith form
$U K V=\mathrm{diag}(t_1,\ldots,t_s)$ with unimodular $U,V$
and positive $t_i$. Then

$$
 \Lambda/M\mathbb Z^s\simeq\mathbb Z^s/K\mathbb Z^s,
 \qquad
 Z=|\Lambda/M\mathbb Z^s|
     =\prod_i t_i
     =\frac{M^s}{[\mathbb Z^s:\Lambda]}.
$$

For independent uniform $r_i\in\{0,\ldots,t_i-1\}$, output the
coordinatewise residue modulo $M$ of

$$
                         L_\Lambda U^{-1}r.
$$

This is an explicit bijection from the digit box to the integral tuples
in $\{0,\ldots,M-1\}^s$. It proves both the exact count and the
uniform law. The count needs at most $s\log M+1$ bits, even when its
value is exponentially large. Random-bit rejection for each uniform
digit has constant expected repetitions. The sampler's expected bit
work, and its deterministic preprocessing work, are polynomial in
$s,p,a,L$. No enumeration of $M^s$ tuples occurs.

The diagonal subgroup of common exponents belongs to $\Lambda$:
the tuple $(y_i^{2t})_i$ is the remainder of the integral unit $Y^{2t}$
modulo $H$, for every signed integer $t$. Thus $M\mid Z$. If $Z=M$,
the exact count certifies that all integral tuples in this box are
common. If $Z>M$, the noncommon fraction is

$$
                              1-M/Z\ge\tfrac12.
$$

Rejecting common tuples then gives the exact uniform law on the
noncommon integral tuples in at most two expected draws. A noncommon
witness is also acquired deterministically: some column of
$L_\Lambda$ is noncommon after reduction modulo $M$, since otherwise
the image of all its integer combinations would be diagonal.

## 7. What is compact, what is expanded, and what remains

All period tests use powers modulo $\Delta$, all local operations use
moduli of at most $O(s^2(L+1)\log p)$ bits, and every exponent used in
these tests is supplied in binary. The prime-to-$p$ proof introduces no
algorithmic factoring step. Thus the lattice and compact exponent
sampler genuinely have the stronger bound
$\mathrm{poly}(s,p,a,L)$.

An actual integer polynomial with remainders $-Y^{2e_i}$ is a different
output. For the representatives $0\le e_i<M$, the expanded remainder
coordinates have $O(1+M(L+1))$ bits. The acquired integrality lattice
guarantees that their unique degree-below-$2s$ interpolant has integer
coefficients, and solving with the already acquired remainder matrix
computes it in $\mathrm{poly}(s,M,L)$ work. This charge cannot be
replaced by a polynomial in $\log M$ merely because the exponent
sample has a short encoding. Negative anchor remainders have the same
integrality criterion, since multiplication by the global scalar
$-1$ preserves $R$.

This operation removes rejection on simultaneous integrality inside
the verified period family. Lower-degree, leading-coefficient, modular
evaluation, real-root, and eligible-component conditions still need
their actual tests. None of their success probabilities follows from
the subgroup count. Likewise, the construction does not claim that a
small full period always exists or that all bounded tuples are periodic
under a chosen period that failed the initial test.

All choices depend only on public data and independent public coins.
Applied to a source with the stipulated complete conditional private
root fibers, they preserve those fibers. They do not turn public
products of old rows into new independent private directions.

## 8. Appending exact linear helper values

The same construction can acquire simultaneous integral completion
with fixed value $1$ at distinct public integers $a_1,\ldots,a_m$.
Append the linear factors $Y-a_j$ to the component list, and use

$$
 \widetilde H=H\prod_j(Y-a_j),
 \qquad
 \widetilde S=\prod_i O_i\times\mathbb Z^m,
 \qquad
 \widetilde g_i=(g_i,1,\ldots,1).
$$

The quadratics are irreducible over $\mathbb Q$, so these distinct
linear factors are coprime to them and to each other. Use the literal
remainder matrix for $\widetilde H$, and its nonzero absolute
determinant $\widetilde\Delta$. Equivalently this is the product of
the absolute pairwise resultants, including $|k_i(a_j)|$ and
$|a_j-a_{j'}|$. Its bit length is polynomial in $s+m$ and the input
coefficient bit lengths. The adjugate still gives
$\widetilde\Delta\widetilde S\subset\widetilde R$.

Verify every full coordinate period
$\widetilde g_i^M\in\widetilde R$. The additional pair conditions are
exactly

$$
                   a_j^{2e_i}\equiv1\pmod{k_i(a_j)}.
$$

The base $a_j$ is a unit modulo $k_i(a_j)$ because $k_i(0)=-1$.
These true orders divide the verified $M$ and are acquired by the
same $p$-removal tests. Pairs of linear components have equal value
$1$ and impose no exponent condition.

For clarity about the residue-ring step, the image of the remainder
map modulo any prime $\ell$ is

$$
       \mathbb F_\ell[Y]/(L_\ell),
       \qquad
       L_\ell=\mathrm{lcm}
             (k_i\bmod\ell,\ Y-a_j\bmod\ell).
$$

Pair compatibility is sufficient for this image by the generalized
CRT over the PID $\mathbb F_\ell[Y]$, including repeated factors.
All primary blocks in this least common multiple have degree at most
two: an irreducible quadratic occurs to exponent one, and a linear
factor to exponent at most two. At the one algorithmic prime $p$,
enumerating roots of the quadratics and then these blocks costs
polynomial work in the numerical value of $p$. Every block has at
most $p^2$ elements. Its unit table and polynomial CRT lifts replace
the equal-$C$ cluster step of Section 5. The ambient presentation uses
the quadratic and linear component tables; the principal-layer and
prime-to-$p$ proofs are unchanged.

The result is the full lattice of exponent tuples whose positive
remainders $Y^{2e_i}$ and helper values $1$ have one integral
interpolant of degree below $2s+m$. It has the same exact quotient
count and uniform sampler at the verified period, now in
$\mathrm{poly}(s+m,p,a,L)$ compact work. Applied to a completion
$F=H-A$ with $A\bmod k_i=-Y^{2e_i}$, the positive remainders are
those of $F$. The conclusion acquires the simultaneous congruences
and helper values, not the additional degree or leading coefficient
needed by a particular completion formula.

The appended helpers need not preserve the diagonal subgroup: a
common nonzero exponent can fail a helper value. Do not use the
$Z/M$ argument here without separately verifying that subgroup.
The zero exponent tuple always belongs. If the acquired count is
$Z>1$, rejection of the zero tuple gives the exact uniform law on
all nonzero integral tuples in at most two expected draws; if $Z=1$,
the algorithm certifies that this period family has no alternative.

If specifically noncommon tuples are wanted, also acquire the subgroup
intersection with the diagonal by adding the congruences
$e_i-e_1\equiv0\pmod M$ to the integer-kernel system. Its exact quotient
count $Z_0$ is obtained by the same Smith-form operation. Either
$Z=Z_0$, certifying that every admitted tuple is common, or this is a
proper subgroup and $Z_0/Z\le1/2$. Rejecting its tuples then gives the
uniform noncommon law in at most two expected draws. This statement
does not require the entire diagonal to survive the helper constraints.
