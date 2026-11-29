# Adjacent seed pairs that pass the real and dyadic tests

For the normalized field with no kernel helpers and an odd number
of seeds, the kernel of the real-sign map is explicit. It is spanned
by the adjacent pairs $U_2U_3,U_4U_5,\ldots$. These products are
totally positive at every real embedding. Their real-sign eligibility
does not assert that they are global squares.

A public choice of coefficient lifts makes every one of these pairs
pass the dyadic square test as well, while retaining all the original
independent private-root fibers. Global square acquisition remains
the actual next test; neither local condition proves its frequency.

All arguments here are ordinary. There is no numerical experiment
or new Lean attribution.

## 1. Exact hypotheses and the real-sign map

Let $N=pq\ge15$ be a product of distinct odd primes, take $h=0$,
and let $s\ge1$ be odd. Use positive even coefficients

$$
 C_1<\cdots<C_s,\qquad C_{i+1}-C_i\ge4,
 \qquad k_i(Y)=Y^2+C_iY-1.
$$

Let $t$ be odd with $0<t<2N$, and require $C_2>t$ when
$s\ge3$. Both the original canonical lifts and the multiple-of-four
lifts in Section 4 satisfy these hypotheses. Put

$$
 H=\prod_i k_i,\qquad L_0=Y+N,\qquad G=Y+t,
 \qquad F=2+L_0^2HG.
$$

Translation by $N$ makes $F$ Eisenstein at two, exactly as in
the [normalized source](normalized-helper-ratio-source.md).
Thus $K=\mathbb Q(\alpha)$, $F(\alpha)=0$, is an acquired
field of odd degree $d=2s+3$. The actual integral order units
are

$$
                         U_i=\frac{k_i(\alpha)}{L_0(\alpha)^2}.
$$

Their polynomial inverse certificates are unchanged by the lift
choice. At a real embedding, the denominator is positive, so
the sign of $U_i$ is exactly the sign of $k_i$.

Let $\Sigma$ be the homomorphism from $\mathbb F_2^s$ to
the sign vectors at all real embeddings, sending an exponent
parity $e$ to the signs of $\prod_iU_i^{e_i}$. The theorem is

$$
 \ker\Sigma
    =\mathrm{span}_{\mathbb F_2}
      \{\mathbf e_{2j}+\mathbf e_{2j+1}:
                       1\le j\le(s-1)/2\}.
$$

Equivalently, its dimension is $(s-1)/2$, and its vectors are
exactly

$$
                  e_1=0,\qquad e_{2j}=e_{2j+1}.
$$

## 2. Every designated pair is totally positive

Write the two roots of $k_i$ as

$$
       -X_i<0<y_i,\qquad X_i=C_i+y_i,\qquad y_iX_i=1.
$$

The $X_i$ increase with $C_i$, while the $y_i$ decrease.
Fix an even index $i=2j<s$. The product $k_i k_{i+1}$
is negative only in the two intervals

$$
                  (-X_{i+1},-X_i),\qquad (y_{i+1},y_i).
$$

On the positive interval precisely the first $i$ quadratic
factors are negative. Since $i$ is even, $H>0$, and $G>0$.
Therefore $F=2+L_0^2HG\ge2$ there.

On the negative interval write $Y=-X$ with
$X_i<X<X_{i+1}$. Precisely the factors with indices greater
than $i$ are negative, a total of $s-i$, which is odd.
Also $X>X_i>C_i\ge C_2>t$, so $G<0$. Again
$L_0^2HG\ge0$ and $F\ge2$.

Neither interval contains a real root of $F$. At their endpoints
one quadratic factor vanishes and $F=2$. Thus at every real
root of $F$, $k_i k_{i+1}>0$, proving that $U_iU_{i+1}$
is totally positive. Products of the designated pairs give
the displayed subspace of $\ker\Sigma$.

This argument requires $h=0$. Extra helper factors can change
sign within the negative interval; no helper-independent
extension is being assumed.

## 3. Actual embeddings prove there are no other real-sign parities

At zero,

$$
                          F(0)=2-N^2t<0,
$$

whereas $F(y_s)=2$. The intermediate value theorem gives a
real root in $(0,y_s)$. All $s$ quadratic factors are negative
there, so any parity in $\ker\Sigma$ has
$\sum_i e_i=0$.

For $s\ge3$, there is also an actual root

$$
                         \beta_i\in(-C_i-1/2,-C_i)
$$

for every seed index. The endpoint proof in the
[canonical rank note](normalized-seed-relation-rank.md#3-embeddings-at-the-negative-quadratic-roots)
uses only positive even coefficients, their gaps at least four,
odd linear centers, $N\ge15$, and at least two seed factors;
it does not use the original upper bound $C_i<2Ni$.
For completeness, at $-C_i$ the other quadratic factors have
magnitude greater than seven and all linear magnitudes are
nonzero integers. At $-C_i-1/2$, the distinguished quadratic
is $C_i/2-3/4$, all other magnitudes exceed $7C_i/2-1$,
and at most the odd center $C_i+1$ contributes a factor of
magnitude $1/2$, with multiplicity at most three.
When $C_i\ge N-1$, these give magnitude greater than
$6\cdot48/8>2$. When $C_i\le N-3$, retaining the reference
square gives magnitude greater than $775/128>2$.
The opposite endpoint signs then give the claimed root.

Now use $\beta_{2j}$ for $1\le j\le(s-1)/2$.
Here $G<0$. The equation $F(\beta_{2j})=0$ forces $H>0$.
All factors before index $2j$ are positive and all after it
are negative. There are $s-2j$ latter factors, an odd number,
so the distinguished factor is negative too. The resulting
actual sign row is exactly the suffix

$$
                             \{2j,2j+1,\ldots,s\}.
$$

Its parity equation is $\sum_{i=2j}^s e_i=0$. Together with
the all-negative positive embedding, these equations give
$e_1=0$ and every $e_{2j}+e_{2j+1}=0$.
Section 2 proved that all such parities are indeed totally
positive, establishing the exact kernel. For $s=1$, the
positive embedding alone proves the zero kernel.

In particular, regardless of how many additional global units
are later acquired, any seed product which becomes a global
square must have parity in this subspace. This is a necessary
condition, not a proof that the subspace consists of squares.
The same restriction applies to the even-auxiliary relation
reader, since its corrected algebraic seed product is a square
when there are no nontrivial kernel helpers.

## 4. A public lift choice that also passes the dyadic test

For each original independent unit square image $R_i$, choose
the unique multiple of four $d_i$ in $[0,4N)$ satisfying
$d_i\equiv R_i\pmod N$, and put

$$
                         C_i=d_i+4N(i-1).
$$

This is an explicit CRT choice, since $N$ is odd. The unit
condition gives

$$
 4N(i-1)+4\le C_i\le4Ni-4,\qquad
 C_{i+1}-C_i\ge8,\qquad C_i\equiv0\pmod4.
$$

Keep $h=0$, odd $s\ge3$, and the same canonical odd lift
$0<t<2N$ of $-1-2(\prod_iR_i)^{-1}$ modulo $N$.
Then $C_2>t$, so Sections 1--3 apply. The translated polynomial
is still Eisenstein at two, $F(1)\equiv0\pmod N$, and the
same literal integral inverses normalize every seed quadratic.
All choices are public functions of the original square images.
There is no source rejection or new conditioning, and all saved
original root fibers remain independent and complete.
The expanded construction still has polynomial expected work
and polynomial coefficient lengths in $n,s$.

The [dyadic squareclass result](dyadic-quadratic-squareclasses.md)
proves that for any two even
coefficients $C,D$ with $C\equiv D\pmod4$, the local ratio
$U_C/U_D$ is a square at the unique prime above two. Hence
$U_CU_D$ is a local square there too. In odd degree, the
converse holds when $C-D\equiv2\pmod4$.
Applying this result to the displayed lift choice shows that
all $(s-1)/2$ designated adjacent pairs pass both the real
and dyadic square tests deterministically. Their entire
parity span does as well.

This means exactly those two proven tests. It is not a claim
of squareness at every other finite place or of a global square.
The [actual global-square reader](canonical-global-square-readout.md)
can test these units by polynomial factorization and acquire a
root when one exists. The frequency of that event remains the
arithmetic target. Logarithmic independence of the original
units neither proves nor disproves these square tests in the
ambient field unit group.

## 5. An even-seed counterexample to uniform sign separation

Even $s$ does not by itself give uniform real-sign independence,
even for arbitrarily large source parameters. Here is a symbolic
source-compatible family in the original $2N$ lift convention,
not a numerical example or a new independent sampling law.

Take $s=6,h=0$, and suppose $2,-2\in\mathrm{QR}_N$; for
example this holds when both primes are $1$ modulo eight.
Set $R_3=-2$, $R_4=2$, and choose the other four square
images with product $1/4$. Such choices exist: choose three
arbitrarily and determine the fourth inside $\mathrm{QR}_N$.
The whole product is $-1$, so the canonical parameter is $t=1$,
and

$$
                           C_3=6N-2,\qquad C_4=6N+2.
$$

Consider the positive interval between the roots of these two
quadratics. For its points $y$, set $v=1/y-y$. Then
$6N-2<v<6N+2$, and

$$
 |(C_3-v)(C_4-v)|\le4,
 \qquad |H(y)|=y^6\prod_i|C_i-v|.
$$

The four remaining canonical coefficient ranges bound their
distances by $7N,5N,5N,7N$, respectively. Also
$y<1/(6N-2)<1/(5N)$. Therefore

$$
 |H(y)|<\frac{4900}{5^6N^2},\qquad
 |L_0(y)^2H(y)(y+1)|
   <\frac{4900}{5^6}\left(\frac32\right)^3
    =\frac{33075}{31250}<2.
$$

Thus $F(y)>0$ throughout this interval; it supplies no real
embedding. In the negative interval separating the same two
quadratic roots, precisely the last three seed factors are
negative, and $G<0$, so $F\ge2$ there too.
These are the only intervals where $k_3k_4$ is negative.
Consequently $U_3U_4$ is totally positive at every real
embedding of this actual even-seed field.

The example disproves a uniform inference of seed-sign
independence from even $s$ and large $N$. It still does not
assert that $U_3U_4$ is a global square. The designated odd-seed
family above has the advantage of an exact, uniformly acquired
real-sign kernel and a public lift rule that passes the dyadic
test without conditioning the private roots.
