# The canonical translation exhausts the block square-product event

For each fixed public batch of the
[growing block source](growing-block-square-source.md), with block size
$k\ge3$, all positive CRT translations for which the product of the
$2k$ coefficient integers is an integer square can be acquired in
polynomial bit work. For this actual source there is at most one:
it must be the least positive CRT translation. Testing that canonical
translation therefore exhausts the entire progression. Changing only
the final translation cannot enlarge the square-product admission
event.

The proof first gives a general complete selector with at most $k$
candidates in any sufficiently long progression. The stronger spacing
of the actual source then bounds every one of those candidates below
its first full period. Neither argument scans a numerical threshold
or guesses square roots.

If this list is nonempty, its publicly selected square root and the
retained private seed product give a proper factor with conditional
probability $1/2$. The construction preserves every private root fiber.
The probability that the canonical test succeeds remains unproved; the result
does not establish a complete factoring exponent or a field-admission
rate. The integer-denominator gap, literal residual equation,
short-progression uniqueness and square-point coverage are
[Lean-checked](square-product-selector-formalization.md).
The series estimate, residual degree and root bounds, canonical-source
conclusion, conditional root law and complete costs remain ordinary
proofs.

## 1. The exact translation progression

Fix the public data $d_i,q_j,G$ from the growing source, and put

$$
 E_{ij}=Gq_j-d_i>0,\qquad
 R_i=\prod_jE_{ij},\qquad S_j=\prod_iE_{ij},\qquad
 K=\prod_{i,j}E_{ij}.
$$

The source has $\gcd(K,N)=1$. Its compatible congruences are

$$
 M\equiv-d_i\pmod {R_i},\qquad
 M\equiv-Gq_j\pmod {S_j},\qquad M\equiv0\pmod N.
$$

The least modulus of this full system is exactly $NK$. To see the
point that is stronger than merely saying that the modulus divides
$NK$, fix any prime dividing $K$. Its nonempty edge support lies in
one row or one column by the source's cross-coprimality theorem. The
modulus at the center of that star has valuation equal to the sum of
the valuations of all edges. That sum is the valuation of $K$.
Every row and column modulus divides $K$, so

$$
                  \mathop{\mathrm{lcm}}(R_1,\ldots,R_k,S_1,\ldots,S_k)=K.
$$

Adjoining the coprime modulus $N$ proves the assertion. This argument
does not require computing the prime factors: generalized CRT and
gcds acquire the residue class, and $K$ is already an acquired product.

Let $d_{\min}=\min_i d_i$, and center the translation by

$$
 X=M+d_{\min}.
$$

List the $2k$ offsets $d_i,Gq_j$ as $o_1,\ldots,o_{2k}$ and set

$$
 c_\nu=o_\nu-d_{\min},\qquad
 D=\max_\nu c_\nu=Gq_{\max}-d_{\min},\qquad
 P(X)=\prod_{\nu=1}^{2k}(X+c_\nu).
$$

The $c_\nu$ are distinct integers in $[0,D]$, with $D\ge1$.
The original coefficient product is exactly $P(X)$. The complete
translation domain is one acquired residue class modulo $NK$, with
the strict positivity filter $X>d_{\min}$; in particular
$X\equiv d_{\min}\pmod N$. Every surviving translation still has
$M>0$, so all coefficient positivity, distinctness, image and
integral-block conclusions of the source continue to hold.

## 2. A rational polynomial approximation with an exact gap

This section applies to any distinct integer offsets
$0\le c_\nu\le D$, independently of the block construction. Expand
formally at zero

$$
 \prod_{\nu=1}^{2k}(1+c_\nu z)^{1/2}
       =\sum_{j\ge0}a_jz^j,
 \qquad
 Q(X)=\sum_{j=0}^{k}a_jX^{k-j},\qquad B=4^k.
$$

Thus $Q$ is the degree-$k$ polynomial part of the positive square root
of $P$ at infinity. It is acquired exactly by rational coefficient
arithmetic. If $p_j$ are the coefficients in
$\prod_\nu(1+c_\nu z)=\sum_jp_jz^j$, the recurrence

$$
 a_0=1,\qquad
 2a_j=p_j-\sum_{1\le l<j}a_l a_{j-l}
 \quad(1\le j\le k)
$$

computes the required coefficients.

The integer $B$ clears every coefficient denominator of $Q$.
For $j\ge1$, the coefficient $\binom{1/2}{j}$ is a signed Catalan
integer divided by $2^{2j-1}$. A contribution of total degree $j$
to the product therefore has denominator dividing $2^{2j}$, which
divides $B$ for $j\le k$.

There is also a uniform coefficient majorant. Coefficientwise absolute
values of each square-root series are bounded by
$(1-Dz)^{-1/2}$, so

$$
 |a_j|\le\binom{k+j-1}{j}D^j\le2^{k+j-1}D^j.
$$

For every real $X\ge4D$, the convergent series and its tail give

$$
 \begin{aligned}
 |\sqrt{P(X)}-Q(X)|
 &\le X^k\sum_{j\ge k+1}2^{k+j-1}(D/X)^j\\
 &\le \frac{2^{2k+1}D^{k+1}}{X}.
 \end{aligned}
$$

Define the explicit integer threshold

$$
                         T=2^{4k+2}D^{k+1}.
$$

For $X\ge T$, this error is at most $1/(2B)$, hence strictly below
$1/B$. At an integer $X$, the rational value $Q(X)$ lies in
$B^{-1}\mathbb Z$. If $\sqrt{P(X)}$ is an integer, a nonintegral
$Q(X)$ would be at distance at least $1/B$ from it. Therefore
$Q(X)$ must be integral, and the remaining distance, being an integer
strictly below one, must be zero. Consequently, for integer $X\ge T$,

$$
 P(X)\text{ is an integer square}
 \quad\Longleftrightarrow\quad
 P(X)-Q(X)^2=0\ \text{and}\ Q(X)\in\mathbb Z.
$$

On this range $Q(X)>0$, since $\sqrt{P(X)}\ge X^k$ and the error
is below one. No assertion that the square event eventually disappears
is needed: the exceptional exact equalities are retained explicitly.

## 3. Acquiring every exceptional equality

Put

$$
                         A(X)=B^2\bigl(P(X)-Q(X)^2\bigr).
$$

This is an integer polynomial of degree at most $k-1$: the chosen
truncation matches all coefficients of degrees $2k$ down through $k$.
It is nonzero because the distinct linear factors make $P$ squarefree,
whereas a polynomial square has only roots of even multiplicity.

Every coefficient of $A$ has bit length
$O(k\log(D+1)+k+\log k)$. For example the preceding majorant bounds
the coefficients of $Q$ by $4^kD^j$ in the term of codimension $j$;
after multiplication and clearing $B^2$, the common bound
$(k+2)256^kD^{2k}$ suffices for the coefficients of $A$.

Factor the nonzero polynomial $A$ over $\mathbb Q$, discarding its
integer content by a gcd, and inspect its rational linear factors.
This acquires every integer root, at most $k-1$ of them. Factoring
over $\mathbb Q$ has polynomial bit complexity in the degree and
coefficient height by
[Lenstra--Lenstra--Lovasz, *Factoring polynomials with rational coefficients*](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf).
Integer content is not factored. A nonzero constant $A$ simply gives
an empty root list.

All candidate root bit lengths are polynomial in the same parameters.
For instance Cauchy's bound applied to the integral $A$, whose leading
coefficient has absolute value at least one, bounds the absolute value
of every root by one plus the largest coefficient magnitude. Exact
evaluation, integrality checks and integer square roots therefore also
have polynomial bit cost. This is polynomial in $k$ and the bit length
of $D$, not in the numerical value of the threshold $T$.

For any progression of step greater than $T$, there is at most one
integer in the interval $0<X<T$. It is acquired using integer division
and then tested by an exact integer square root of $P(X)$. The large
range is handled by the roots of $A$ just described. After applying the
progression, $X>d_{\min}$, $X\ge T$ and $Q(X)\in\mathbb Z$ filters,
the resulting combined list is exactly the set of valid square-product
translations. It has cardinality at most $k$.

## 4. The actual progression leaves only its canonical translation

For the explicit source lifts, $w_i\ge2N$, $a>q_{\max}$, and
$d_i=1+aw_i$, so

$$
        d_i>2Nq_{\max},\qquad
        G\ge\prod_i d_i>(2Nq_{\max})^k.
$$

Also $G>d_i$ and $q_j\ge2N\ge2$, giving $E_{ij}>G$. Therefore

$$
                     K>G^{k^2},\qquad D<Gq_{\max}.
$$

Write $h=k^2-k-1$. For $k\ge3$ one has
$kh=k^3-k^2-k\ge4k+2$ and $kh-k-1\ge0$. It follows that

$$
 \frac{NK}{T}
 >\frac{N G^h}{2^{4k+2}q_{\max}^{k+1}}
 >2^{kh-4k-2}N^{kh+1}q_{\max}^{kh-k-1}>1.
$$

The last inequality is strict for the actual semiprime $N>1$.
Thus the complete star-CRT progression has step $NK>T$.
Sections 2 and 3 acquire its entire square-product subfamily in
polynomial bit work, with at most $k$ entries, for every fixed public
batch of source data. The search does not enumerate the numerical
period, the threshold, or the translations below that threshold.

The actual spacing gives a stronger conclusion. Retain the explicit
integer coefficient bound

$$
                         C=(k+2)256^kD^{2k}
$$

from Section 3. One has $T\le C$. Every exceptional root of the
nonzero residual $A$ has absolute value at most $1+C$ by Cauchy's
bound, including when its degree is smaller than $k-1$.
Write $\Lambda=NK$. The same source inequalities give

$$
 \begin{aligned}
 \frac{\Lambda}{C}
 &>\frac{N(2N)^{k^2(k-2)}
            q_{\max}^{k^2(k-2)-2k}}{(k+2)256^k}\\
 &\ge\frac{N}{k+2}\left(\frac{(2N)^3}{256}\right)^k>3.
 \end{aligned}
$$

Here $k\ge3$ gives $k^2(k-2)\ge3k$ and a nonnegative exponent
of $q_{\max}$. The final inequality uses $N\ge5k$, already
implied by the source's small-prime preprocessing. Thus
$\Lambda>1+C$. Every integer square-product point is either below
$T$ or an exceptional residual root, so in all cases

$$
                              0<X<\Lambda.
$$

The required original positivity $M=X-d_{\min}>0$ now gives
$0<M<\Lambda$. There is at most one member of the full CRT
residue class in this interval: its least positive representative.
If that representative is $\Lambda$ itself, no point can pass.
Consequently the complete actual-source algorithm can simply acquire
the least positive CRT representative and test its coefficient
product by an integer square root. The residual-polynomial search
remains a general acquired operation from Sections 2 and 3, but it
cannot uncover an additional translation for this source.

The source supplies $d_i,G,q_j,K$ with polynomial bit lengths in
$k$ and $n=\mathrm{bitlength}(N)$. All quantities constructed here,
including the possibly large exceptional translation roots, retain
polynomial bit lengths. The integral block certificate can be
reacquired for each retained translation by the source's exact
Sylvester linear algebra if it is needed for a separate field route.
The direct readout below does not require that additional certificate.

## 5. Private-root preservation and direct factor readout

The complete selector depends only on the public source data.
If its list is nonempty, select an entry by a fixed public rule and
acquire the positive integer root

$$
                 Z=\sqrt{\prod_i A_i\prod_j B_j}.
$$

The source retained independent private roots $x_i,z_j$ of the
published coefficient images. Let

$$
                            U=\prod_i x_i\prod_j z_j\pmod N.
$$

Conditional on the entire public transcript, including this selection
and the integer $Z$, each original private fiber remains uniform and
independent. Multiplication of their independent CRT signs makes $U$
uniform on the four square roots of the public coefficient product.
In particular $U^2\equiv Z^2\pmod N$, with both roots units.
Exactly two of the four relative CRT sign patterns give a proper
factor through $\gcd(U-Z,N)$. The conditional success probability is
therefore $1/2$.

This readout does not manufacture a final private root, restrict the
private product in advance, or infer independence of the accepted
public images. The extra integer-square condition is a public event;
it may be rare. Proper gcd exits during unit acquisition and the
source's difference or bilinear gates already return factors and are
retained as successful exits.

More precisely, suppose a complete fresh proposal, including all
source work, selector work, failures and readout work, has conditional
expected cost at most $\mu$. Suppose at every unsolved public history
its probability of a proper factor exit or a nonempty selector list
is at least $\pi>0$. Its conditional factor probability is then at
least $\pi/2$. Summing the survival probabilities gives complete
expected factoring work at most

$$
                              \frac{2\mu}{\pi}.
$$

The source and selector acquire a polynomial bound for $\mu$.
Here the event that the complete selector is nonempty is exactly the
event that the canonical translation has square coefficient product.
No additional event is obtained by trying later translations.
They do not supply a positive lower bound of useful size for $\pi$.
No field signature, irreducible-component admission, or general
factoring complexity claim is inferred from the finite candidate
bound alone.
